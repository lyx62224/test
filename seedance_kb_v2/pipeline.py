from __future__ import annotations

import argparse
from pathlib import Path

from .compat import (
    DEFAULT_IMAGE_API_URL,
    DEFAULT_IMAGE_EDIT_API_URL,
    DEFAULT_IMAGE_MODEL,
    DEFAULT_IMAGE_QUALITY,
    DEFAULT_IMAGE_SIZE,
    DEFAULT_KB_DIR,
    build_seedance_markdown_from_compiled,
    ensure_dir,
    filter_segments,
    load_manifest,
    normalize_llm_segments,
    parse_seed_sections,
    parse_segment_selector,
    read_style_reference,
    read_text,
    render_overlays,
    resolve_llm_config,
    resolve_vision_llm_config,
    write_json,
    write_markdown_outputs,
    write_stage_checkpoint,
)

from .bundle import build_bundle_v2, compile_seedance_storyboard_v2
from .image_generation import generate_character_images_v2, generate_scene_images_v2
from .llm_client import LLMClient
from .models import LLMClientConfig, PipelineV2Settings
from .overlay_grounding import ground_overlays_from_scene_images_v2
from .prompts import build_segment_script_prompts
from .video_generation import DEFAULT_VIDEO_API_BASE_URL, DEFAULT_VIDEO_MODEL, generate_seedance_videos_v2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="LLM-first v2 pipeline for script -> KB-enhanced structure -> scene/blocking/storyboard")
    parser.add_argument("--input", help="输入剧本文件，支持 .docx .md .txt")
    parser.add_argument("--output-dir", help="输出目录")
    parser.add_argument("--segments", help="可选片段筛选，例如 10-12 或 1,2,3")
    parser.add_argument("--seed-descriptions", help="可选的角色/场景种子描述 markdown")
    parser.add_argument("--manifest", help="可选的参考图与场景图映射 JSON")
    parser.add_argument("--llm-provider", choices=["openai_compatible", "gemini_openai_compatible"], help="LLM provider，默认自动判断")
    parser.add_argument("--api-key", help="LLM API Key")
    parser.add_argument("--base-url", help="LLM Base URL，例如 https://api.openai.com/v1")
    parser.add_argument("--model", help="LLM 模型名")
    parser.add_argument("--seedance-style-reference", help="Seedance 风格参考 markdown")
    parser.add_argument("--kb-dir", help="知识库目录，默认使用 knowledge_base/20_domain_models")
    parser.add_argument("--kb-top-k", type=int, default=24, help="知识库召回上限")
    parser.add_argument("--generate-character-images", action="store_true", help="调用生图 API 生成角色参考图")
    parser.add_argument("--regenerate-character-images", action="store_true", help="即使已有角色图路径，也强制重新生成")
    parser.add_argument("--generate-scene-images", action="store_true", help="调用生图 API 生成场景图")
    parser.add_argument("--regenerate-scene-images", action="store_true", help="即使已有场景图路径，也强制重新生成")
    parser.add_argument("--image-api-url", default=DEFAULT_IMAGE_API_URL, help="生图 API URL")
    parser.add_argument("--image-edit-api-url", default=DEFAULT_IMAGE_EDIT_API_URL, help="图生图 API URL")
    parser.add_argument("--image-model", default=DEFAULT_IMAGE_MODEL, help="生图模型名")
    parser.add_argument("--image-size", default=DEFAULT_IMAGE_SIZE, help="生图尺寸，例如 1536x1024")
    parser.add_argument("--image-quality", default=DEFAULT_IMAGE_QUALITY, help="生图质量参数，例如 high / auto")
    parser.add_argument("--image-api-key", help="可选的生图 API Key")
    parser.add_argument("--image-timeout", type=int, default=300, help="生图与下载超时时间（秒）")
    parser.add_argument("--vision-llm-provider", choices=["openai_compatible", "gemini_openai_compatible"], help="仅用于 overlay grounding 的 vision provider")
    parser.add_argument("--vision-api-key", help="仅用于 overlay grounding 的 vision API Key")
    parser.add_argument("--vision-base-url", help="仅用于 overlay grounding 的 vision Base URL")
    parser.add_argument("--vision-model", help="仅用于 overlay grounding 的 vision 模型名")
    parser.add_argument("--vision-timeout", type=int, default=180, help="仅用于 overlay grounding 的 vision 超时时间（秒）")
    parser.add_argument("--generate-videos", action="store_true", help="调用 Seedance2.0 API 生成最终视频")
    parser.add_argument("--video-api-base-url", default=DEFAULT_VIDEO_API_BASE_URL, help="Seedance2.0 API 基础地址，例如 https://vb.movieflow.ai/seedance2")
    parser.add_argument("--video-api-key", help="可选的 Seedance2.0 API Key；若接口无需鉴权可留空")
    parser.add_argument("--video-model", default=DEFAULT_VIDEO_MODEL, help="Seedance2.0 模型名，默认 sd2.0-fast")
    parser.add_argument("--video-ratio", default="16:9", help="视频宽高比，例如 16:9 / 9:16 / adaptive")
    parser.add_argument("--video-resolution", help="可选视频分辨率，例如 720p")
    parser.add_argument("--video-without-audio", action="store_true", help="生成视频时关闭音频")
    parser.add_argument("--video-audio-reference", action="append", default=[], help="可选参考背景音 URL，可重复传入，支持逗号分隔多个 URL")
    parser.add_argument("--video-poll-interval", type=int, default=15, help="视频任务轮询间隔（秒）")
    parser.add_argument("--video-poll-timeout", type=int, default=1800, help="单段视频任务轮询超时（秒）")
    return parser


def _normalize_video_audio_references(values: list[str] | tuple[str, ...] | None) -> tuple[str, ...]:
    refs: list[str] = []
    for value in values or []:
        for item in str(value or "").replace("\n", ",").split(","):
            text = item.strip()
            if text and text not in refs:
                refs.append(text)
    return tuple(refs)


def settings_from_args(args: argparse.Namespace) -> PipelineV2Settings:
    return PipelineV2Settings(
        input_path=Path(args.input),
        output_dir=Path(args.output_dir),
        selected_segments=parse_segment_selector(args.segments),
        seed_descriptions=Path(args.seed_descriptions) if args.seed_descriptions else None,
        manifest_path=Path(args.manifest) if args.manifest else None,
        style_reference_path=Path(args.seedance_style_reference) if args.seedance_style_reference else None,
        kb_dir=Path(args.kb_dir) if args.kb_dir else DEFAULT_KB_DIR,
        kb_top_k=args.kb_top_k,
        generate_character_images=args.generate_character_images,
        regenerate_character_images=args.regenerate_character_images,
        generate_scene_images=args.generate_scene_images,
        regenerate_scene_images=args.regenerate_scene_images,
        image_api_url=args.image_api_url,
        image_edit_api_url=args.image_edit_api_url,
        image_model=args.image_model,
        image_size=args.image_size,
        image_quality=args.image_quality,
        image_api_key=args.image_api_key,
        image_timeout=args.image_timeout,
        generate_videos=args.generate_videos,
        video_api_base_url=args.video_api_base_url,
        video_api_key=args.video_api_key,
        video_model=args.video_model,
        video_ratio=args.video_ratio,
        video_resolution=args.video_resolution,
        video_generate_audio=not args.video_without_audio,
        video_poll_interval=args.video_poll_interval,
        video_poll_timeout=args.video_poll_timeout,
        video_audio_reference_urls=_normalize_video_audio_references(args.video_audio_reference),
    )


def segment_script_v2(raw_text: str, seed_sections: dict[str, dict[str, str]], llm: LLMClient) -> list[dict]:
    system_prompt, user_prompt = build_segment_script_prompts(raw_text, seed_sections)
    last_payload: dict | None = None
    for _ in range(3):
        payload = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.15)
        last_payload = payload if isinstance(payload, dict) else None
        segments = normalize_llm_segments(payload if isinstance(payload, dict) else {})
        if segments:
            return segments
    raise ValueError(f"LLM 分段连续返回空结果：{str(last_payload)[:1000] if last_payload else '无有效 JSON'}")


def run_pipeline_v2(settings: PipelineV2Settings, args: argparse.Namespace) -> None:
    ensure_dir(settings.output_dir)
    stem = settings.input_path.stem
    write_stage_checkpoint(settings.output_dir, stem, "00_started_v2", {"input": str(settings.input_path), "output_dir": str(settings.output_dir)})

    full_raw_text = read_text(settings.input_path)
    provider, api_key, base_url, model = resolve_llm_config(args)
    if all([api_key, base_url, model]):
        llm = LLMClient(LLMClientConfig(base_url=base_url, api_key=api_key, model=model, backend="openai_compatible"))
    else:
        provider = "codex_cli"
        model = args.model or "gpt-5.4"
        base_url = "codex://local"
        api_key = "codex"
        llm = LLMClient(LLMClientConfig(base_url=base_url, api_key=api_key, model=model, backend="codex_cli", timeout=600))

    vision_provider, vision_api_key, vision_base_url, vision_model = resolve_vision_llm_config(args)
    grounding_llm: LLMClient | None = None
    if all([vision_api_key, vision_base_url, vision_model]):
        grounding_llm = LLMClient(
            LLMClientConfig(
                base_url=vision_base_url,
                api_key=vision_api_key,
                model=vision_model,
                backend=vision_provider,
                timeout=args.vision_timeout,
            )
        )
    elif llm.supports_vision:
        grounding_llm = llm

    seed_sections = parse_seed_sections(settings.seed_descriptions)
    segments = segment_script_v2(full_raw_text, seed_sections, llm)
    segments = filter_segments(segments, settings.selected_segments)
    if not segments:
        raise ValueError("筛选后的 segment 为空，请检查 --segments 参数")
    raw_text = full_raw_text if not settings.selected_segments else "\n\n".join([segment["header"] + "\n" + segment["raw_text"] for segment in segments]).strip()
    manifest = load_manifest(settings.manifest_path)
    style_reference_text = read_style_reference(settings.style_reference_path)
    if settings.selected_segments:
        stem = f"{stem}_segments_{'_'.join(str(index) for index in sorted(settings.selected_segments))}"

    write_json(settings.output_dir / f"{stem}_segments.json", segments)
    write_stage_checkpoint(settings.output_dir, stem, "01_segmented_v2", {"segments": len(segments)})

    def on_bundle_progress(step: str, payload: dict) -> None:
        step_map = {
            "structure_kb": "02_structure_kb_v2",
            "character_prompts": "03_character_prompts_v2",
            "scene_visuals": "04_scene_visuals_v2",
            "segment_blocking": "05_segment_blocking_v2",
            "storyboard_compiled": "06_storyboard_compiled_v2",
        }
        stage = step_map.get(step, step)
        write_json(settings.output_dir / f"{stem}_{stage}_payload.json", payload)
        write_stage_checkpoint(settings.output_dir, stem, stage, {"step": step})

    bundle = build_bundle_v2(
        raw_text=raw_text,
        segments=segments,
        seed_sections=seed_sections,
        manifest=manifest,
        llm=llm,
        style_reference_text=style_reference_text,
        kb_top_k=settings.kb_top_k,
        kb_dir=settings.kb_dir,
        progress_callback=on_bundle_progress,
    )
    write_stage_checkpoint(
        settings.output_dir,
        stem,
        "02_bundle_built_v2",
        {
            "segments": len(bundle.get("segments", [])),
            "characters": [character.get("name", "") for character in bundle.get("characters", [])],
            "scenes": [scene.get("name", "") for scene in bundle.get("scenes", [])],
        },
    )
    write_json(settings.output_dir / f"{stem}_structured.json", bundle)
    if bundle.get("kb_scene_retrieval"):
        write_json(settings.output_dir / f"{stem}_kb_scene_retrieval.json", bundle["kb_scene_retrieval"])
    if bundle.get("kb_segment_retrieval"):
        write_json(settings.output_dir / f"{stem}_kb_segment_retrieval.json", bundle["kb_segment_retrieval"])
    if bundle.get("kb_character_retrieval"):
        write_json(settings.output_dir / f"{stem}_kb_character_retrieval.json", bundle["kb_character_retrieval"])

    character_image_records = generate_character_images_v2(bundle, manifest, settings.output_dir, stem, settings)
    scene_image_records = generate_scene_images_v2(bundle, manifest, settings.output_dir, stem, settings)
    overlay_grounding_payload: dict | None = None
    if (manifest.get("scene_image_paths") or scene_image_records) and grounding_llm and grounding_llm.supports_vision:
        bundle, overlay_grounding_payload = ground_overlays_from_scene_images_v2(bundle, manifest, grounding_llm)
        write_json(settings.output_dir / f"{stem}_07_overlay_image_grounding_v2_payload.json", overlay_grounding_payload)
        write_stage_checkpoint(
            settings.output_dir,
            stem,
            "07_overlay_image_grounding_v2",
            {
                "scene_grounded": len((overlay_grounding_payload or {}).get("scene_grounding", [])),
                "segment_grounded": len((overlay_grounding_payload or {}).get("segment_grounding", [])),
            },
        )
    elif manifest.get("scene_image_paths") or scene_image_records:
        overlay_grounding_payload = {"skipped": True, "reason": "no_vision_grounding_llm_configured"}
        write_json(settings.output_dir / f"{stem}_07_overlay_image_grounding_v2_payload.json", overlay_grounding_payload)
        write_stage_checkpoint(settings.output_dir, stem, "07_overlay_image_grounding_v2", overlay_grounding_payload)
    overlay_paths = render_overlays(bundle, manifest, settings.output_dir, stem, None)
    bundle = compile_seedance_storyboard_v2(bundle, manifest, llm, style_reference_text)
    write_json(settings.output_dir / f"{stem}_08_storyboard_with_refs_v2_payload.json", bundle.get("seedance_compiled", {}))
    write_stage_checkpoint(
        settings.output_dir,
        stem,
        "08_storyboard_with_refs_v2",
        {
            "segments": len(bundle.get("seedance_compiled", {}).get("segments", [])),
            "has_character_refs": bool(manifest.get("character_refs") or manifest.get("character_image_paths")),
            "has_scene_refs": bool(manifest.get("scene_refs") or manifest.get("scene_image_paths")),
            "has_blocking_refs": bool(manifest.get("segment_blocking_refs") or manifest.get("blocking_refs")),
        },
    )
    if bundle.get("seedance_compiled"):
        bundle["seedance_markdown"] = build_seedance_markdown_from_compiled(bundle["seedance_compiled"], bundle, manifest)
    write_markdown_outputs(bundle, manifest, settings.output_dir, stem)
    write_json(settings.output_dir / f"{stem}_resolved_manifest.json", manifest)
    write_json(settings.output_dir / f"{stem}_structured.json", bundle)
    if scene_image_records:
        write_json(settings.output_dir / f"{stem}_scene_image_tasks.json", scene_image_records)
    if character_image_records:
        write_json(settings.output_dir / f"{stem}_character_image_tasks.json", character_image_records)
    video_generation_records = generate_seedance_videos_v2(bundle, manifest, settings.output_dir, stem, settings)
    if video_generation_records:
        write_json(settings.output_dir / f"{stem}_video_generation_tasks.json", video_generation_records)
        write_stage_checkpoint(
            settings.output_dir,
            stem,
            "09_video_generation_v2",
            {
                "segments": len(video_generation_records),
                "success_segments": len([item for item in video_generation_records if item.get("oss_url") or item.get("video_url")]),
            },
        )

    summary = {
        "input": str(settings.input_path),
        "selected_segments": sorted(settings.selected_segments),
        "segments": len(bundle.get("segments", [])),
        "characters": [character.get("name", "") for character in bundle.get("characters", [])],
        "scenes": [scene.get("name", "") for scene in bundle.get("scenes", [])],
        "llm_mode": "v2_llm_first_modular",
        "llm_provider": provider,
        "kb_dir": str(settings.kb_dir),
        "kb_top_k": settings.kb_top_k,
        "character_image_outputs": [item["output_path"] for item in character_image_records],
        "scene_image_outputs": [item["output_path"] for item in scene_image_records],
        "overlay_outputs": overlay_paths,
        "video_outputs": [item.get("oss_url") or item.get("video_url") for item in video_generation_records if item.get("oss_url") or item.get("video_url")],
        "overlay_image_grounding": {
            "enabled": bool((manifest.get("scene_image_paths") or scene_image_records) and grounding_llm and grounding_llm.supports_vision),
            "scene_grounded": len((overlay_grounding_payload or {}).get("scene_grounding", [])) if overlay_grounding_payload else 0,
            "segment_grounded": len((overlay_grounding_payload or {}).get("segment_grounding", [])) if overlay_grounding_payload else 0,
            "skipped_reason": (overlay_grounding_payload or {}).get("reason", "") if overlay_grounding_payload else "",
        },
        "seedance_storyboard": str(settings.output_dir / f"{stem}_seedance2_storyboard.md"),
    }
    write_json(settings.output_dir / f"{stem}_run_summary.json", summary)
    write_stage_checkpoint(settings.output_dir, stem, "14_complete_v2", summary)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if not args.input or not args.output_dir:
        parser.error("v2 pipeline 模式必须提供 --input 和 --output-dir")
    settings = settings_from_args(args)
    run_pipeline_v2(settings, args)
    return 0
