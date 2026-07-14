from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import re
import subprocess
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
from typing import Any
from urllib.parse import parse_qs, urlparse

import requests

from seedance_kb_v2.compat import (
    clean_field_text,
    download_binary_file,
    load_manifest,
    parse_segment_selector,
    safe_filename,
    write_json,
)
from seedance_kb_v2.video_generation import build_seedance_segment_video_prompt


DEFAULT_BASE_URL = "https://cloud.phanthy.com/phanrouter"
DEFAULT_MODEL = "sd2.0-fast"
FINAL_STATUSES = {"success", "succeeded", "failure", "failed"}
RANGE_SECONDS_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*[-~到至]\s*(\d+(?:\.\d+)?)\s*秒")
POINT_SECONDS_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*秒")
TARGET_STITCH_FPS = 24
TARGET_STITCH_AUDIO_SAMPLE_RATE = 44100
TARGET_STITCH_AUDIO_CHANNELS = 2
TARGET_STITCH_AUDIO_BITRATE = "192k"
INLINE_QUOTE_PATTERN = re.compile(r"[\"“][^\"”]{1,120}[\"”]")


def strip_dialogue_for_silent_prompt(prompt: str) -> str:
    normalized = str(prompt or "").strip()
    if not normalized:
        return normalized
    normalized = INLINE_QUOTE_PATTERN.sub("", normalized)
    drop_markers = (
        "音频设计：",
        "画面文字约束：",
        "对白呈现方式：",
        "环境底噪：",
        "动作拟音：",
        "台词音频：",
        "旁白：",
        "音乐：",
        "对白：",
    )
    kept_parts: list[str] = []
    for raw_part in re.split(r"[。！？\n]+", normalized):
        part = raw_part.strip(" ，；;")
        if not part:
            continue
        if any(marker in part for marker in drop_markers):
            continue
        if "台词只通过声音和口型呈现" in part:
            continue
        kept_parts.append(part)
    kept_parts.append("静默表演约束：人物只做对峙、解释、质问的肢体与情绪表演，不做明显说话口型，不出现任何字幕、台词字卡或屏幕文字。")
    return "。".join(kept_parts) + "。"


@dataclass
class Settings:
    base_url: str
    api_key: str
    model: str
    ratio: str
    resolution: str
    duration: int
    generate_audio: bool
    audio_reference_urls: tuple[str, ...]
    poll_interval_sec: int
    poll_timeout_sec: int
    max_reference_images: int
    include_blocking_ref: bool
    require_blocking_ref: bool
    include_storyboard_ref: bool
    require_character_refs: bool
    require_scene_ref: bool
    register_assets: bool
    asset_group_name: str
    download_videos: bool
    stitch: bool
    continue_on_error: bool
    dry_run: bool


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="按 PhanRouter SD2 标准接口，用现有 bundle/manifest 生成并拼接短剧视频。")
    parser.add_argument("--source-bundle", required=True, help="structured.json 路径")
    parser.add_argument("--manifest", help="resolved_manifest.json 路径；默认按 source-bundle 同目录推断")
    parser.add_argument("--overlay-manifest", action="append", default=[], help="可选叠加 manifest，用于补充 blocking 公网 URL 等")
    parser.add_argument("--output-dir", required=True, help="输出目录")
    parser.add_argument("--segments", help="仅跑指定段，例如 1,3 或 1-4")
    parser.add_argument("--base-url", default=os.environ.get("PHANROUTER_BASE_URL", DEFAULT_BASE_URL), help="PhanRouter 基础 URL")
    parser.add_argument("--api-key", default=os.environ.get("PHANROUTER_API_KEY") or os.environ.get("VIDEO_API_KEY") or "", help="PhanRouter API Key")
    parser.add_argument("--model", default=os.environ.get("PHANROUTER_MODEL", DEFAULT_MODEL), help="模型名，如 sd2.0 或 sd2.0-fast")
    parser.add_argument("--ratio", default="9:16", help="视频比例")
    parser.add_argument("--resolution", default="720p", help="分辨率")
    parser.add_argument("--duration", type=int, default=15, help="每段时长，默认 15 秒")
    parser.add_argument("--poll-interval-sec", type=int, default=10, help="轮询间隔秒数")
    parser.add_argument("--poll-timeout-sec", type=int, default=900, help="单段最大轮询秒数")
    parser.add_argument("--max-reference-images", type=int, default=5, help="单段最多带入多少张参考图")
    parser.add_argument("--asset-group-name", default="", help="登记素材组名；为空则自动生成")
    parser.add_argument("--stitched-name", default="stitched_1min.mp4", help="拼接后文件名")
    parser.add_argument("--generate-audio", action=argparse.BooleanOptionalAction, default=True, help="是否让 SD2 生成音频")
    parser.add_argument("--audio-reference", action="append", default=[], help="可选全局参考音频 URL，可重复传入或逗号分隔")
    parser.add_argument("--include-blocking-ref", action=argparse.BooleanOptionalAction, default=True, help="是否尝试带入站位图")
    parser.add_argument("--require-blocking-ref", action=argparse.BooleanOptionalAction, default=False, help="是否要求每段必须有可用站位图")
    parser.add_argument("--include-storyboard-ref", action=argparse.BooleanOptionalAction, default=False, help="是否尝试带入分镜图")
    parser.add_argument("--require-character-refs", action=argparse.BooleanOptionalAction, default=True, help="是否要求本段所有人物都有公网参考图")
    parser.add_argument("--require-scene-ref", action=argparse.BooleanOptionalAction, default=True, help="是否要求场景有公网参考图")
    parser.add_argument("--register-assets", action=argparse.BooleanOptionalAction, default=False, help="是否登记输入参考图到素材库")
    parser.add_argument("--download-videos", action=argparse.BooleanOptionalAction, default=True, help="成功后是否下载分段视频")
    parser.add_argument("--stitch", action=argparse.BooleanOptionalAction, default=True, help="成功后是否拼接成片")
    parser.add_argument("--continue-on-error", action=argparse.BooleanOptionalAction, default=False, help="某段失败后是否继续跑后续段")
    parser.add_argument("--dry-run", action=argparse.BooleanOptionalAction, default=False, help="仅生成 payload，不实际提交任务")
    return parser


def normalize_audio_refs(values: list[str] | tuple[str, ...] | None) -> tuple[str, ...]:
    refs: list[str] = []
    for value in values or []:
        for item in str(value or "").replace("\n", ",").split(","):
            text = normalized_public_url(item)
            if text and text not in refs:
                refs.append(text)
    return tuple(refs)


def infer_manifest_path(source_bundle: Path) -> Path:
    name = source_bundle.name
    if name.endswith("_structured.json"):
        candidate = source_bundle.with_name(name.replace("_structured.json", "_resolved_manifest.json"))
        if candidate.exists():
            return candidate
    candidate = source_bundle.with_name("modaoshi_script_resolved_manifest.json")
    if candidate.exists():
        return candidate
    raise FileNotFoundError(f"无法根据 structured.json 推断 manifest，请显式传 --manifest: {source_bundle}")


def merge_values(base: Any, overlay: Any) -> Any:
    if isinstance(base, dict) and isinstance(overlay, dict):
        merged = dict(base)
        for key, value in overlay.items():
            merged[key] = merge_values(merged.get(key), value)
        return merged
    return overlay


def is_http_url(value: Any) -> bool:
    text = str(value or "").strip()
    return text.startswith(("http://", "https://"))


def parse_signed_url_expiry(url: str) -> datetime | None:
    try:
        parsed = urlparse(url)
        params = parse_qs(parsed.query)
        if "X-Amz-Date" in params and "X-Amz-Expires" in params:
            signed_at = datetime.strptime(params["X-Amz-Date"][0], "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
            return signed_at + timedelta(seconds=int(params["X-Amz-Expires"][0]))
        if "expires" in params:
            return datetime.fromtimestamp(int(params["expires"][0]), tz=timezone.utc)
    except Exception:
        return None
    return None


def is_probably_expired_url(url: str) -> bool:
    expiry = parse_signed_url_expiry(url)
    if expiry is None:
        return False
    return expiry <= datetime.now(timezone.utc)


def normalized_public_url(value: Any) -> str:
    url = str(value or "").strip()
    if url.startswith("asset://"):
        return url
    if not is_http_url(url):
        return ""
    if is_probably_expired_url(url):
        return ""
    return url


def _is_http_url(value: Any) -> bool:
    text = str(value or "").strip()
    return text.startswith(("http://", "https://"))


def _sanitize_asset_name(value: str) -> str:
    text = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", clean_field_text(value))
    return text.strip("-") or "asset"


def _encode_file_as_data_url(path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(path.name)
    resolved_mime = mime_type or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{resolved_mime};base64,{encoded}"


def _compress_image_for_upload(path: Path, max_width: int = 640) -> Path:
    temp_dir = Path(tempfile.mkdtemp(prefix="phanrouter_ref_"))
    output_path = temp_dir / f"{path.stem}_ref.jpg"
    result = subprocess.run(
        [
            "sips",
            "-s",
            "format",
            "jpeg",
            "--resampleWidth",
            str(max_width),
            str(path),
            "--out",
            str(output_path),
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not output_path.exists():
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or f"Failed to compress {path}")
    return output_path


def _resolve_local_reference_upload_url(path: Path) -> str:
    upload_path = path
    temp_output: Path | None = None
    try:
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            temp_output = _compress_image_for_upload(path)
            upload_path = temp_output
        return _encode_file_as_data_url(upload_path)
    finally:
        if temp_output:
            temp_output.unlink(missing_ok=True)
            temp_output.parent.rmdir()


def resolve_reference_submit_url(url: str) -> str:
    candidate = str(url or "").strip()
    if not candidate.startswith(("http://", "https://")):
        return candidate
    parsed = urlparse(candidate)
    if parsed.netloc != "filebin.net":
        return candidate
    response = requests.get(
        candidate,
        headers={"User-Agent": "curl/8.7.1"},
        allow_redirects=False,
        stream=True,
        timeout=30,
    )
    try:
        if response.status_code in {301, 302, 303, 307, 308}:
            location = str(response.headers.get("Location", "")).strip()
            if location.startswith(("http://", "https://")) and not is_probably_expired_url(location):
                return location
    finally:
        response.close()
    return candidate


def refresh_reference_submit_urls(references: list[dict[str, str]]) -> list[dict[str, str]]:
    refreshed: list[dict[str, str]] = []
    for item in references:
        updated = dict(item)
        updated["url"] = resolve_reference_submit_url(updated.get("url", ""))
        refreshed.append(updated)
    return refreshed


def format_seconds(value: float) -> str:
    rounded = round(value, 3)
    if abs(rounded - round(rounded)) < 1e-6:
        return str(int(round(rounded)))
    return f"{rounded:.3f}".rstrip("0").rstrip(".")


def detect_segment_time_offset(segment: dict[str, Any]) -> float:
    starts: list[float] = []
    for raw in segment.get("timeline", []) or []:
        text = str(raw or "")
        match = RANGE_SECONDS_PATTERN.search(text)
        if match:
            starts.append(float(match.group(1)))
            continue
        match = POINT_SECONDS_PATTERN.search(text)
        if match:
            starts.append(float(match.group(1)))
    for dialogue in segment.get("dialogue_turns", []) or []:
        if not isinstance(dialogue, dict):
            continue
        timing_hint = str(dialogue.get("timing_hint", "") or "")
        match = RANGE_SECONDS_PATTERN.search(timing_hint)
        if match:
            starts.append(float(match.group(1)))
            continue
        match = POINT_SECONDS_PATTERN.search(timing_hint)
        if match:
            starts.append(float(match.group(1)))
    if not starts:
        return 0.0
    minimum = min(starts)
    if minimum < 15:
        return 0.0
    return float(int(minimum // 15) * 15)


def shift_timing_hint(text: str, offset: float) -> str:
    normalized = str(text or "").strip()
    if not normalized or offset <= 0:
        return normalized

    def replace_range(match: re.Match[str]) -> str:
        start = max(0.0, float(match.group(1)) - offset)
        end = max(0.0, float(match.group(2)) - offset)
        return f"{format_seconds(start)}-{format_seconds(end)}秒"

    normalized = RANGE_SECONDS_PATTERN.sub(replace_range, normalized)

    def replace_point(match: re.Match[str]) -> str:
        value = max(0.0, float(match.group(1)) - offset)
        return f"{format_seconds(value)}秒"

    return POINT_SECONDS_PATTERN.sub(replace_point, normalized)


def strip_timeline_prefix(text: str) -> str:
    normalized = str(text or "").strip()
    if "：" in normalized:
        return normalized.split("：", 1)[1].strip()
    if ":" in normalized:
        return normalized.split(":", 1)[1].strip()
    normalized = RANGE_SECONDS_PATTERN.sub("", normalized, count=1).strip()
    normalized = POINT_SECONDS_PATTERN.sub("", normalized, count=1).strip()
    return normalized.lstrip("：: ").strip()


def normalize_segment_for_submission(segment: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(segment)
    offset = detect_segment_time_offset(segment)
    slot_labels = ["0-5秒", "5-10秒", "10-15秒"]
    raw_timeline = list(segment.get("timeline", []) or [])
    if raw_timeline:
        rebuilt_timeline: list[str] = []
        for index, raw_line in enumerate(raw_timeline[:3]):
            content = strip_timeline_prefix(raw_line)
            label = slot_labels[index] if index < len(slot_labels) else slot_labels[-1]
            rebuilt_timeline.append(f"{label}：{content}" if content else f"{label}：")
        normalized["timeline"] = rebuilt_timeline
    dialogue_turns: list[dict[str, Any]] = []
    for item in segment.get("dialogue_turns", []) or []:
        if not isinstance(item, dict):
            continue
        updated = dict(item)
        updated["timing_hint"] = shift_timing_hint(str(item.get("timing_hint", "") or ""), offset)
        dialogue_turns.append(updated)
    if dialogue_turns:
        normalized["dialogue_turns"] = dialogue_turns
    return normalized


def build_headers(api_key: str) -> dict[str, str]:
    if not api_key:
        raise ValueError("缺少 API Key，请传 --api-key 或设置 PHANROUTER_API_KEY")
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }


def parse_json_response(response: requests.Response) -> dict[str, Any]:
    try:
        payload = response.json()
    except Exception:
        payload = {"raw_text": response.text}
    return payload if isinstance(payload, dict) else {"raw": payload}


def format_http_error(action: str, response: requests.Response) -> RuntimeError:
    payload = parse_json_response(response)
    error = ((payload.get("ResponseMetadata") or {}).get("Error") or {}) if isinstance(payload, dict) else {}
    code = clean_field_text(error.get("Code", ""))
    message = clean_field_text(error.get("Message", "")) or clean_field_text(payload.get("message", ""))
    if code or message:
        detail = f"status_code={response.status_code}, code={code or '-'}, message={message or '-'}"
    else:
        detail = f"status_code={response.status_code}, body={response.text[:800]}"
    return RuntimeError(f"{action} HTTP error: {detail}")


def post_json(url: str, payload: dict[str, Any], headers: dict[str, str], timeout: int) -> dict[str, Any]:
    response = requests.post(url, headers=headers, json=payload, timeout=timeout)
    if response.status_code != 200:
        raise format_http_error(f"POST {url}", response)
    data = parse_json_response(response)
    if not isinstance(data, dict):
        raise RuntimeError(f"POST {url} 返回非 JSON 对象: {data}")
    return data


def get_json(url: str, headers: dict[str, str], timeout: int) -> dict[str, Any]:
    response = requests.get(url, headers=headers, timeout=timeout)
    if response.status_code != 200:
        raise format_http_error(f"GET {url}", response)
    data = parse_json_response(response)
    if not isinstance(data, dict):
        raise RuntimeError(f"GET {url} 返回非 JSON 对象: {data}")
    return data


def extract_task_id(payload: dict[str, Any]) -> str:
    data = payload.get("data", {}) if isinstance(payload.get("data", {}), dict) else {}
    return str(data.get("task_id", "") or payload.get("task_id", "")).strip()


def extract_task_status(payload: dict[str, Any]) -> str:
    data = payload.get("data", {}) if isinstance(payload.get("data", {}), dict) else {}
    return clean_field_text(data.get("status", "")).lower()


def extract_task_progress(payload: dict[str, Any]) -> int | float | None:
    data = payload.get("data", {}) if isinstance(payload.get("data", {}), dict) else {}
    return data.get("progress")


def extract_task_video_url(payload: dict[str, Any]) -> str:
    data = payload.get("data", {}) if isinstance(payload.get("data", {}), dict) else {}
    for key in ("video_url", "url", "oss_url"):
        value = str(data.get(key, "")).strip()
        if value:
            return value
    raw = data.get("raw", {}) if isinstance(data.get("raw", {}), dict) else {}
    raw_data = raw.get("data", {}) if isinstance(raw.get("data", {}), dict) else {}
    for key in ("video_url", "url", "oss_url"):
        value = str(raw_data.get(key, "")).strip()
        if value:
            return value
    return ""


def collect_reference_images(
    segment: dict[str, Any],
    manifest: dict[str, Any],
    settings: Settings,
) -> tuple[list[dict[str, str]], list[str]]:
    warnings: list[str] = []
    refs: list[dict[str, str]] = []
    seen_urls: set[str] = set()

    def add_ref(kind: str, name: str, url: str) -> None:
        nonlocal warnings
        raw = str(url or "").strip()
        resolved = normalized_public_url(raw)
        if not resolved and settings.register_assets and raw:
            local_path = Path(raw).expanduser()
            if local_path.exists():
                resolved = str(local_path.resolve())
        if not resolved:
            if raw:
                if is_probably_expired_url(raw):
                    warnings.append(f"{kind}:{name} 的公网 URL 已过期，已跳过")
                else:
                    warnings.append(f"{kind}:{name} 不是可用的公网 http/https URL，已跳过")
            return
        if resolved in seen_urls:
            return
        seen_urls.add(resolved)
        refs.append(
            {
                "kind": kind,
                "name": name,
                "url": resolved,
                "role": "reference_image",
            }
        )

    scene_name = clean_field_text(segment.get("scene_name", ""))
    scene_urls = manifest.get("scene_image_urls", {}) if isinstance(manifest.get("scene_image_urls", {}), dict) else {}
    scene_paths = manifest.get("scene_image_paths", {}) if isinstance(manifest.get("scene_image_paths", {}), dict) else {}
    scene_refs = manifest.get("scene_refs", {}) if isinstance(manifest.get("scene_refs", {}), dict) else {}
    scene_url = (
        str(scene_urls.get(scene_name, "")).strip()
        or str(scene_paths.get(scene_name, "")).strip()
        or str(scene_refs.get(scene_name, "")).strip()
    )
    if scene_name:
        add_ref("scene", scene_name, scene_url)
        if settings.require_scene_ref and not any(item["kind"] == "scene" for item in refs):
            raise RuntimeError(f"第{int(segment['index'])}段缺少可用场景参考图: {scene_name}")

    character_urls = manifest.get("character_image_urls", {}) if isinstance(manifest.get("character_image_urls", {}), dict) else {}
    character_paths = manifest.get("character_image_paths", {}) if isinstance(manifest.get("character_image_paths", {}), dict) else {}
    character_refs = manifest.get("character_refs", {}) if isinstance(manifest.get("character_refs", {}), dict) else {}
    present_characters = [clean_field_text(name) for name in segment.get("present_characters", []) or [] if clean_field_text(name)]
    for name in present_characters:
        candidate = (
            str(character_urls.get(name, "")).strip()
            or str(character_paths.get(name, "")).strip()
            or str(character_refs.get(name, "")).strip()
        )
        add_ref("character", name, candidate)
    if settings.require_character_refs:
        got_characters = {item["name"] for item in refs if item["kind"] == "character"}
        missing = [name for name in present_characters if name not in got_characters]
        if missing:
            raise RuntimeError(f"第{int(segment['index'])}段缺少人物参考图: {', '.join(missing)}")

    if settings.include_blocking_ref:
        blocking_urls = manifest.get("segment_blocking_refs", {}) if isinstance(manifest.get("segment_blocking_refs", {}), dict) else {}
        blocking_name = f"第{int(segment['index'])}段站位图"
        add_ref("blocking", blocking_name, str(blocking_urls.get(str(int(segment["index"])), "")).strip())
        if settings.require_blocking_ref and not any(item["kind"] == "blocking" for item in refs):
            raise RuntimeError(f"第{int(segment['index'])}段缺少可用站位公网参考图")

    if settings.include_storyboard_ref:
        storyboard_urls = manifest.get("segment_storyboard_image_urls", {}) if isinstance(manifest.get("segment_storyboard_image_urls", {}), dict) else {}
        storyboard_refs = manifest.get("segment_storyboard_refs", {}) if isinstance(manifest.get("segment_storyboard_refs", {}), dict) else {}
        storyboard_name = f"第{int(segment['index'])}段分镜图"
        storyboard_index = str(int(segment["index"]))
        add_ref(
            "storyboard",
            storyboard_name,
            str(storyboard_urls.get(storyboard_index, "")).strip() or str(storyboard_refs.get(storyboard_index, "")).strip(),
        )

    scene_refs = [item for item in refs if item["kind"] == "scene"]
    character_refs = [item for item in refs if item["kind"] == "character"]
    blocking_refs = [item for item in refs if item["kind"] == "blocking"]
    storyboard_refs = [item for item in refs if item["kind"] == "storyboard"]
    ordered = scene_refs + character_refs + blocking_refs + storyboard_refs
    trimmed = ordered[: settings.max_reference_images]
    return trimmed, warnings


def collect_audio_reference_urls(
    segment: dict[str, Any],
    manifest: dict[str, Any],
    settings: Settings,
) -> list[str]:
    refs: list[str] = []

    def append_many(values: Any) -> None:
        if isinstance(values, (list, tuple)):
            items = values
        else:
            items = [values]
        for value in items:
            text = normalized_public_url(value)
            if text and text not in refs:
                refs.append(text)

    segment_index = str(int(segment.get("index", 0) or 0))
    segment_audio_refs = manifest.get("segment_audio_refs", {}) if isinstance(manifest.get("segment_audio_refs", {}), dict) else {}
    append_many(segment.get("reference_audio_urls", []))
    append_many(segment_audio_refs.get(segment_index, []))
    append_many(manifest.get("video_audio_reference_urls", []))
    append_many(settings.audio_reference_urls)
    return refs


def build_verbatim_dialogue_suffix(segment: dict[str, Any]) -> str:
    dialogue_turns = segment.get("dialogue_turns", []) if isinstance(segment.get("dialogue_turns", []), list) else []
    lines: list[str] = []
    for dialogue in dialogue_turns:
        if not isinstance(dialogue, dict):
            continue
        speaker = clean_field_text(dialogue.get("speaker", "")) or "人物"
        text = str(dialogue.get("text", "") or "").strip()
        timing_hint = clean_field_text(dialogue.get("timing_hint", ""))
        if not text:
            continue
        if timing_hint:
            lines.append(f"{timing_hint} {speaker}：“{text}”")
        else:
            lines.append(f"{speaker}：“{text}”")
    if not lines:
        return ""
    return "逐句台词硬锁：以下对白必须按原句发声，不得改词、乱说、吞字或替换成无意义拟声；" + "；".join(lines)


def build_generation_payload(
    segment: dict[str, Any],
    manifest: dict[str, Any],
    references: list[dict[str, str]],
    settings: Settings,
) -> tuple[str, dict[str, Any]]:
    normalized_segment = normalize_segment_for_submission(segment)
    prompt = build_seedance_segment_video_prompt(normalized_segment, manifest)
    if settings.generate_audio:
        verbatim_dialogue = build_verbatim_dialogue_suffix(normalized_segment)
        if verbatim_dialogue:
            prompt = f"{prompt[:-1]}。{verbatim_dialogue}。"
    if not settings.generate_audio:
        prompt = strip_dialogue_for_silent_prompt(prompt)
    content = [{"type": "text", "text": prompt}]
    for item in references:
        content.append(
            {
                "type": "image_url",
                "image_url": {"url": item["url"]},
                "role": item["role"],
            }
        )
    payload: dict[str, Any] = {
        "model": settings.model,
        "content": content,
        "ratio": settings.ratio,
        "duration": settings.duration,
        "generate_audio": settings.generate_audio,
    }
    audio_reference_urls = collect_audio_reference_urls(segment, manifest, settings)
    if audio_reference_urls:
        payload["audio_urls"] = [{"url": url, "role": "reference_audio"} for url in audio_reference_urls]
    if settings.resolution:
        payload["resolution"] = settings.resolution
    return prompt, payload


def create_asset_group(base_url: str, headers: dict[str, str], name: str) -> tuple[str, dict[str, Any]]:
    payload = {
        "Name": name,
        "Description": "Generated by phanrouter_sd2_generate_from_existing.py",
    }
    response = post_json(f"{base_url}/open/CreateAssetGroup", payload, headers, timeout=60)
    result = response.get("Result", {}) if isinstance(response.get("Result", {}), dict) else {}
    group_id = str(result.get("Id", "")).strip()
    if not group_id:
        raise RuntimeError(f"CreateAssetGroup 返回缺少 Id: {response}")
    return group_id, response


def create_asset(
    base_url: str,
    headers: dict[str, str],
    group_id: str,
    name: str,
    url: str,
    asset_type: str,
) -> tuple[str, dict[str, Any]]:
    payload = {
        "GroupId": group_id,
        "Name": name,
        "URL": url,
        "AssetType": asset_type,
    }
    response = post_json(f"{base_url}/open/CreateAsset", payload, headers, timeout=60)
    result = response.get("Result", {}) if isinstance(response.get("Result", {}), dict) else {}
    asset_id = str(result.get("Id", "")).strip()
    if not asset_id:
        raise RuntimeError(f"CreateAsset 返回缺少 Id: {response}")
    return asset_id, response


def batch_upload_asset(
    base_url: str,
    headers: dict[str, str],
    group_name: str,
    name: str,
    url: str,
) -> tuple[str, dict[str, Any]]:
    payload = {
        "group_name": group_name,
        "assets": [{"name": name, "url": url, "asset_type": "Image"}],
    }
    response = post_json(f"{base_url}/batch-upload-asset", payload, headers, timeout=120)
    if not response.get("successful", False) or int(response.get("code", 1) or 1) != 0:
        raise RuntimeError(f"batch-upload-asset 失败: {response}")
    data = response.get("data", {}) if isinstance(response.get("data", {}), dict) else {}
    results = data.get("results", []) if isinstance(data.get("results", []), list) else []
    first = results[0] if results and isinstance(results[0], dict) else {}
    asset_url = str(first.get("asset_url", "")).strip()
    if asset_url.startswith("asset://"):
        return asset_url.removeprefix("asset://"), response
    asset_id = str(first.get("asset_id", "")).strip()
    if asset_id:
        return asset_id, response
    assets = data.get("assets", []) if isinstance(data.get("assets", []), list) else []
    first_asset = assets[0] if assets and isinstance(assets[0], dict) else {}
    asset_id = str(first_asset.get("asset_id", "")).strip()
    if asset_id:
        return asset_id, response
    raise RuntimeError(f"batch-upload-asset 返回缺少 asset_id: {response}")


def register_reference_assets(
    segments: list[dict[str, Any]],
    manifest: dict[str, Any],
    settings: Settings,
    headers: dict[str, str],
) -> dict[str, Any]:
    group_name = settings.asset_group_name or f"sd2-existing-refs-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    group_id, group_response = create_asset_group(settings.base_url, headers, group_name)
    by_url: dict[str, dict[str, Any]] = {}
    records: list[dict[str, Any]] = []
    for segment in segments:
        refs, _warnings = collect_reference_images(segment, manifest, settings)
        for item in refs:
            url = item["url"]
            if url in by_url:
                continue
            asset_name = f"{safe_filename(item['kind'])}-{safe_filename(item['name'])}-{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
            local_path = Path(url).expanduser()
            if not _is_http_url(url) and local_path.exists():
                submit_url = _resolve_local_reference_upload_url(local_path.resolve())
                asset_id, asset_response = batch_upload_asset(
                    settings.base_url,
                    headers,
                    group_name,
                    _sanitize_asset_name(asset_name),
                    submit_url,
                )
            else:
                submit_url = resolve_reference_submit_url(url)
                asset_id, asset_response = create_asset(
                    settings.base_url,
                    headers,
                    group_id,
                    asset_name,
                    submit_url,
                    "Image",
                )
            record = {
                "asset_id": asset_id,
                "asset_url": f"asset://{asset_id}",
                "asset_name": asset_name,
                "group_id": group_id,
                "kind": item["kind"],
                "name": item["name"],
                "source_url": url,
                "submit_url": submit_url,
                "response": asset_response,
            }
            by_url[url] = record
            if submit_url != url:
                by_url[submit_url] = record
            records.append(record)
    return {
        "group_id": group_id,
        "group_name": group_name,
        "group_response": group_response,
        "assets": records,
    }


def apply_registered_asset_urls(references: list[dict[str, str]], asset_records: dict[str, Any]) -> list[dict[str, str]]:
    assets = asset_records.get("assets", []) if isinstance(asset_records.get("assets", []), list) else []
    by_url: dict[str, str] = {}
    for item in assets:
        if not isinstance(item, dict):
            continue
        asset_url = str(item.get("asset_url", "")).strip()
        if not asset_url.startswith("asset://"):
            asset_id = str(item.get("asset_id", "")).strip()
            if asset_id:
                asset_url = f"asset://{asset_id}"
        if not asset_url.startswith("asset://"):
            continue
        for key in ("source_url", "submit_url"):
            candidate = str(item.get(key, "")).strip()
            if candidate:
                by_url[candidate] = asset_url

    updated: list[dict[str, str]] = []
    for item in references:
        url = str(item.get("url", "")).strip()
        asset_url = by_url.get(url, "")
        if asset_url.startswith("asset://"):
            updated.append({**item, "source_url": url, "url": asset_url})
            continue
        updated.append(dict(item))
    return updated


def submit_task(base_url: str, headers: dict[str, str], payload: dict[str, Any]) -> dict[str, Any]:
    response = post_json(f"{base_url}/api/v3/contents/generations/tasks", payload, headers, timeout=120)
    task_id = extract_task_id(response)
    if not task_id:
        raise RuntimeError(f"任务提交成功但返回缺少 task_id: {response}")
    return response


def poll_task(base_url: str, headers: dict[str, str], task_id: str, settings: Settings) -> dict[str, Any]:
    deadline = time.time() + settings.poll_timeout_sec
    last_response: dict[str, Any] | None = None
    while time.time() < deadline:
        response = get_json(f"{base_url}/api/v3/contents/generations/tasks/{task_id}", headers, timeout=120)
        last_response = response
        status = extract_task_status(response)
        if status in FINAL_STATUSES:
            return response
        time.sleep(settings.poll_interval_sec)
    raise TimeoutError(f"轮询超时: task_id={task_id}, last_response={last_response}")


def probe_media_streams(video_path: Path) -> dict[str, Any]:
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_streams",
            "-of",
            "json",
            str(video_path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(result.stdout or "{}")
    streams = payload.get("streams", []) if isinstance(payload.get("streams", []), list) else []
    video_stream = next((item for item in streams if isinstance(item, dict) and item.get("codec_type") == "video"), {})
    audio_stream = next((item for item in streams if isinstance(item, dict) and item.get("codec_type") == "audio"), {})
    return {
        "has_audio": bool(audio_stream),
        "audio_sample_rate": int(audio_stream.get("sample_rate", 0) or 0) if audio_stream else 0,
        "audio_channels": int(audio_stream.get("channels", 0) or 0) if audio_stream else 0,
        "video_avg_frame_rate": str(video_stream.get("avg_frame_rate", "") or "").strip(),
    }


def normalize_video_for_stitch(source_path: Path, output_path: Path, *, include_audio: bool) -> None:
    command = [
        "ffmpeg",
        "-y",
        "-i",
        str(source_path),
        "-r",
        str(TARGET_STITCH_FPS),
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
    ]
    if include_audio:
        command.extend(
            [
                "-c:a",
                "aac",
                "-ar",
                str(TARGET_STITCH_AUDIO_SAMPLE_RATE),
                "-ac",
                str(TARGET_STITCH_AUDIO_CHANNELS),
                "-b:a",
                TARGET_STITCH_AUDIO_BITRATE,
            ]
        )
    else:
        command.append("-an")
    command.append(str(output_path))
    subprocess.run(command, check=True, capture_output=True, text=True)


def stitch_videos(video_paths: list[Path], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    stream_infos = [probe_media_streams(path) for path in video_paths]
    has_audio = any(info["has_audio"] for info in stream_infos)
    needs_normalization = has_audio and any(
        info["audio_sample_rate"] != TARGET_STITCH_AUDIO_SAMPLE_RATE
        or info["audio_channels"] != TARGET_STITCH_AUDIO_CHANNELS
        for info in stream_infos
        if info["has_audio"]
    )
    working_paths = list(video_paths)
    with TemporaryDirectory(prefix="sd2_stitch_") as temp_dir_text:
        temp_dir = Path(temp_dir_text)
        if needs_normalization:
            normalized_paths: list[Path] = []
            for index, video_path in enumerate(video_paths, start=1):
                normalized_path = temp_dir / f"normalized_{index:03d}.mp4"
                normalize_video_for_stitch(video_path, normalized_path, include_audio=has_audio)
                normalized_paths.append(normalized_path)
            working_paths = normalized_paths

        with NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as handle:
            concat_path = Path(handle.name)
            for video_path in working_paths:
                handle.write(f"file '{video_path.as_posix()}'\n")
        try:
            try:
                subprocess.run(
                    [
                        "ffmpeg",
                        "-y",
                        "-f",
                        "concat",
                        "-safe",
                        "0",
                        "-i",
                        str(concat_path),
                        "-c",
                        "copy",
                        str(output_path),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )
            except subprocess.CalledProcessError:
                subprocess.run(
                    [
                        "ffmpeg",
                        "-y",
                        "-f",
                        "concat",
                        "-safe",
                        "0",
                        "-i",
                        str(concat_path),
                        "-c:v",
                        "libx264",
                        "-preset",
                        "medium",
                        "-crf",
                        "20",
                        "-c:a",
                        "aac",
                        "-ar",
                        str(TARGET_STITCH_AUDIO_SAMPLE_RATE),
                        "-ac",
                        str(TARGET_STITCH_AUDIO_CHANNELS),
                        "-b:a",
                        TARGET_STITCH_AUDIO_BITRATE,
                        str(output_path),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )
        finally:
            concat_path.unlink(missing_ok=True)


def main() -> int:
    args = build_parser().parse_args()
    source_bundle = Path(args.source_bundle).resolve()
    manifest_path = Path(args.manifest).resolve() if args.manifest else infer_manifest_path(source_bundle)
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    downloads_dir = output_dir / "downloaded_videos"
    downloads_dir.mkdir(parents=True, exist_ok=True)

    structure = json.loads(source_bundle.read_text(encoding="utf-8"))
    manifest = load_manifest(manifest_path)
    for overlay_manifest in args.overlay_manifest:
        overlay = load_manifest(Path(overlay_manifest).resolve())
        manifest = merge_values(manifest, overlay)

    selected_indexes = parse_segment_selector(args.segments)
    raw_segments = structure.get("segments", []) if isinstance(structure.get("segments", []), list) else []
    segments = [
        segment for segment in raw_segments
        if isinstance(segment, dict) and (not selected_indexes or int(segment.get("index", 0) or 0) in selected_indexes)
    ]
    if not segments:
        raise RuntimeError("没有找到可执行的分段")

    settings = Settings(
        base_url=args.base_url.rstrip("/"),
        api_key=args.api_key,
        model=args.model,
        ratio=args.ratio,
        resolution=args.resolution,
        duration=args.duration,
        generate_audio=bool(args.generate_audio),
        audio_reference_urls=normalize_audio_refs(args.audio_reference),
        poll_interval_sec=args.poll_interval_sec,
        poll_timeout_sec=args.poll_timeout_sec,
        max_reference_images=args.max_reference_images,
        include_blocking_ref=bool(args.include_blocking_ref),
        require_blocking_ref=bool(args.require_blocking_ref),
        include_storyboard_ref=bool(args.include_storyboard_ref),
        require_character_refs=bool(args.require_character_refs),
        require_scene_ref=bool(args.require_scene_ref),
        register_assets=bool(args.register_assets),
        asset_group_name=str(args.asset_group_name or "").strip(),
        download_videos=bool(args.download_videos),
        stitch=bool(args.stitch),
        continue_on_error=bool(args.continue_on_error),
        dry_run=bool(args.dry_run),
    )

    headers = build_headers(settings.api_key)
    run_config = {
        "source_bundle": str(source_bundle),
        "manifest": str(manifest_path),
        "overlay_manifests": [str(Path(item).resolve()) for item in args.overlay_manifest],
        "output_dir": str(output_dir),
        "segments": [int(segment.get("index", 0) or 0) for segment in segments],
        "settings": settings.__dict__,
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    write_json(output_dir / "run_config.json", run_config)

    asset_records: dict[str, Any] = {}
    if settings.register_assets and not settings.dry_run:
        asset_records = register_reference_assets(segments, manifest, settings, headers)
        write_json(output_dir / "asset_records.json", asset_records)

    results: list[dict[str, Any]] = []
    downloaded_paths: list[Path] = []
    for segment in segments:
        segment_index = int(segment.get("index", 0) or 0)
        record: dict[str, Any] = {
            "segment_index": segment_index,
            "title": clean_field_text(segment.get("title", "")),
            "scene_name": clean_field_text(segment.get("scene_name", "")),
            "task_id": "",
            "status": "pending",
            "video_url": "",
            "downloaded_video_path": "",
            "warnings": [],
            "error": "",
        }
        try:
            references, warnings = collect_reference_images(segment, manifest, settings)
            if settings.register_assets and asset_records:
                references = apply_registered_asset_urls(references, asset_records)
            if not settings.dry_run:
                references = refresh_reference_submit_urls(references)
            prompt, payload = build_generation_payload(segment, manifest, references, settings)
            record["warnings"] = warnings
            record["reference_images"] = references
            record["prompt"] = prompt
            record["request_payload"] = payload

            if settings.dry_run:
                record["status"] = "dry_run"
                results.append(record)
                write_json(output_dir / "task_records.partial.json", results)
                continue

            submission = submit_task(settings.base_url, headers, payload)
            task_id = extract_task_id(submission)
            record["submission"] = submission
            record["task_id"] = task_id
            record["status"] = "submitted"
            write_json(output_dir / "task_records.partial.json", results + [record])

            status_response = poll_task(settings.base_url, headers, task_id, settings)
            record["status_response"] = status_response
            record["status"] = extract_task_status(status_response) or "unknown"
            record["progress"] = extract_task_progress(status_response)
            record["video_url"] = extract_task_video_url(status_response)

            if record["status"] not in {"success", "succeeded"}:
                data = status_response.get("data", {}) if isinstance(status_response.get("data", {}), dict) else {}
                raw = data.get("raw", {}) if isinstance(data.get("raw", {}), dict) else {}
                raw_data = raw.get("data", {}) if isinstance(raw.get("data", {}), dict) else {}
                error_message = clean_field_text(data.get("error", "")) or clean_field_text(raw_data.get("error", "")) or str(status_response)
                raise RuntimeError(f"第{segment_index}段生成失败: {error_message}")

            if settings.download_videos:
                video_url = str(record["video_url"]).strip()
                if not video_url:
                    raise RuntimeError(f"第{segment_index}段成功但返回缺少 video_url: {status_response}")
                download_path = downloads_dir / f"segment_{segment_index:03d}.mp4"
                download_binary_file(video_url, download_path, timeout=600)
                record["downloaded_video_path"] = str(download_path)
                downloaded_paths.append(download_path)

        except Exception as exc:
            record["status"] = "failed"
            record["error"] = str(exc)
            results.append(record)
            write_json(output_dir / "task_records.partial.json", results)
            if not settings.continue_on_error:
                write_json(output_dir / "task_records.json", results)
                raise
            continue

        results.append(record)
        write_json(output_dir / "task_records.partial.json", results)

    write_json(output_dir / "task_records.json", results)
    if settings.stitch and settings.download_videos and downloaded_paths:
        if len(downloaded_paths) != len([item for item in results if item.get("status") in {"success", "succeeded"}]):
            raise RuntimeError("分段下载数量与成功任务数量不一致，拒绝拼接")
        stitched_path = output_dir / args.stitched_name
        stitch_videos(sorted(downloaded_paths), stitched_path)
        write_json(
            output_dir / "final_artifacts.json",
            {
                "stitched_video": str(stitched_path),
                "downloaded_segments": [str(path) for path in sorted(downloaded_paths)],
            },
        )
        print(stitched_path)
    else:
        print(output_dir / "task_records.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
