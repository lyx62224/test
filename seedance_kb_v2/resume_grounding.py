from __future__ import annotations

import argparse
import json
from pathlib import Path

from .compat import load_manifest, render_overlays, resolve_vision_llm_config, write_json, write_stage_checkpoint
from .bundle import strip_redundant_segment_arrows_v2
from .llm_client import LLMClient
from .models import LLMClientConfig
from .overlay_grounding import ground_overlays_from_scene_images_v2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Resume only the vision grounding stage for an existing v2 run")
    parser.add_argument("--output-dir", required=True, help="已有 v2 输出目录")
    parser.add_argument("--stem", required=True, help="输出文件 stem，例如 测试2")
    parser.add_argument("--vision-llm-provider", choices=["openai_compatible", "gemini_openai_compatible"], help="vision provider")
    parser.add_argument("--vision-api-key", help="vision API Key")
    parser.add_argument("--vision-base-url", help="vision Base URL")
    parser.add_argument("--vision-model", help="vision 模型名")
    parser.add_argument("--vision-timeout", type=int, default=180, help="vision 超时时间（秒）")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    output_dir = Path(args.output_dir)
    stem = args.stem

    payload_path = output_dir / f"{stem}_05_segment_blocking_v2_payload.json"
    if not payload_path.exists():
        payload_path = output_dir / f"{stem}_structured.json"
    if not payload_path.exists():
        parser.error(f"未找到可继续 grounding 的结构文件: {payload_path}")

    manifest_path = output_dir / f"{stem}_resolved_manifest.json"
    if not manifest_path.exists():
        parser.error(f"未找到 manifest: {manifest_path}")

    vision_provider, vision_api_key, vision_base_url, vision_model = resolve_vision_llm_config(args)
    if not all([vision_api_key, vision_base_url, vision_model]):
        parser.error("resume_grounding 必须提供完整的 vision 配置：api key / base url / model")

    bundle = json.loads(payload_path.read_text(encoding="utf-8"))
    manifest = load_manifest(manifest_path)
    llm = LLMClient(
        LLMClientConfig(
            base_url=vision_base_url,
            api_key=vision_api_key,
            model=vision_model,
            backend=vision_provider,
            timeout=args.vision_timeout,
        )
    )

    bundle, overlay_grounding_payload = ground_overlays_from_scene_images_v2(bundle, manifest, llm)
    bundle = strip_redundant_segment_arrows_v2(bundle)
    write_json(output_dir / f"{stem}_07_overlay_image_grounding_v2_payload.json", overlay_grounding_payload)
    write_stage_checkpoint(
        output_dir,
        stem,
        "07_overlay_image_grounding_v2",
        {
            "scene_grounded": len((overlay_grounding_payload or {}).get("scene_grounding", [])),
            "segment_grounded": len((overlay_grounding_payload or {}).get("segment_grounding", [])),
        },
    )
    write_json(output_dir / f"{stem}_structured_grounded.json", bundle)
    overlay_paths = render_overlays(bundle, manifest, output_dir, stem, None)
    write_json(output_dir / f"{stem}_grounded_overlay_summary.json", {"overlay_outputs": overlay_paths})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
