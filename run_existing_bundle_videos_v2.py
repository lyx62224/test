from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from seedance_kb_v2.compat import download_binary_file, load_manifest, parse_segment_selector, write_json
from seedance_kb_v2.models import PipelineV2Settings
from seedance_kb_v2.video_generation import DEFAULT_VIDEO_API_BASE_URL, DEFAULT_VIDEO_MODEL, generate_seedance_videos_v2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Use an existing bundle/manifest to generate selected Seedance video segments directly.")
    parser.add_argument("--bundle", required=True, help="Existing structured.json path")
    parser.add_argument("--manifest", required=True, help="Existing resolved_manifest.json path")
    parser.add_argument("--overlay-manifest", action="append", default=[], help="Optional overlay manifest, repeatable")
    parser.add_argument("--output-dir", required=True, help="Output directory")
    parser.add_argument("--segments", help="Optional segment selector such as 1 or 1,3-4")
    parser.add_argument("--stem", default="existing_bundle", help="Output stem")
    parser.add_argument("--video-api-base-url", default=DEFAULT_VIDEO_API_BASE_URL, help="Video API base URL")
    parser.add_argument("--video-api-key", default=os.environ.get("VIDEO_API_KEY") or "", help="Video API key")
    parser.add_argument("--video-model", default=DEFAULT_VIDEO_MODEL, help="Video model")
    parser.add_argument("--video-ratio", default="9:16", help="Video ratio")
    parser.add_argument("--video-resolution", default="720p", help="Video resolution")
    parser.add_argument("--video-without-audio", action="store_true", help="Disable audio generation")
    parser.add_argument("--video-audio-reference", action="append", default=[], help="Optional global audio reference URL, repeatable")
    parser.add_argument("--video-poll-interval", type=int, default=15, help="Polling interval in seconds")
    parser.add_argument("--video-poll-timeout", type=int, default=1800, help="Polling timeout in seconds")
    parser.add_argument("--download-videos", action=argparse.BooleanOptionalAction, default=True, help="Download generated videos")
    return parser


def merge_values(base: Any, overlay: Any) -> Any:
    if isinstance(base, dict) and isinstance(overlay, dict):
        merged = dict(base)
        for key, value in overlay.items():
            merged[key] = merge_values(merged.get(key), value)
        return merged
    return overlay


def normalize_audio_refs(values: list[str]) -> tuple[str, ...]:
    refs: list[str] = []
    for value in values:
        for item in str(value or "").replace("\n", ",").split(","):
            text = item.strip()
            if text and text not in refs:
                refs.append(text)
    return tuple(refs)


def filter_bundle(bundle: dict[str, Any], selected_segments: set[int]) -> dict[str, Any]:
    if not selected_segments:
        return bundle
    filtered = dict(bundle)
    filtered["segments"] = [
        dict(segment)
        for segment in bundle.get("segments", [])
        if isinstance(segment, dict) and int(segment.get("index", 0) or 0) in selected_segments
    ]
    compiled = dict(bundle.get("seedance_compiled", {}) if isinstance(bundle.get("seedance_compiled", {}), dict) else {})
    compiled["segments"] = [
        dict(segment)
        for segment in compiled.get("segments", [])
        if isinstance(segment, dict) and int(segment.get("index", 0) or 0) in selected_segments
    ]
    filtered["seedance_compiled"] = compiled
    return filtered


def main() -> int:
    args = build_parser().parse_args()
    bundle_path = Path(args.bundle).resolve()
    manifest_path = Path(args.manifest).resolve()
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    downloads_dir = output_dir / "downloaded_videos"
    downloads_dir.mkdir(parents=True, exist_ok=True)

    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    manifest = load_manifest(manifest_path)
    for overlay_path in args.overlay_manifest:
        manifest = merge_values(manifest, load_manifest(Path(overlay_path).resolve()))

    selected_segments = parse_segment_selector(args.segments)
    bundle = filter_bundle(bundle, selected_segments)

    settings = PipelineV2Settings(
        input_path=bundle_path,
        output_dir=output_dir,
        selected_segments=selected_segments,
        seed_descriptions=None,
        manifest_path=manifest_path,
        style_reference_path=None,
        kb_dir=None,
        kb_top_k=0,
        generate_character_images=False,
        regenerate_character_images=False,
        generate_scene_images=False,
        regenerate_scene_images=False,
        image_api_url="",
        image_edit_api_url="",
        image_model="",
        image_size="",
        image_quality="",
        image_api_key=None,
        image_timeout=0,
        generate_videos=True,
        video_api_base_url=args.video_api_base_url,
        video_api_key=args.video_api_key,
        video_model=args.video_model,
        video_ratio=args.video_ratio,
        video_resolution=args.video_resolution,
        video_generate_audio=not args.video_without_audio,
        video_poll_interval=args.video_poll_interval,
        video_poll_timeout=args.video_poll_timeout,
        video_audio_reference_urls=normalize_audio_refs(args.video_audio_reference),
    )

    write_json(
        output_dir / "run_config.json",
        {
            "bundle": str(bundle_path),
            "manifest": str(manifest_path),
            "overlay_manifests": [str(Path(item).resolve()) for item in args.overlay_manifest],
            "selected_segments": sorted(selected_segments),
            "video_settings": {
                "video_api_base_url": args.video_api_base_url,
                "video_model": args.video_model,
                "video_ratio": args.video_ratio,
                "video_resolution": args.video_resolution,
                "video_generate_audio": not args.video_without_audio,
                "video_audio_reference_urls": list(settings.video_audio_reference_urls),
                "video_poll_interval": args.video_poll_interval,
                "video_poll_timeout": args.video_poll_timeout,
            },
        },
    )

    records = generate_seedance_videos_v2(bundle, manifest, output_dir, args.stem, settings)
    write_json(output_dir / f"{args.stem}_video_generation_tasks.json", records)

    if args.download_videos:
        for record in records:
            segment_index = int(record.get("segment_index", 0) or 0)
            url = str(record.get("oss_url", "") or record.get("video_url", "")).strip()
            if not url:
                continue
            target = downloads_dir / f"segment_{segment_index:03d}.mp4"
            download_binary_file(url, target, timeout=600)
            record["downloaded_video_path"] = str(target)
        write_json(output_dir / f"{args.stem}_video_generation_tasks.json", records)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
