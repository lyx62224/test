from __future__ import annotations

import argparse
import base64
import io
import json
import mimetypes
import os
from pathlib import Path

from PIL import Image

from seedance_kb_v2.compat import clean_field_text, post_json_with_retries, save_generated_image, safe_filename, write_json


DEFAULT_API_URL = "https://api.qnaigc.com/v1/images/edits"
DEFAULT_MODEL = "openai/gpt-image-2"
DEFAULT_SIZE = "1024x1024"
DEFAULT_QUALITY = "auto"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="用 Qiniu/QNAIGC 的 image edits 直接生成人物参考图。")
    parser.add_argument("--source-bundle", required=True, help="structured.json 路径，用于读取角色 prompt")
    parser.add_argument("--output-dir", required=True, help="输出目录")
    parser.add_argument("--character-source", action="append", default=[], help="角色参考图映射，格式：角色名=/绝对路径/ref.png")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="图生图接口")
    parser.add_argument("--api-key", default=os.environ.get("IMAGE_API_KEY", ""), help="API Key")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="模型名")
    parser.add_argument("--size", default=DEFAULT_SIZE, help="输出尺寸")
    parser.add_argument("--quality", default=DEFAULT_QUALITY, help="质量参数")
    parser.add_argument("--timeout", type=int, default=300, help="单次请求超时秒数")
    return parser


def parse_character_sources(values: list[str]) -> dict[str, Path]:
    mapping: dict[str, Path] = {}
    for value in values:
        text = str(value or "").strip()
        if not text or "=" not in text:
            continue
        name, raw_path = text.split("=", 1)
        label = clean_field_text(name)
        path = Path(raw_path.strip()).expanduser().resolve()
        if label and path.exists():
            mapping[label] = path
    return mapping


def data_uri_for_image(path: Path) -> str:
    image = Image.open(path)
    if max(image.size) > 768:
        image.thumbnail((768, 768))
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
        return f"data:image/png;base64,{encoded}"
    mime_type = mimetypes.guess_type(path.name)[0] or "image/png"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def main() -> int:
    args = build_parser().parse_args()
    bundle = json.loads(Path(args.source_bundle).read_text(encoding="utf-8"))
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    character_sources = parse_character_sources(args.character_source)
    if not args.api_key:
        raise SystemExit("缺少 --api-key 或 IMAGE_API_KEY")

    headers = {"Authorization": f"Bearer {args.api_key}"}
    records: list[dict[str, str]] = []
    for character in bundle.get("characters", []):
        if not isinstance(character, dict):
            continue
        name = clean_field_text(character.get("name", ""))
        if not name or name not in character_sources:
            continue
        prompt = clean_field_text(character.get("image_prompt", "")) or clean_field_text(character.get("description", ""))
        if not prompt:
            continue
        payload = {
            "model": args.model,
            "prompt": prompt,
            "image": [data_uri_for_image(character_sources[name])],
            "size": args.size,
            "quality": args.quality,
            "n": 1,
        }
        response = post_json_with_retries(
            url=args.api_url,
            payload=payload,
            headers=headers,
            timeout=args.timeout,
            retries=2,
            retry_delay_sec=8,
        )
        output_path = output_dir / f"{safe_filename(name)}_qnaigc_character.png"
        save_generated_image(response, output_path, timeout=args.timeout)
        records.append(
            {
                "character": name,
                "source_path": str(character_sources[name]),
                "output_path": str(output_path),
                "prompt": prompt,
                "request_mode": "edit_data_uri",
            }
        )

    if not records:
        raise SystemExit("没有生成任何角色图，请检查 --character-source")
    write_json(output_dir / "character_generation_tasks.json", records)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
