from __future__ import annotations

import base64
import json
import mimetypes
import subprocess
import time
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any

import requests

from .models import LLMClientConfig


class LLMClient:
    def __init__(self, config: LLMClientConfig) -> None:
        self.config = config

    @property
    def supports_vision(self) -> bool:
        return self.config.backend in {"openai_compatible", "gemini_openai_compatible"}

    @staticmethod
    def _extract_json_payload(content: Any) -> Any:
        if isinstance(content, list):
            text = "".join(
                str(item.get("text", ""))
                for item in content
                if isinstance(item, dict) and item.get("type") in {None, "text", "output_text"}
            ).strip()
        else:
            text = str(content).strip()
        if text.startswith("```"):
            lines = text.splitlines()
            if len(lines) >= 3:
                text = "\n".join(lines[1:-1]).strip()
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            start = text.find("{")
            end = text.rfind("}")
            if start != -1 and end != -1 and end > start:
                return json.loads(text[start:end + 1])
            raise

    def _run_codex_exec(self, prompt: str) -> str:
        with NamedTemporaryFile("w+", suffix=".txt", delete=False) as output_file:
            output_path = Path(output_file.name)
        try:
            command = [
                "codex",
                "exec",
                "--skip-git-repo-check",
                "--ephemeral",
                "-C",
                str(Path.cwd()),
                "-m",
                self.config.model,
                "-o",
                str(output_path),
                prompt,
            ]
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=self.config.timeout,
                stdin=subprocess.DEVNULL,
            )
            if result.returncode != 0:
                raise RuntimeError(f"codex exec failed: {result.stderr.strip() or result.stdout.strip()}")
            return output_path.read_text(encoding="utf-8").strip()
        finally:
            output_path.unlink(missing_ok=True)

    def _repair_json_via_codex_cli(self, raw_content: str) -> Any:
        repair_prompt = (
            "你是 JSON 修复器。"
            "请把下面这段接近 JSON 但格式可能损坏的内容修复为严格合法的 JSON。"
            "不要补充解释，不要加代码块，只输出修复后的 JSON。\n\n"
            f"{raw_content}"
        )
        repaired = self._run_codex_exec(repair_prompt)
        return self._extract_json_payload(repaired)

    def _request_via_codex_cli(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        response_json: bool,
        image_paths: list[Path] | None = None,
    ) -> Any:
        if image_paths:
            raise RuntimeError("codex_cli backend 暂不支持图片输入；请使用支持 vision 的 openai-compatible 后端。")
        prompt = f"<system>\n{system_prompt}\n</system>\n\n<user>\n{user_prompt}\n</user>"
        last_error: Exception | None = None
        for attempt in range(self.config.max_retries):
            try:
                content = self._run_codex_exec(prompt)
                if not response_json:
                    return content
                try:
                    return self._extract_json_payload(content)
                except json.JSONDecodeError:
                    return self._repair_json_via_codex_cli(content)
            except Exception as exc:
                last_error = exc
                if attempt + 1 >= self.config.max_retries:
                    break
                time.sleep(self.config.base_retry_delay_sec * (attempt + 1))
        if last_error:
            raise last_error
        raise RuntimeError("Codex CLI request failed without a captured exception")

    @staticmethod
    def _encode_image_as_data_url(path: Path) -> str:
        mime_type, _ = mimetypes.guess_type(path.name)
        resolved_mime = mime_type or "image/png"
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        return f"data:{resolved_mime};base64,{encoded}"

    def request(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        response_json: bool,
        temperature: float = 0.2,
        image_paths: list[Path] | None = None,
    ) -> Any:
        if self.config.backend == "codex_cli":
            return self._request_via_codex_cli(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                response_json=response_json,
                image_paths=image_paths,
            )

        user_content: str | list[dict[str, Any]]
        if image_paths:
            user_content = [{"type": "text", "text": user_prompt}]
            for image_path in image_paths:
                user_content.append(
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": self._encode_image_as_data_url(image_path),
                        },
                    }
                )
        else:
            user_content = user_prompt

        payload = {
            "model": self.config.model,
            "temperature": temperature,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
        }
        if response_json:
            payload["response_format"] = {"type": "json_object"}
        last_error: Exception | None = None
        attempted_without_response_format = False
        for attempt in range(self.config.max_retries):
            try:
                response = requests.post(
                    f"{self.config.base_url.rstrip('/')}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.config.api_key}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=self.config.timeout,
                )
                response.raise_for_status()
                body = response.json()
                content = body["choices"][0]["message"]["content"]
                return self._extract_json_payload(content) if response_json else content
            except (
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError,
                requests.exceptions.HTTPError,
                requests.exceptions.SSLError,
            ) as exc:
                last_error = exc
                if response_json and isinstance(exc, requests.exceptions.HTTPError):
                    status_code = getattr(exc.response, "status_code", 0)
                    if status_code == 400 and not attempted_without_response_format and "response_format" in payload:
                        payload.pop("response_format", None)
                        attempted_without_response_format = True
                        continue
                retryable_http = isinstance(exc, requests.exceptions.HTTPError) and getattr(exc.response, "status_code", 0) in {408, 429, 500, 502, 503, 504}
                if isinstance(exc, requests.exceptions.HTTPError) and not retryable_http:
                    raise
                if attempt + 1 >= self.config.max_retries:
                    break
                time.sleep(self.config.base_retry_delay_sec * (attempt + 1))
        if last_error:
            raise last_error
        raise RuntimeError("LLM request failed without a captured exception")
