from __future__ import annotations

import os
from pathlib import Path

from .compat import build_character_image_prompt, clean_field_text, post_json_with_retries, save_generated_image, safe_filename


EMPTY_SCENE_PROMPT_PREFIX = (
    "无人物空场景参考图。只生成环境空间、建筑结构、家具道具、灯光和氛围，不生成任何人物。"
    "禁止出现人物、群演、站人、坐人、背影、人影、剪影、手、脚、脸、镜中人、窗外人影、门口人影。"
)
SERIES_LOOK_LOCK = (
    "同一部剧统一摄影体系与滤镜氛围：统一年代质感、统一颗粒与清晰度关系、统一对比结构、统一色温倾向、统一镜头语言。"
    "保持连续的剧集美术与摄影风格，不要每张场景图换一种滤镜或换一种时代质感。"
)


def build_empty_scene_image_prompt(scene: dict) -> str:
    base_prompt = clean_field_text(scene.get("image_prompt", "")) or clean_field_text(scene.get("description", ""))
    scene_name = clean_field_text(scene.get("name", ""))
    visual_logic = "；".join(clean_field_text(item) for item in (scene.get("visual_logic", []) or []) if clean_field_text(item))
    parts = [EMPTY_SCENE_PROMPT_PREFIX]
    if scene_name:
        parts.append(f"场景名：{scene_name}。")
    if base_prompt:
        parts.append(base_prompt + "。")
    if visual_logic:
        parts.append(f"空间与氛围统一依据：{visual_logic}。")
    parts.append(SERIES_LOOK_LOCK)
    parts.append("画面中只保留人物离场后的空间状态和生活痕迹，不保留任何活体人物。")
    return "".join(parts)


def generate_scene_images_v2(bundle: dict, manifest: dict, output_dir: Path, stem: str, settings) -> list[dict]:
    if not settings.generate_scene_images:
        return []
    scene_image_paths = manifest.setdefault("scene_image_paths", {})
    scene_image_urls = manifest.setdefault("scene_image_urls", {})
    scene_refs = manifest.setdefault("scene_refs", {})
    image_api_key = settings.image_api_key or os.environ.get("IMAGE_API_KEY") or ""
    headers = {"Authorization": f"Bearer {image_api_key}"} if image_api_key else {}
    outputs: list[dict] = []
    for scene in bundle.get("scenes", []):
        scene_name = clean_field_text(scene.get("name", ""))
        if not scene_name:
            continue
        existing_path = scene_image_paths.get(scene_name, "")
        prompt = build_empty_scene_image_prompt(scene)
        if not prompt:
            continue
        if existing_path and Path(existing_path).exists() and not settings.regenerate_scene_images:
            scene_refs.setdefault(scene_name, existing_path)
            outputs.append({"scene": scene_name, "prompt": prompt, "output_path": existing_path, "image_url": scene_image_urls.get(scene_name, ""), "reused": True})
            continue
        response = post_json_with_retries(
            url=settings.image_api_url,
            payload={"model": settings.image_model, "prompt": prompt, "size": settings.image_size, "n": 1},
            headers=headers,
            timeout=settings.image_timeout,
            retries=5,
            retry_delay_sec=12,
        )
        output_path = output_dir / f"{stem}_{safe_filename(scene_name)}_scene.png"
        image_url = save_generated_image(response, output_path, timeout=settings.image_timeout)
        scene_image_paths[scene_name] = str(output_path)
        if image_url:
            scene_image_urls[scene_name] = image_url
        scene_refs.setdefault(scene_name, str(output_path))
        outputs.append({"scene": scene_name, "prompt": prompt, "output_path": str(output_path), "image_url": image_url, "reused": False, "response": response})
    return outputs


def generate_character_images_v2(bundle: dict, manifest: dict, output_dir: Path, stem: str, settings) -> list[dict]:
    if not settings.generate_character_images:
        return []
    character_image_paths = manifest.setdefault("character_image_paths", {})
    character_image_urls = manifest.setdefault("character_image_urls", {})
    character_refs = manifest.setdefault("character_refs", {})
    image_api_key = settings.image_api_key or os.environ.get("IMAGE_API_KEY") or ""
    headers = {"Authorization": f"Bearer {image_api_key}"} if image_api_key else {}
    outputs: list[dict] = []
    for character in bundle.get("characters", []):
        name = clean_field_text(character.get("name", ""))
        if not name:
            continue
        existing_path = character_image_paths.get(name, "")
        prompt = clean_field_text(character.get("image_prompt", "")) or build_character_image_prompt(character)
        if existing_path and Path(existing_path).exists() and not settings.regenerate_character_images:
            character_refs.setdefault(name, existing_path)
            outputs.append({"character": name, "prompt": prompt, "output_path": existing_path, "image_url": character_image_urls.get(name, ""), "reused": True})
            continue
        response = post_json_with_retries(
            url=settings.image_api_url,
            payload={"model": settings.image_model, "prompt": prompt, "size": settings.image_size, "n": 1},
            headers=headers,
            timeout=settings.image_timeout,
            retries=5,
            retry_delay_sec=12,
        )
        output_path = output_dir / f"{stem}_{safe_filename(name)}_character.png"
        image_url = save_generated_image(response, output_path, timeout=settings.image_timeout)
        character_image_paths[name] = str(output_path)
        if image_url:
            character_image_urls[name] = image_url
        character_refs.setdefault(name, str(output_path))
        outputs.append({"character": name, "prompt": prompt, "output_path": str(output_path), "image_url": image_url, "reused": False, "response": response})
    return outputs
