from __future__ import annotations

import argparse
import json
import os
import shutil
from pathlib import Path

from seedance_kb_v2.compat import (
    DEFAULT_IMAGE_API_URL,
    DEFAULT_IMAGE_MODEL,
    DEFAULT_IMAGE_SIZE,
    build_seedance_markdown_from_compiled,
    build_seedance_reference_bundle,
    clean_field_text,
    download_binary_file,
    ensure_dir,
    render_overlays,
    safe_filename,
    write_json,
    write_markdown_outputs,
    write_stage_checkpoint,
)
from seedance_kb_v2.models import PipelineV2Settings
from seedance_kb_v2.normalizers import coalesce_physical_scenes_v2, normalize_seedance_compiled_v2
from seedance_kb_v2.video_generation import DEFAULT_VIDEO_API_BASE_URL, DEFAULT_VIDEO_MODEL, build_seedance_segment_video_prompt, generate_seedance_videos_v2
from seedance_kb_v2.image_generation import generate_scene_images_v2


DEFAULT_REFERENCE_USAGE = "人物外观以人物参考图为准，空间结构以场景参考图为准，人物左右、前后层级与主要站位落点以站位图为准。"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="基于已有 structured.json + manifest 重建参考图、storyboard 与 Seedance2.0 视频输出。")
    parser.add_argument("--source-bundle", required=True, help="已有 structured.json 路径")
    parser.add_argument("--source-manifest", required=True, help="已有 resolved_manifest.json 路径")
    parser.add_argument("--input", required=True, help="原始剧本路径，仅用于输出元信息")
    parser.add_argument("--output-dir", required=True, help="新的输出目录")
    parser.add_argument("--regenerate-scene-images", action="store_true", help="基于当前 bundle 重新生成空场景图，而不是复用旧场景图")
    parser.add_argument("--image-api-url", default=DEFAULT_IMAGE_API_URL, help="生图 API URL")
    parser.add_argument("--image-model", default=DEFAULT_IMAGE_MODEL, help="生图模型名")
    parser.add_argument("--image-size", default=DEFAULT_IMAGE_SIZE, help="生图尺寸")
    parser.add_argument("--image-api-key", help="可选生图 API Key")
    parser.add_argument("--image-timeout", type=int, default=300, help="生图与下载超时秒数")
    parser.add_argument("--generate-videos", action="store_true", help="调用 Seedance2.0 重新生成视频")
    parser.add_argument("--video-api-base-url", default=DEFAULT_VIDEO_API_BASE_URL, help="Seedance2.0 API 基础地址")
    parser.add_argument("--video-api-key", help="可选 Seedance2.0 API Key")
    parser.add_argument("--video-model", default=DEFAULT_VIDEO_MODEL, help="Seedance2.0 模型名")
    parser.add_argument("--video-ratio", default="16:9", help="视频宽高比")
    parser.add_argument("--video-resolution", help="可选视频分辨率，例如 720p")
    parser.add_argument("--video-without-audio", action="store_true", help="关闭视频音频")
    parser.add_argument("--video-poll-interval", type=int, default=15, help="视频任务轮询间隔秒数")
    parser.add_argument("--video-poll-timeout", type=int, default=1800, help="单段视频任务轮询超时秒数")
    return parser


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _copy_reference_images(source_map: dict[str, str], target_dir: Path, stem: str, suffix: str) -> dict[str, str]:
    ensure_dir(target_dir)
    result: dict[str, str] = {}
    for name, source_text in source_map.items():
        label = clean_field_text(name)
        if not label:
            continue
        source = Path(str(source_text))
        if not source.exists():
            continue
        output_path = target_dir / f"{stem}_{safe_filename(label)}_{suffix}{source.suffix.lower() or '.png'}"
        shutil.copy2(source, output_path)
        result[label] = str(output_path)
    return result


def _normalize_storyboard(bundle: dict, manifest: dict) -> dict:
    valid_indexes = {int(segment.get("index", 0) or 0) for segment in bundle.get("segments", []) if isinstance(segment, dict)}
    compiled = normalize_seedance_compiled_v2(bundle.get("seedance_compiled", {}) if isinstance(bundle.get("seedance_compiled", {}), dict) else {}, valid_indexes)
    base_segments = {int(segment.get("index", 0) or 0): segment for segment in bundle.get("segments", []) if isinstance(segment, dict)}
    scenes_by_name = {
        clean_field_text(scene.get("name", "")): scene
        for scene in bundle.get("scenes", [])
        if isinstance(scene, dict) and clean_field_text(scene.get("name", ""))
    }
    for compiled_segment in compiled.get("segments", []):
        index = int(compiled_segment.get("index", 0) or 0)
        base_segment = base_segments.get(index, {})
        scene_name = clean_field_text(base_segment.get("scene_name", ""))
        scene = scenes_by_name.get(scene_name, {})
        ref_bundle = build_seedance_reference_bundle(base_segment, scene if isinstance(scene, dict) else {}, manifest)
        compiled_segment["reference_bindings"] = {
            "character_refs": [
                {
                    "name": item.get("name", ""),
                    "ref_label": item.get("ref_label", ""),
                    "asset_path": item.get("asset_path", ""),
                }
                for item in ref_bundle.get("characters", [])
                if isinstance(item, dict)
            ],
            "scene_ref": {
                "name": ref_bundle.get("scene", {}).get("name", ""),
                "ref_label": ref_bundle.get("scene", {}).get("ref_label", ""),
                "asset_path": ref_bundle.get("scene", {}).get("asset_path", ""),
            },
            "blocking_ref": {
                "name": ref_bundle.get("blocking", {}).get("name", ""),
                "ref_label": ref_bundle.get("blocking", {}).get("ref_label", ""),
                "asset_path": ref_bundle.get("blocking", {}).get("asset_path", ""),
            },
        }
        if not clean_field_text(compiled_segment.get("reference_usage", "")):
            compiled_segment["reference_usage"] = DEFAULT_REFERENCE_USAGE
    return compiled


def _save_prompt_bundle(bundle: dict, output_dir: Path, stem: str) -> None:
    compiled = bundle.get("seedance_compiled", {}) if isinstance(bundle.get("seedance_compiled", {}), dict) else {}
    base_segments = {int(segment.get("index", 0) or 0): segment for segment in bundle.get("segments", []) if isinstance(segment, dict)}
    parts = [
        f"# {stem} 完整提示词汇总",
        "",
        "## Seedance2.0 Storyboard",
        "",
        bundle.get("seedance_markdown", "").rstrip(),
        "",
        "## 最终视频 Prompt",
        "",
    ]
    for compiled_segment in compiled.get("segments", []):
        if not isinstance(compiled_segment, dict):
            continue
        index = int(compiled_segment.get("index", 0) or 0)
        base_segment = base_segments.get(index, {})
        scene_name = clean_field_text(base_segment.get("scene_name", ""))
        parts.append(f"### 第{index}段")
        if scene_name:
            parts.append(f"场景：{scene_name}")
        parts.append("")
        parts.append("```text")
        parts.append(build_seedance_segment_video_prompt({**base_segment, **compiled_segment}))
        parts.append("```")
        parts.append("")
    (output_dir / f"{stem}_完整提示词汇总.md").write_text("\n".join(parts).strip() + "\n", encoding="utf-8")


def _download_videos(records: list[dict], output_dir: Path) -> list[str]:
    ensure_dir(output_dir)
    outputs: list[str] = []
    for record in records:
        if not isinstance(record, dict):
            continue
        index = int(record.get("segment_index", 0) or 0)
        url = str(record.get("oss_url", "")).strip() or str(record.get("video_url", "")).strip()
        if not url:
            continue
        output_path = output_dir / f"segment_{index:03d}.mp4"
        download_binary_file(url, output_path, timeout=300)
        outputs.append(str(output_path))
    return outputs


def main() -> int:
    args = build_parser().parse_args()
    source_bundle_path = Path(args.source_bundle).resolve()
    source_manifest_path = Path(args.source_manifest).resolve()
    output_dir = Path(args.output_dir).resolve()
    input_path = Path(args.input).resolve()
    stem = input_path.stem

    ensure_dir(output_dir)
    references_dir = output_dir / "references"
    characters_dir = references_dir / "characters"
    scenes_dir = references_dir / "scenes"
    blocking_dir = references_dir / "blocking"
    videos_dir = output_dir / "videos"
    for path in [references_dir, characters_dir, scenes_dir, blocking_dir, videos_dir]:
        ensure_dir(path)

    bundle = _load_json(source_bundle_path)
    manifest = _load_json(source_manifest_path)
    bundle = coalesce_physical_scenes_v2(bundle)

    write_stage_checkpoint(output_dir, stem, "90_rebuild_from_existing_started", {"source_bundle": str(source_bundle_path), "source_manifest": str(source_manifest_path)})

    manifest["character_image_paths"] = _copy_reference_images(manifest.get("character_image_paths", {}), characters_dir, stem, "character")
    manifest["character_refs"] = dict(manifest.get("character_image_paths", {}))
    if args.regenerate_scene_images:
        manifest["scene_image_paths"] = {}
        manifest["scene_refs"] = {}
        manifest["scene_image_urls"] = {}
        scene_settings = PipelineV2Settings(
            input_path=input_path,
            output_dir=scenes_dir,
            selected_segments=set(),
            seed_descriptions=None,
            manifest_path=None,
            style_reference_path=None,
            kb_dir=None,
            kb_top_k=0,
            generate_character_images=False,
            regenerate_character_images=False,
            generate_scene_images=True,
            regenerate_scene_images=True,
            image_api_url=args.image_api_url,
            image_model=args.image_model,
            image_size=args.image_size,
            image_api_key=args.image_api_key or os.environ.get("IMAGE_API_KEY"),
            image_timeout=args.image_timeout,
            generate_videos=False,
            video_api_base_url=args.video_api_base_url,
            video_api_key=args.video_api_key or os.environ.get("VIDEO_API_KEY"),
            video_model=args.video_model,
            video_ratio=args.video_ratio,
            video_resolution=args.video_resolution,
            video_generate_audio=not args.video_without_audio,
            video_poll_interval=args.video_poll_interval,
            video_poll_timeout=args.video_poll_timeout,
        )
        scene_image_records = generate_scene_images_v2(bundle, manifest, scenes_dir, stem, scene_settings)
    else:
        manifest["scene_image_paths"] = _copy_reference_images(manifest.get("scene_image_paths", {}), scenes_dir, stem, "scene")
        scene_image_records = []
    manifest["scene_refs"] = dict(manifest.get("scene_image_paths", {}))
    write_stage_checkpoint(
        output_dir,
        stem,
        "91_reference_assets_ready",
        {
            "character_refs": len(manifest.get("character_image_paths", {})),
            "scene_refs": len(manifest.get("scene_image_paths", {})),
            "scene_images_regenerated": bool(args.regenerate_scene_images),
        },
    )

    render_overlays(bundle, manifest, blocking_dir, stem, None)
    blocking_assets_path = blocking_dir / f"{stem}_blocking_assets.json"
    blocking_map_path = blocking_dir / f"{stem}_segment_blocking_image_map.json"
    if blocking_assets_path.exists():
        shutil.copy2(blocking_assets_path, output_dir / blocking_assets_path.name)
    if blocking_map_path.exists():
        shutil.copy2(blocking_map_path, output_dir / blocking_map_path.name)
    write_stage_checkpoint(
        output_dir,
        stem,
        "92_blocking_assets_ready",
        {
            "segment_blocking_refs": len(manifest.get("segment_blocking_refs", {})),
            "blocking_dir": str(blocking_dir),
        },
    )

    bundle["seedance_compiled"] = _normalize_storyboard(bundle, manifest)
    bundle["seedance_markdown"] = build_seedance_markdown_from_compiled(bundle["seedance_compiled"], bundle, manifest)
    write_markdown_outputs(bundle, manifest, output_dir, stem)
    write_json(output_dir / f"{stem}_08_storyboard_with_refs_v2_payload.json", bundle["seedance_compiled"])
    write_json(output_dir / f"{stem}_resolved_manifest.json", manifest)
    write_json(output_dir / f"{stem}_structured.json", bundle)
    if scene_image_records:
        write_json(output_dir / f"{stem}_scene_image_tasks.json", scene_image_records)
    _save_prompt_bundle(bundle, output_dir, stem)
    write_stage_checkpoint(output_dir, stem, "93_storyboard_rebuilt", {"segments": len(bundle.get("seedance_compiled", {}).get("segments", []))})

    video_generation_records: list[dict] = []
    downloaded_videos: list[str] = []
    if args.generate_videos:
        settings = PipelineV2Settings(
            input_path=input_path,
            output_dir=output_dir,
            selected_segments=set(),
            seed_descriptions=None,
            manifest_path=None,
            style_reference_path=None,
            kb_dir=None,
            kb_top_k=0,
            generate_character_images=False,
            regenerate_character_images=False,
            generate_scene_images=False,
            regenerate_scene_images=False,
            image_api_url=DEFAULT_IMAGE_API_URL,
            image_model=DEFAULT_IMAGE_MODEL,
            image_size=DEFAULT_IMAGE_SIZE,
            image_api_key=None,
            image_timeout=300,
            generate_videos=True,
            video_api_base_url=args.video_api_base_url,
            video_api_key=args.video_api_key or os.environ.get("VIDEO_API_KEY"),
            video_model=args.video_model,
            video_ratio=args.video_ratio,
            video_resolution=args.video_resolution,
            video_generate_audio=not args.video_without_audio,
            video_poll_interval=args.video_poll_interval,
            video_poll_timeout=args.video_poll_timeout,
        )
        video_generation_records = generate_seedance_videos_v2(bundle, manifest, output_dir, stem, settings)
        write_json(output_dir / f"{stem}_video_generation_tasks.json", video_generation_records)
        downloaded_videos = _download_videos(video_generation_records, videos_dir)
        write_stage_checkpoint(
            output_dir,
            stem,
            "94_video_generation_finished",
            {
                "segments": len(video_generation_records),
                "success_segments": len([item for item in video_generation_records if item.get("oss_url") or item.get("video_url")]),
                "downloaded_videos": len(downloaded_videos),
            },
        )

    summary = {
        "input": str(input_path),
        "source_bundle": str(source_bundle_path),
        "source_manifest": str(source_manifest_path),
        "output_dir": str(output_dir),
        "character_reference_outputs": sorted(str(path) for path in characters_dir.glob("*")),
        "scene_reference_outputs": sorted(str(path) for path in scenes_dir.glob("*")),
        "blocking_reference_outputs": sorted(str(path) for path in blocking_dir.glob("*.png")),
        "video_outputs": downloaded_videos,
        "seedance_model": args.video_model,
        "video_ratio": args.video_ratio,
    }
    write_json(output_dir / f"{stem}_rebuild_summary.json", summary)
    write_stage_checkpoint(output_dir, stem, "95_rebuild_complete", summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
