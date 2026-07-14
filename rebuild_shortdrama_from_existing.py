from __future__ import annotations

import argparse
import json
import os
import shutil
from pathlib import Path
from typing import Any

from seedance_kb_v2.compat import (
    DEFAULT_IMAGE_API_URL,
    DEFAULT_IMAGE_EDIT_API_URL,
    DEFAULT_IMAGE_MODEL,
    DEFAULT_IMAGE_QUALITY,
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
from seedance_kb_v2.llm_client import LLMClient
from seedance_kb_v2.models import LLMClientConfig
from seedance_kb_v2.models import PipelineV2Settings
from seedance_kb_v2.normalizers import coalesce_physical_scenes_v2, normalize_seedance_compiled_v2
from seedance_kb_v2.video_generation import DEFAULT_VIDEO_API_BASE_URL, DEFAULT_VIDEO_MODEL, build_seedance_segment_video_prompt, generate_seedance_videos_v2
from seedance_kb_v2.image_generation import generate_character_images_v2, generate_scene_images_v2
from seedance_kb_v2.overlay_grounding import ground_overlays_from_scene_images_v2


DEFAULT_REFERENCE_USAGE = "人物外观以人物参考图为准，空间结构以场景参考图为准，人物左右、前后层级与主要站位落点以站位图为准。"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="基于已有 structured.json + manifest 重建参考图、storyboard 与 Seedance2.0 视频输出。")
    parser.add_argument("--source-bundle", required=True, help="已有 structured.json 路径")
    parser.add_argument("--source-manifest", required=True, help="已有 resolved_manifest.json 路径")
    parser.add_argument("--input", required=True, help="原始剧本路径，仅用于输出元信息")
    parser.add_argument("--output-dir", required=True, help="新的输出目录")
    parser.add_argument("--generate-character-images", action="store_true", help="基于当前 bundle 重新生成角色参考图，而不是复用旧角色图")
    parser.add_argument("--regenerate-character-images", action="store_true", help="即使已有角色图路径，也强制重新生成")
    parser.add_argument("--regenerate-scene-images", action="store_true", help="基于当前 bundle 重新生成空场景图，而不是复用旧场景图")
    parser.add_argument("--image-api-url", default=DEFAULT_IMAGE_API_URL, help="生图 API URL")
    parser.add_argument("--image-edit-api-url", default=DEFAULT_IMAGE_EDIT_API_URL, help="图生图 API URL")
    parser.add_argument("--image-model", default=DEFAULT_IMAGE_MODEL, help="生图模型名")
    parser.add_argument("--image-size", default=DEFAULT_IMAGE_SIZE, help="生图尺寸")
    parser.add_argument("--image-quality", default=DEFAULT_IMAGE_QUALITY, help="生图质量参数")
    parser.add_argument("--image-api-key", help="可选生图 API Key")
    parser.add_argument("--image-timeout", type=int, default=300, help="生图与下载超时秒数")
    parser.add_argument("--vision-llm-provider", choices=["openai_compatible", "gemini_openai_compatible"], default="openai_compatible", help="用于 blocking 视觉校准的 vision provider")
    parser.add_argument("--vision-api-key", help="用于 blocking 视觉校准的 vision API Key")
    parser.add_argument("--vision-base-url", help="用于 blocking 视觉校准的 vision Base URL")
    parser.add_argument("--vision-model", help="用于 blocking 视觉校准的 vision 模型名")
    parser.add_argument("--vision-timeout", type=int, default=180, help="用于 blocking 视觉校准的 vision 超时秒数")
    parser.add_argument("--generate-videos", action="store_true", help="调用 Seedance2.0 重新生成视频")
    parser.add_argument("--video-api-base-url", default=DEFAULT_VIDEO_API_BASE_URL, help="Seedance2.0 API 基础地址")
    parser.add_argument("--video-api-key", help="可选 Seedance2.0 API Key")
    parser.add_argument("--video-model", default=DEFAULT_VIDEO_MODEL, help="Seedance2.0 模型名")
    parser.add_argument("--video-ratio", default="16:9", help="视频宽高比")
    parser.add_argument("--video-resolution", help="可选视频分辨率，例如 720p")
    parser.add_argument("--video-without-audio", action="store_true", help="关闭视频音频")
    parser.add_argument("--video-audio-reference", action="append", default=[], help="可选参考背景音 URL，可重复传入，支持逗号分隔多个 URL")
    parser.add_argument("--video-poll-interval", type=int, default=15, help="视频任务轮询间隔秒数")
    parser.add_argument("--video-poll-timeout", type=int, default=1800, help="单段视频任务轮询超时秒数")
    return parser


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _http_url(value: Any) -> str:
    text = clean_field_text(value)
    if text.startswith(("http://", "https://", "asset://")):
        return text
    return ""


def _normalize_video_audio_references(values: list[str] | tuple[str, ...] | None) -> tuple[str, ...]:
    refs: list[str] = []
    for value in values or []:
        for item in str(value or "").replace("\n", ",").split(","):
            text = item.strip()
            if text and text not in refs:
                refs.append(text)
    return tuple(refs)


def _path_key(value: str | Path) -> str:
    try:
        return str(Path(value).expanduser().resolve())
    except Exception:
        return str(Path(value).expanduser())


def _find_reference_search_root(*paths: Path) -> Path | None:
    for path in paths:
        for parent in [path, *path.parents]:
            if parent.name == "output":
                return parent
    return paths[0].parent if paths else None


def _build_reference_url_lookup(search_root: Path | None) -> dict[str, dict[str, str]]:
    lookup = {
        "character_by_label": {},
        "scene_by_label": {},
        "character_by_path": {},
        "scene_by_path": {},
    }
    if search_root is None or not search_root.exists():
        return lookup

    for path in sorted(search_root.rglob("*.json")):
        if not path.is_file():
            continue
        name = path.name
        if not (
            name.endswith("_resolved_manifest.json")
            or name.endswith("_character_image_tasks.json")
            or name.endswith("_scene_image_tasks.json")
        ):
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue

        if isinstance(payload, dict):
            for kind in ["character", "scene"]:
                urls = payload.get(f"{kind}_image_urls", {})
                source_paths = payload.get(f"{kind}_image_paths", {})
                if not isinstance(urls, dict):
                    continue
                for label, url_value in urls.items():
                    label_text = clean_field_text(label)
                    url_text = _http_url(url_value)
                    if not label_text or not url_text:
                        continue
                    lookup[f"{kind}_by_label"].setdefault(label_text, url_text)
                    source_text = clean_field_text(source_paths.get(label_text, "")) if isinstance(source_paths, dict) else ""
                    if source_text:
                        lookup[f"{kind}_by_path"].setdefault(_path_key(source_text), url_text)
        elif isinstance(payload, list):
            for item in payload:
                if not isinstance(item, dict):
                    continue
                kind = "character" if "character" in item else "scene" if "scene" in item else ""
                if not kind:
                    continue
                label_text = clean_field_text(item.get(kind, ""))
                url_text = _http_url(item.get("image_url", ""))
                output_path = clean_field_text(item.get("output_path", ""))
                if label_text and url_text:
                    lookup[f"{kind}_by_label"].setdefault(label_text, url_text)
                if output_path and url_text:
                    lookup[f"{kind}_by_path"].setdefault(_path_key(output_path), url_text)
    return lookup


def _copy_reference_images(
    source_map: dict[str, str],
    source_urls: dict[str, str],
    target_dir: Path,
    stem: str,
    suffix: str,
    *,
    kind: str,
    url_lookup: dict[str, dict[str, str]],
) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    ensure_dir(target_dir)
    result_paths: dict[str, str] = {}
    result_urls: dict[str, str] = {}
    source_paths: dict[str, str] = {}
    for name, source_text in source_map.items():
        label = clean_field_text(name)
        if not label:
            continue
        source = Path(str(source_text))
        if not source.exists():
            continue
        output_path = target_dir / f"{stem}_{safe_filename(label)}_{suffix}{source.suffix.lower() or '.png'}"
        shutil.copy2(source, output_path)
        source_key = _path_key(source)
        result_paths[label] = str(output_path)
        source_paths[label] = str(source)
        direct_url = _http_url(source_urls.get(label, "")) if isinstance(source_urls, dict) else ""
        recovered_url = (
            direct_url
            or url_lookup.get(f"{kind}_by_path", {}).get(source_key, "")
            or url_lookup.get(f"{kind}_by_label", {}).get(label, "")
        )
        if recovered_url:
            result_urls[label] = recovered_url
    return result_paths, result_urls, source_paths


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


def _save_prompt_bundle(bundle: dict, manifest: dict, output_dir: Path, stem: str) -> None:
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
        parts.append(build_seedance_segment_video_prompt({**base_segment, **compiled_segment}, manifest))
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
    reference_url_lookup = _build_reference_url_lookup(_find_reference_search_root(source_bundle_path, source_manifest_path, output_dir))

    write_stage_checkpoint(output_dir, stem, "90_rebuild_from_existing_started", {"source_bundle": str(source_bundle_path), "source_manifest": str(source_manifest_path)})

    character_image_records: list[dict] = []
    if args.generate_character_images:
        previous_character_paths = dict(manifest.get("character_image_paths", {})) if isinstance(manifest.get("character_image_paths", {}), dict) else {}
        previous_character_urls = dict(manifest.get("character_image_urls", {})) if isinstance(manifest.get("character_image_urls", {}), dict) else {}
        manifest["character_image_paths"] = {}
        manifest["character_image_urls"] = {}
        manifest["character_refs"] = {}
        manifest["character_source_image_paths"] = previous_character_paths
        manifest["character_source_image_urls"] = previous_character_urls
        character_settings = PipelineV2Settings(
            input_path=input_path,
            output_dir=characters_dir,
            selected_segments=set(),
            seed_descriptions=None,
            manifest_path=None,
            style_reference_path=None,
            kb_dir=None,
            kb_top_k=0,
            generate_character_images=True,
            regenerate_character_images=args.regenerate_character_images,
            generate_scene_images=False,
            regenerate_scene_images=False,
            image_api_url=args.image_api_url,
            image_edit_api_url=args.image_edit_api_url,
            image_model=args.image_model,
            image_size=args.image_size,
            image_quality=args.image_quality,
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
        character_image_records = generate_character_images_v2(bundle, manifest, characters_dir, stem, character_settings)
    else:
        copied_paths, copied_urls, copied_source_paths = _copy_reference_images(
            manifest.get("character_image_paths", {}),
            manifest.get("character_image_urls", {}),
            characters_dir,
            stem,
            "character",
            kind="character",
            url_lookup=reference_url_lookup,
        )
        manifest["character_image_paths"] = copied_paths
        manifest["character_image_urls"] = copied_urls
        manifest["character_source_image_paths"] = copied_source_paths
    manifest["character_refs"] = dict(manifest.get("character_image_paths", {}))
    if args.regenerate_scene_images:
        previous_scene_paths = dict(manifest.get("scene_image_paths", {})) if isinstance(manifest.get("scene_image_paths", {}), dict) else {}
        previous_scene_urls = dict(manifest.get("scene_image_urls", {})) if isinstance(manifest.get("scene_image_urls", {}), dict) else {}
        manifest["scene_image_paths"] = {}
        manifest["scene_refs"] = {}
        manifest["scene_image_urls"] = {}
        manifest["scene_source_image_paths"] = previous_scene_paths
        manifest["scene_source_image_urls"] = previous_scene_urls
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
            image_edit_api_url=args.image_edit_api_url,
            image_model=args.image_model,
            image_size=args.image_size,
            image_quality=args.image_quality,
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
        copied_paths, copied_urls, copied_source_paths = _copy_reference_images(
            manifest.get("scene_image_paths", {}),
            manifest.get("scene_image_urls", {}),
            scenes_dir,
            stem,
            "scene",
            kind="scene",
            url_lookup=reference_url_lookup,
        )
        manifest["scene_image_paths"] = copied_paths
        manifest["scene_image_urls"] = copied_urls
        manifest["scene_source_image_paths"] = copied_source_paths
        scene_image_records = []
    manifest["scene_refs"] = dict(manifest.get("scene_image_paths", {}))
    write_stage_checkpoint(
        output_dir,
        stem,
        "91_reference_assets_ready",
        {
            "character_refs": len(manifest.get("character_image_paths", {})),
            "scene_refs": len(manifest.get("scene_image_paths", {})),
            "character_images_regenerated": bool(args.generate_character_images),
            "scene_images_regenerated": bool(args.regenerate_scene_images),
        },
    )

    grounding_payload: dict | None = None
    if manifest.get("scene_image_paths") and args.vision_base_url and args.vision_model and (args.vision_api_key or os.environ.get("VISION_API_KEY")):
        grounding_llm = LLMClient(
            LLMClientConfig(
                base_url=args.vision_base_url,
                api_key=args.vision_api_key or os.environ.get("VISION_API_KEY") or "",
                model=args.vision_model,
                backend=args.vision_llm_provider,
                timeout=args.vision_timeout,
            )
        )
        bundle, grounding_payload = ground_overlays_from_scene_images_v2(bundle, manifest, grounding_llm)
        write_json(output_dir / f"{stem}_07_overlay_image_grounding_v2_payload.json", grounding_payload)
        write_stage_checkpoint(
            output_dir,
            stem,
            "92_overlay_grounding_ready",
            {
                "scene_grounded": len((grounding_payload or {}).get("scene_grounding", [])),
                "segment_grounded": len((grounding_payload or {}).get("segment_grounding", [])),
                "vision_model": args.vision_model,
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
    if character_image_records:
        write_json(output_dir / f"{stem}_character_image_tasks.json", character_image_records)
    _save_prompt_bundle(bundle, manifest, output_dir, stem)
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
            image_edit_api_url=DEFAULT_IMAGE_EDIT_API_URL,
            image_model=DEFAULT_IMAGE_MODEL,
            image_size=DEFAULT_IMAGE_SIZE,
            image_quality=DEFAULT_IMAGE_QUALITY,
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
            video_audio_reference_urls=_normalize_video_audio_references(args.video_audio_reference),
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
        "vision_model": args.vision_model or "",
        "overlay_grounding_payload": str(output_dir / f"{stem}_07_overlay_image_grounding_v2_payload.json") if grounding_payload else "",
    }
    write_json(output_dir / f"{stem}_rebuild_summary.json", summary)
    write_stage_checkpoint(output_dir, stem, "95_rebuild_complete", summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
