from __future__ import annotations

import base64
import json
import mimetypes
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

import requests

from .compat import clean_field_text, dialogue_timing_slot_index, merge_dialogue_into_timeline, post_json_with_retries
from .llm_client import LLMClient
from .models import LLMClientConfig


DEFAULT_VIDEO_API_BASE_URL = "https://vb.movieflow.ai/seedance2"
DEFAULT_VIDEO_MODEL = "sd2.0-fast"
COPYRIGHT_TITLE_PATTERN = re.compile(r"《[^》]{1,40}》")
COPYRIGHT_QUOTE_PATTERN = re.compile(r"[“\"]([^”\"]{2,60})[”\"]")
STAGE_PERFORMER_ROLE_MARKERS = ("虞姬", "花旦", "青衣", "老生", "武生", "戏曲", "京剧", "戏台", "水袖", "戏服")
ATTENDANT_ROLE_MARKERS = ("陪侍", "陪酒", "青楼女子", "侍女", "舞女", "女招待", "陪客")
VIDEO_TIMELINE_SLOT_LABELS = ("0-5秒", "5-10秒", "10-15秒")
INLINE_SPEAKER_QUOTE_PATTERN = re.compile(r"[^\s，。；：:]{1,12}\s*[：:]\s*[\"“][^\"”]{1,120}[\"”]")
INLINE_QUOTE_PATTERN = re.compile(r"[\"“][^\"”]{1,120}[\"”]")


def _build_video_vision_llm() -> LLMClient | None:
    provider = (
        os.environ.get("VISION_LLM_PROVIDER")
        or os.environ.get("VISION_PROVIDER")
        or os.environ.get("LLM_PROVIDER")
        or ("gemini_openai_compatible" if (os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_MODEL")) else "openai_compatible")
    )
    api_key = (
        os.environ.get("VISION_API_KEY")
        or os.environ.get("VISION_LLM_API_KEY")
        or os.environ.get("OPENAI_API_KEY")
        or os.environ.get("LLM_API_KEY")
        or os.environ.get("GEMINI_API_KEY")
        or ""
    )
    base_url = (
        os.environ.get("VISION_BASE_URL")
        or os.environ.get("VISION_LLM_BASE_URL")
        or os.environ.get("OPENAI_BASE_URL")
        or os.environ.get("LLM_BASE_URL")
        or os.environ.get("GEMINI_BASE_URL")
        or ""
    )
    model = (
        os.environ.get("VISION_MODEL")
        or os.environ.get("VISION_LLM_MODEL")
        or os.environ.get("OPENAI_MODEL")
        or os.environ.get("LLM_MODEL")
        or os.environ.get("GEMINI_MODEL")
        or ""
    )
    if not all([api_key, base_url, model]):
        return None
    return LLMClient(
        LLMClientConfig(
            base_url=base_url,
            api_key=api_key,
            model=model,
            backend=provider,
            timeout=240,
        )
    )


def _is_http_url(value: Any) -> bool:
    text = str(value or "").strip()
    return text.startswith(("http://", "https://", "asset://"))


def _seedance_base_url(settings) -> str:
    base_url = settings.video_api_base_url.rstrip("/")
    if base_url.endswith("/seedance2"):
        return base_url
    if base_url.endswith("/phanrouter"):
        return f"{base_url}/seedance2"
    return base_url


def _aspect_ratio_bucket(ratio: str) -> str:
    normalized = clean_field_text(ratio).lower()
    if normalized in {"9:16", "3:4"}:
        return "VIDEO_ASPECT_RATIO_PORTRAIT"
    if normalized == "1:1":
        return "VIDEO_ASPECT_RATIO_SQUARE"
    return "VIDEO_ASPECT_RATIO_LANDSCAPE"


def _segment_duration_for_video(segment: dict[str, Any]) -> int:
    del segment
    return 15


def _dedupe_assets(items: list[dict[str, str]], limit: int | None = 5) -> list[dict[str, str]]:
    seen: set[tuple[str, str]] = set()
    result: list[dict[str, str]] = []
    for item in items:
        key = (item.get("url", ""), item.get("role", ""))
        if not key[0] or key in seen:
            continue
        seen.add(key)
        result.append(item)
        if limit is not None and len(result) >= limit:
            break
    return result


def _character_reference_assets(segment: dict[str, Any], manifest: dict[str, Any]) -> list[dict[str, str]]:
    public_urls = manifest.get("character_image_urls", {}) if isinstance(manifest.get("character_image_urls", {}), dict) else {}
    refs = manifest.get("character_refs", {}) if isinstance(manifest.get("character_refs", {}), dict) else {}
    assets: list[dict[str, str]] = []
    for name in segment.get("present_characters", []) or []:
        label = clean_field_text(name)
        if not label:
            continue
        candidate = str(public_urls.get(label, "")).strip()
        if not _is_http_url(candidate):
            fallback = str(refs.get(label, "")).strip()
            if _is_http_url(fallback) or Path(fallback).exists():
                candidate = fallback
        if _is_http_url(candidate) or Path(candidate).exists():
            assets.append({"url": candidate, "role": "reference_image", "name": label, "kind": "character"})
    return assets


def _scene_reference_asset(segment: dict[str, Any], manifest: dict[str, Any]) -> dict[str, str] | None:
    scene_name = clean_field_text(segment.get("scene_name", ""))
    if not scene_name:
        return None
    scene_image_urls = manifest.get("scene_image_urls", {}) if isinstance(manifest.get("scene_image_urls", {}), dict) else {}
    scene_refs = manifest.get("scene_refs", {}) if isinstance(manifest.get("scene_refs", {}), dict) else {}
    candidate = str(scene_image_urls.get(scene_name, "")).strip()
    if not _is_http_url(candidate):
        fallback = str(scene_refs.get(scene_name, "")).strip()
        if _is_http_url(fallback) or Path(fallback).exists():
            candidate = fallback
    if not (_is_http_url(candidate) or Path(candidate).exists()):
        return None
    return {"url": candidate, "role": "reference_image", "name": scene_name, "kind": "scene"}


def _blocking_reference_asset(segment: dict[str, Any], manifest: dict[str, Any]) -> dict[str, str] | None:
    mapping = manifest.get("segment_blocking_refs", {}) if isinstance(manifest.get("segment_blocking_refs", {}), dict) else {}
    candidate = str(mapping.get(str(int(segment.get("index", 0) or 0)), "")).strip()
    if _is_http_url(candidate) or Path(candidate).exists():
        return {"url": candidate, "role": "reference_image", "name": f"第{int(segment.get('index', 0) or 0)}段站位图", "kind": "blocking"}
    return None


def _storyboard_reference_asset(segment: dict[str, Any], manifest: dict[str, Any]) -> dict[str, str] | None:
    index = str(int(segment.get("index", 0) or 0))
    image_urls = manifest.get("segment_storyboard_image_urls", {}) if isinstance(manifest.get("segment_storyboard_image_urls", {}), dict) else {}
    refs = manifest.get("segment_storyboard_refs", {}) if isinstance(manifest.get("segment_storyboard_refs", {}), dict) else {}
    candidate = str(image_urls.get(index, "")).strip()
    if not _is_http_url(candidate):
        fallback = str(refs.get(index, "")).strip()
        if _is_http_url(fallback) or Path(fallback).exists():
            candidate = fallback
    if _is_http_url(candidate) or Path(candidate).exists():
        return {"url": candidate, "role": "reference_image", "name": f"第{int(segment.get('index', 0) or 0)}段分镜图", "kind": "storyboard"}
    return None


def _sanitize_asset_name(value: str) -> str:
    text = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", clean_field_text(value))
    return text.strip("-") or "asset"


def _encode_file_as_data_url(path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(path.name)
    resolved_mime = mime_type or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{resolved_mime};base64,{encoded}"


def _compress_image_for_upload(path: Path, max_width: int = 640) -> Path:
    temp_dir = Path(tempfile.mkdtemp(prefix="seedance_ref_"))
    output_path = temp_dir / f"{path.stem}_ref.jpg"
    command = [
        "sips",
        "-s",
        "format",
        "jpeg",
        "--resampleWidth",
        str(max_width),
        str(path),
        "--out",
        str(output_path),
    ]
    result = subprocess.run(command, capture_output=True, text=True)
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


def _resolve_http_reference_upload_url(url: str) -> str:
    candidate = str(url or "").strip()
    if not candidate.startswith(("http://", "https://")):
        return candidate
    if "filebin.net/" not in candidate:
        return candidate
    try:
        response = requests.get(
            candidate,
            headers={"User-Agent": "curl/8.7.1"},
            allow_redirects=False,
            timeout=20,
        )
    except Exception:
        return candidate
    redirect = str(response.headers.get("Location", "")).strip()
    if response.status_code in {301, 302, 303, 307, 308} and redirect.startswith(("http://", "https://")):
        return redirect
    return candidate


def _asset_prompt_label(asset: dict[str, Any] | None) -> str:
    if not isinstance(asset, dict):
        return ""
    return clean_field_text(asset.get("ref_label", "")) or clean_field_text(asset.get("asset_path", "")) or clean_field_text(asset.get("url", ""))


def _classify_video_role(name: str, timeline: str) -> str:
    text = " ".join(filter(None, [clean_field_text(name), clean_field_text(timeline)]))
    if any(marker in text for marker in STAGE_PERFORMER_ROLE_MARKERS):
        return "stage_performer"
    if any(marker in text for marker in ATTENDANT_ROLE_MARKERS):
        return "attendant"
    return ""


def _role_distinction_prompt_lines(segment: dict[str, Any]) -> list[str]:
    timeline_lines = merge_dialogue_into_timeline(
        list(segment.get("timeline", []) or []),
        segment.get("dialogue_turns", []) if isinstance(segment.get("dialogue_turns", []), list) else [],
    )
    timeline = "；".join(clean_field_text(item) for item in timeline_lines if clean_field_text(item))
    lines: list[str] = []
    for raw_name in segment.get("present_characters", []) or []:
        name = clean_field_text(raw_name)
        if not name:
            continue
        role = _classify_video_role(name, timeline)
        if role == "stage_performer":
            lines.append(f"角色区分：{name}属于舞台表演人物，只能使用戏曲头面、戏妆和戏服系统，不得误当成桌边陪侍或日常女性。")
        elif role == "attendant":
            lines.append(f"角色区分：{name}属于陪侍/桌边关系人物，只能使用日常服务型民国女性造型，不得混入戏曲头面、水袖、厚戏妆或舞台定势。")
    deduped: list[str] = []
    for line in lines:
        if line not in deduped:
            deduped.append(line)
    return deduped


def _reference_binding_prompt_lines(segment: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    bindings = segment.get("reference_bindings", {}) if isinstance(segment.get("reference_bindings", {}), dict) else {}
    lines: list[str] = []
    character_details: dict[str, str] = {}
    character_refs = bindings.get("character_refs", []) if isinstance(bindings.get("character_refs", []), list) else []
    for item in character_refs:
        if not isinstance(item, dict):
            continue
        name = clean_field_text(item.get("name", ""))
        ref = _asset_prompt_label(item)
        if name and ref:
            character_details[name] = ref
    for item in _character_reference_assets(segment, manifest):
        name = clean_field_text(item.get("name", ""))
        ref = _asset_prompt_label(item)
        if name and ref and name not in character_details:
            character_details[name] = ref
    if character_details:
        details = [f"{name}={ref}" for name, ref in character_details.items()]
        lines.append(f"人物参考图绑定：{'；'.join(details)}")
    prop_refs = bindings.get("prop_refs", []) if isinstance(bindings.get("prop_refs", []), list) else []
    if prop_refs:
        details = []
        for item in prop_refs:
            if not isinstance(item, dict):
                continue
            name = clean_field_text(item.get("name", ""))
            ref = _asset_prompt_label(item)
            if name and ref:
                details.append(f"{name}={ref}")
        if details:
            lines.append(f"素材参考图绑定：{'；'.join(details)}")
    scene_ref = bindings.get("scene_ref", {}) if isinstance(bindings.get("scene_ref", {}), dict) else {}
    scene_name = clean_field_text(scene_ref.get("name", ""))
    scene_label = _asset_prompt_label(scene_ref)
    if not (scene_name and scene_label):
        fallback_scene = _scene_reference_asset(segment, manifest)
        scene_name = scene_name or clean_field_text((fallback_scene or {}).get("name", ""))
        scene_label = scene_label or _asset_prompt_label(fallback_scene)
    if scene_name and scene_label:
        lines.append(f"场景参考图绑定：{scene_name}={scene_label}")
    blocking_ref = bindings.get("blocking_ref", {}) if isinstance(bindings.get("blocking_ref", {}), dict) else {}
    blocking_name = clean_field_text(blocking_ref.get("name", ""))
    blocking_label = _asset_prompt_label(blocking_ref)
    if blocking_name and blocking_label:
        lines.append(f"站位图绑定：{blocking_name}={blocking_label}")
    storyboard_ref = bindings.get("storyboard_ref", {}) if isinstance(bindings.get("storyboard_ref", {}), dict) else {}
    storyboard_name = clean_field_text(storyboard_ref.get("name", ""))
    storyboard_label = _asset_prompt_label(storyboard_ref)
    if not (storyboard_name and storyboard_label):
        fallback_storyboard = _storyboard_reference_asset(segment, manifest)
        storyboard_name = storyboard_name or clean_field_text((fallback_storyboard or {}).get("name", ""))
        storyboard_label = storyboard_label or _asset_prompt_label(fallback_storyboard)
    if storyboard_name and storyboard_label:
        lines.append(f"分镜图绑定：{storyboard_name}={storyboard_label}")
    return lines


def _video_reference_local_images(segment: dict[str, Any], manifest: dict[str, Any]) -> list[dict[str, str]]:
    images: list[dict[str, str]] = []
    index = str(int(segment.get("index", 0) or 0))
    storyboard_refs = manifest.get("segment_storyboard_refs", {}) if isinstance(manifest.get("segment_storyboard_refs", {}), dict) else {}
    storyboard_path = clean_field_text(storyboard_refs.get(index, ""))
    if storyboard_path and Path(storyboard_path).exists():
        images.append({"kind": "storyboard", "name": f"第{index}段分镜图", "path": storyboard_path})
    scene_name = clean_field_text(segment.get("scene_name", ""))
    scene_refs = manifest.get("scene_refs", {}) if isinstance(manifest.get("scene_refs", {}), dict) else {}
    scene_path = clean_field_text(scene_refs.get(scene_name, ""))
    if scene_path and Path(scene_path).exists():
        images.append({"kind": "scene", "name": scene_name or "场景底图", "path": scene_path})
    char_refs = manifest.get("character_refs", {}) if isinstance(manifest.get("character_refs", {}), dict) else {}
    for raw_name in segment.get("present_characters", []) or []:
        name = clean_field_text(raw_name)
        if not name:
            continue
        char_path = clean_field_text(char_refs.get(name, ""))
        if char_path and Path(char_path).exists():
            images.append({"kind": "character", "name": name, "path": char_path})
        if len(images) >= 6:
            break
    return images


def _video_reference_conflict_preflight(segment: dict[str, Any], manifest: dict[str, Any], prompt: str) -> dict[str, Any]:
    vision_llm = _build_video_vision_llm()
    local_images = _video_reference_local_images(segment, manifest)
    if vision_llm is None or not local_images:
        return {
            "status": "skipped",
            "findings": [],
            "problematic_reference_kinds": [],
            "deprioritize_reference_kinds": [],
            "prompt_appendix": "",
        }
    labels: list[str] = []
    image_paths: list[Path] = []
    for index, item in enumerate(local_images, start=1):
        labels.append(f"图{index}={clean_field_text(item.get('name', ''))}({clean_field_text(item.get('kind', ''))})")
        image_paths.append(Path(item["path"]))
    system_prompt = (
        "你是视频参考图冲突仲裁器。"
        "你的任务是判断视频提示词与参考图之间是否存在真实冲突。"
        "重点检查：人物身份/服装是否冲突，人物朝向和门向是否与动作文字冲突，分镜图是否把进门画成出门、把离场画成回头、"
        "场景底图是否与参考图中的空间结构矛盾。"
        "如果有冲突，不要要求严格服从错误参考图，而要指出哪类参考图有问题，并生成一段可拼接进视频 prompt 的参考图使用规则。"
        "输出必须是纯 JSON。"
    )
    user_prompt = (
        "请仲裁这些视频参考图。\n\n"
        f"图片编号：{'；'.join(labels)}\n"
        f"scene_name：{clean_field_text(segment.get('scene_name', ''))}\n"
        f"present_characters：{'、'.join(clean_field_text(item) for item in (segment.get('present_characters', []) or []) if clean_field_text(item))}\n"
        f"video_prompt：{clean_field_text(prompt)[:5200]}\n\n"
        "规则：\n"
        "1. 如果分镜图与动作文字或场景底图冲突，应优先判定分镜图有问题，而不是强迫视频照错图生成。\n"
        "2. 如果人物参考图与文字冲突，要指出是哪个人物参考图有问题；但若只是动作不同，不算人物参考图冲突。\n"
        "3. 场景底图主要锁空间骨架；人物参考图主要锁人物身份外观；分镜图只在不冲突时锁构图与动作关系。\n"
        "4. 输出 JSON：status=clear|conflict|skipped，findings 为具体问题，problematic_reference_kinds 为 kind 列表，deprioritize_reference_kinds 为需要降级服从的 kind 列表，prompt_appendix 为可直接追加到视频 prompt 的规则段落。"
    )
    result = vision_llm.request(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        response_json=True,
        temperature=0.1,
        image_paths=image_paths,
    )
    findings = result.get("findings", []) if isinstance(result, dict) else []
    problematic = result.get("problematic_reference_kinds", []) if isinstance(result, dict) else []
    deprioritize = result.get("deprioritize_reference_kinds", []) if isinstance(result, dict) else []
    status = clean_field_text((result or {}).get("status", "")) if isinstance(result, dict) else ""
    cleaned_findings = [clean_field_text(item) for item in findings if clean_field_text(item)] if isinstance(findings, list) else []
    if status not in {"clear", "conflict", "skipped"}:
        status = "conflict" if cleaned_findings else "clear"
    return {
        "status": status,
        "findings": cleaned_findings,
        "problematic_reference_kinds": [clean_field_text(item) for item in problematic if clean_field_text(item)] if isinstance(problematic, list) else [],
        "deprioritize_reference_kinds": [clean_field_text(item) for item in deprioritize if clean_field_text(item)] if isinstance(deprioritize, list) else [],
        "prompt_appendix": clean_field_text((result or {}).get("prompt_appendix", "")) if isinstance(result, dict) else "",
    }


def _sanitize_copyright_sensitive_prompt(prompt: str) -> str:
    text = str(prompt or "")
    if not any(marker in text for marker in STAGE_PERFORMER_ROLE_MARKERS):
        return text
    text = COPYRIGHT_TITLE_PATTERN.sub("短剧片段", text)
    text = COPYRIGHT_QUOTE_PATTERN.sub("角色对白", text)
    return text


def _build_audio_prompt_lines(segment: dict[str, Any], sound_effects: str) -> list[str]:
    background_sound = clean_field_text(segment.get("background_sound", ""))
    music = clean_field_text(segment.get("music", ""))
    voiceover = clean_field_text(segment.get("voiceover", ""))
    dialogue_turns = segment.get("dialogue_turns", []) if isinstance(segment.get("dialogue_turns", []), list) else []
    audio_lines = ["音频设计：必须生成非静音视频，整段保持可听见的连续声场，不允许只出画面不出声音"]
    audio_lines.append("画面文字约束：禁止任何字幕、对白字卡、唱词条、屏幕贴片文字、底部中英文字、水印、角标和自动生成台词字")
    audio_lines.append("对白呈现方式：对白只能通过人物表演、口型和音频呈现，不得在画面中转成字幕、题字、贴片文案或弹幕文字")
    if background_sound:
        audio_lines.append(f"环境底噪：{background_sound}")
    else:
        audio_lines.append("环境底噪：根据当前场景生成连续环境底噪，保证空间真实感，不要静音")
    if sound_effects:
        audio_lines.append(f"动作拟音：{sound_effects}")
    else:
        audio_lines.append("动作拟音：按画面动作同步生成脚步、布料、门轴、杯盏、风声等必要拟音")
    if voiceover:
        audio_lines.append(f"旁白：{voiceover}")
    elif dialogue_turns:
        audio_lines.append("台词音频：人物台词按时间轴对应槽位发声，口型与说话时机一致，旁白保持空缺，台词只允许存在于声音轨，不得上屏")
    else:
        audio_lines.append("台词音频：本段没有明确旁白和清晰对白，以环境底噪与动作拟音为主")
    if music:
        audio_lines.append(f"音乐：{music}")
    else:
        audio_lines.append("音乐：无额外配乐时，不要补成空白静音，优先保留场内声源、环境底噪和动作拟音")
    return audio_lines


def _subtitle_hard_lock_prompt_lines() -> list[str]:
    return [
        "无字幕硬锁：最终成片必须是无字幕版本，禁止生成任何新增台词字、对白字幕、唱词条、旁白字卡、屏幕贴片文案、底部白字、顶部标题字、水印和角标",
        "台词不上屏硬锁：凡是人物说话、喊叫、哭腔、争吵、画外音、旁白和环境人声，全部只能通过声音与口型表达，不得以任何形式转成画面文字",
        "冲突优先级：如果模型在台词可懂与画面无字之间发生冲突，优先保证画面无字幕，宁可减弱口型清晰度，也绝不允许把台词打成字幕",
        "文字生成禁令：除场景里本就存在且不可避免的自然环境旧字样外，不得为了补充信息新增任何现代字幕、翻译字、说明字或自动转写文字",
    ]


def _normalize_timeline_slot_contents(raw_timeline: list[Any]) -> list[str]:
    slot_contents = ["", "", ""]
    for index, raw_line in enumerate(list(raw_timeline or [])[:3]):
        text = clean_field_text(raw_line)
        if not text:
            continue
        if "：" in text:
            prefix, content = text.split("：", 1)
            if clean_field_text(prefix) in VIDEO_TIMELINE_SLOT_LABELS:
                slot_contents[index] = clean_field_text(content)
                continue
        if ":" in text:
            prefix, content = text.split(":", 1)
            if clean_field_text(prefix) in VIDEO_TIMELINE_SLOT_LABELS:
                slot_contents[index] = clean_field_text(content)
                continue
        slot_contents[index] = text
    return slot_contents


def _dialogue_render_verb(text: str, order: int) -> str:
    if any(marker in text for marker in ("？", "?", "吗", "呢")):
        return "开口质问" if order == 0 else "立刻回应"
    if any(marker in text for marker in ("！", "!")):
        return "激动说话" if order == 0 else "激动回应"
    return "开口说话" if order == 0 else "接话回应"


def _dialogue_summary_by_slot(dialogue_turns: list[dict[str, Any]]) -> dict[int, list[str]]:
    summaries: dict[int, list[str]] = {0: [], 1: [], 2: []}
    for dialogue in dialogue_turns or []:
        if not isinstance(dialogue, dict):
            continue
        slot_index = dialogue_timing_slot_index(str(dialogue.get("timing_hint", "") or ""))
        if slot_index is None:
            continue
        speaker = clean_field_text(dialogue.get("speaker", "")) or "人物"
        text = str(dialogue.get("text", "") or "")
        phrase = f"{speaker}{_dialogue_render_verb(text, len(summaries[slot_index]))}"
        if phrase not in summaries[slot_index]:
            summaries[slot_index].append(phrase)
    return summaries


def _strip_verbatim_dialogue(text: str) -> str:
    normalized = str(text or "").strip()
    if not normalized:
        return ""
    normalized = INLINE_SPEAKER_QUOTE_PATTERN.sub("", normalized)
    normalized = re.sub(r"[：:]\s*[\"“][^\"”]{1,120}[\"”]", "", normalized)
    normalized = INLINE_QUOTE_PATTERN.sub("", normalized)
    normalized = re.sub(r"\s+", " ", normalized)
    normalized = re.sub(r"[，；]\s*[，；]+", "，", normalized)
    normalized = re.sub(r"(，\s*){2,}", "，", normalized)
    normalized = re.sub(r"(；\s*){2,}", "；", normalized)
    return normalized.strip("，。；：: ")


def _normalize_video_timeline_for_no_subtitles(raw_timeline: list[Any], dialogue_turns: list[dict[str, Any]]) -> list[str]:
    slot_contents = _normalize_timeline_slot_contents(raw_timeline)
    dialogue_summaries = _dialogue_summary_by_slot(dialogue_turns)
    normalized: list[str] = []
    for index, label in enumerate(VIDEO_TIMELINE_SLOT_LABELS):
        text = _strip_verbatim_dialogue(slot_contents[index])
        text = text.replace(" 对白：", " 台词仅发声不上屏：")
        text = text.replace("对白：", "台词仅发声不上屏：")
        if dialogue_summaries[index]:
            summary = "，".join(dialogue_summaries[index]) + "，台词只通过声音和口型呈现，不上字幕"
            if text:
                text = f"{text}；{summary}"
            else:
                text = summary
        if text:
            normalized.append(f"{label}：{text}")
        else:
            normalized.append(f"{label}：")
    return normalized


def build_seedance_segment_video_prompt(segment: dict[str, Any], manifest: dict[str, Any]) -> str:
    dialogue_turns = segment.get("dialogue_turns", []) if isinstance(segment.get("dialogue_turns", []), list) else []
    timeline_lines = _normalize_video_timeline_for_no_subtitles(
        list(segment.get("timeline", []) or []),
        dialogue_turns,
    )
    timeline = "；".join(clean_field_text(item) for item in timeline_lines if clean_field_text(item))
    sound_effects = "；".join(clean_field_text(item) for item in (segment.get("sound_effects", []) or []) if clean_field_text(item))
    parts = [
        "时长要求：整段固定15秒，严格按0-5秒、5-10秒、10-15秒三段执行，不允许缩短、跳段或延长",
        f"绝对主体：{clean_field_text(segment.get('absolute_subject', ''))}",
        f"核心动作：{clean_field_text(segment.get('core_action', ''))}",
        f"背景客体边界：{clean_field_text(segment.get('background_boundary', ''))}",
        f"空间锚点：{clean_field_text(segment.get('space_anchor', ''))}",
        f"站位落点：{clean_field_text(segment.get('blocking_points', ''))}",
        f"动作走位：{clean_field_text(segment.get('movement_rule', ''))}",
        f"镜头：{clean_field_text(segment.get('camera', ''))}",
        f"时间轴：{timeline}",
        f"连续性锁：{clean_field_text(segment.get('continuity_lock', ''))}",
        f"禁止变化：{clean_field_text(segment.get('forbidden_changes', ''))}",
        f"参考图使用规则：{clean_field_text(segment.get('reference_usage', ''))}",
        "人物一致性要求：凡是本段出现的人物，长相、发型、服装系统必须严格锁定到对应人物参考图，不允许换脸、改发型、改服装、改年龄感",
        "移动硬约束：凡是人物发生进门、出门、上楼、带路、跟随、逼近、撤离、转身离开等位移动作，身体朝向、脚步方向、运动矢量与最终目的地必须一致",
        "禁止错误运动：禁止倒着走、逆向滑步、身体朝镜头但脚步向反方向、已经往室内前进却视觉上像在退出空间",
        "朝向约束：除非剧本明确要求回头、停步对视、正面情绪展示，否则不要为了出脸而把人物强行转向镜头；允许侧脸、背身、肩背、斜侧，只要动作逻辑正确",
        "镜头约束：镜头应观察人物完成动作，不得把人物实际的前进方向改写成朝镜头走来；若人物正在进入门内、走向楼梯、被引向室内深处，镜头可侧拍、跟拍、斜后拍，但不能制造倒着走的效果",
    ]
    parts.extend(_subtitle_hard_lock_prompt_lines())
    parts.extend(_role_distinction_prompt_lines(segment))
    parts.extend(_build_audio_prompt_lines(segment, sound_effects))
    parts.extend(_reference_binding_prompt_lines(segment, manifest))
    prompt = "。".join(part for part in parts if clean_field_text(part.split("：", 1)[-1])) + "。"
    return _sanitize_copyright_sensitive_prompt(prompt)


def _normalized_audio_reference_urls(segment: dict[str, Any], manifest: dict[str, Any], settings) -> list[str]:
    refs: list[str] = []

    def _append_many(values: Any) -> None:
        if isinstance(values, (list, tuple)):
            items = values
        elif values:
            items = [values]
        else:
            items = []
        for value in items:
            text = str(value or "").strip()
            if text and text not in refs:
                refs.append(text)

    segment_audio_refs = manifest.get("segment_audio_refs", {}) if isinstance(manifest.get("segment_audio_refs", {}), dict) else {}
    segment_index = str(int(segment.get("index", 0) or 0))
    _append_many(segment.get("reference_audio_urls", []))
    _append_many(segment_audio_refs.get(segment_index, []))
    _append_many(manifest.get("video_audio_reference_urls", []))
    _append_many(getattr(settings, "video_audio_reference_urls", ()))
    return refs


def _submission_error_text(submission: dict[str, Any]) -> str:
    return str(submission.get("message", "") or submission)


def _is_privacy_rejection(submission: dict[str, Any]) -> bool:
    return "InputImageSensitiveContentDetected.PrivacyInformation" in _submission_error_text(submission)


def _is_asset_processing_rejection(submission: dict[str, Any]) -> bool:
    text = _submission_error_text(submission)
    return "asset is still processing and is not available yet" in text.lower()


def _response_code(payload: dict[str, Any]) -> int:
    value = payload.get("code", 1)
    return int(1 if value is None else value)


def _upload_reference_assets(
    reference_images: list[dict[str, str]],
    segment: dict[str, Any],
    manifest: dict[str, Any],
    settings,
    headers: dict[str, str],
    *,
    force_upload_http: bool = False,
) -> list[dict[str, str]]:
    base_url = _seedance_base_url(settings)
    asset_cache = manifest.setdefault("seedance_asset_urls", {}) if isinstance(manifest, dict) else {}
    uploaded_assets = manifest.setdefault("seedance_uploaded_assets", []) if isinstance(manifest, dict) else []
    uploaded_by_url = {
        str(item.get("source_url", "")).strip(): str(item.get("asset_url", "")).strip()
        for item in uploaded_assets
        if isinstance(item, dict)
    }
    results: list[dict[str, str]] = []
    for offset, item in enumerate(reference_images):
        candidate = str(item.get("url", "")).strip()
        if not candidate:
            continue
        if candidate.startswith("asset://"):
            results.append(dict(item))
            continue
        if candidate.startswith(("http://", "https://")) and not force_upload_http:
            results.append(dict(item))
            continue
        cached = str(asset_cache.get(candidate, "")).strip() or str(uploaded_by_url.get(candidate, "")).strip()
        if cached.startswith("asset://"):
            results.append({**item, "url": cached})
            continue
        upload_url = candidate
        if candidate.startswith(("http://", "https://")):
            upload_url = _resolve_http_reference_upload_url(candidate)
        else:
            local_path = Path(candidate)
            if not local_path.exists():
                continue
            upload_url = _resolve_local_reference_upload_url(local_path)
        asset_name = _sanitize_asset_name(
            f"seg-{int(segment.get('index', 0) or 0):03d}-{item.get('name', '') or 'reference'}-{offset + 1}"
        )
        submission = post_json_with_retries(
            url=f"{base_url}/batch-upload-asset",
            payload={
                "group_name": f"seedance-seg-{int(segment.get('index', 0) or 0):03d}-assets",
                "assets": [{"name": asset_name, "url": upload_url, "asset_type": "Image"}],
            },
            headers=headers,
            timeout=min(max(settings.video_poll_timeout, 180), 600),
            retries=2,
            retry_delay_sec=6,
        )
        if not submission.get("successful", False) or _response_code(submission) != 0:
            raise RuntimeError(f"参考图资产上传失败: {submission}")
        result_items = ((submission.get("data", {}) if isinstance(submission.get("data", {}), dict) else {}) or {}).get("results", [])
        asset_url = ""
        if isinstance(result_items, list) and result_items:
            first = result_items[0] if isinstance(result_items[0], dict) else {}
            asset_url = str(first.get("asset_url", "")).strip()
            if not asset_url.startswith("asset://"):
                asset_id = str(first.get("asset_id", "")).strip()
                if asset_id:
                    asset_url = f"asset://{asset_id}"
        if not asset_url.startswith("asset://"):
            data_block = submission.get("data", {}) if isinstance(submission.get("data", {}), dict) else {}
            assets = data_block.get("assets", [])
            if isinstance(assets, list) and assets:
                first = assets[0] if isinstance(assets[0], dict) else {}
                asset_id = str(first.get("asset_id", "")).strip()
                if asset_id:
                    asset_url = f"asset://{asset_id}"
        if not asset_url.startswith("asset://"):
            raise RuntimeError(f"参考图资产上传返回缺少 asset_url: {submission}")
        asset_cache[candidate] = asset_url
        uploaded_assets.append({"source_url": candidate, "asset_url": asset_url, "asset_name": asset_name, "segment_index": int(segment.get("index", 0) or 0)})
        results.append({**item, "url": asset_url})
    return results


def _build_reference_image_payload(
    prompt: str,
    reference_images: list[dict[str, str]],
    reference_audio_urls: list[str],
    duration: int,
    settings,
    *,
    as_create_task: bool,
) -> dict[str, Any]:
    if as_create_task:
        payload = {
            "model": settings.video_model,
            "prompt": prompt,
            "image_urls": [{"url": item["url"], "role": item.get("role", "reference_image")} for item in reference_images],
            "ratio": settings.video_ratio,
            "duration": duration,
            "generate_audio": settings.video_generate_audio,
        }
    else:
        payload = {
            "model": settings.video_model,
            "prompt": prompt,
            "image_urls": [item["url"] for item in reference_images],
            "ratio": settings.video_ratio,
            "duration": duration,
            "generate_audio": settings.video_generate_audio,
        }
    if reference_audio_urls:
        if as_create_task:
            payload["audio_urls"] = [{"url": url, "role": "reference_audio"} for url in reference_audio_urls]
        else:
            payload["audio_urls"] = list(reference_audio_urls)
    if settings.video_resolution:
        payload["resolution"] = settings.video_resolution
    return payload


def _character_ref_names(reference_images: list[dict[str, str]]) -> set[str]:
    names: set[str] = set()
    for item in reference_images:
        if clean_field_text(item.get("kind", "")) != "character":
            continue
        name = clean_field_text(item.get("name", ""))
        if name:
            names.add(name)
    return names


def _submit_video_payload(
    endpoint: str,
    payload: dict[str, Any],
    headers: dict[str, str],
    settings,
) -> dict[str, Any]:
    return post_json_with_retries(
        url=endpoint,
        payload=payload,
        headers=headers,
        timeout=settings.video_poll_timeout,
        retries=2,
        retry_delay_sec=6,
    )


def _assetify_character_references(
    reference_images: list[dict[str, str]],
    segment: dict[str, Any],
    manifest: dict[str, Any],
    settings,
    headers: dict[str, str],
) -> list[dict[str, str]]:
    character_images = [dict(item) for item in reference_images if clean_field_text(item.get("kind", "")) == "character"]
    other_images = [dict(item) for item in reference_images if clean_field_text(item.get("kind", "")) != "character"]
    if not character_images:
        return [dict(item) for item in reference_images]
    uploaded_characters = _upload_reference_assets(
        character_images,
        segment,
        manifest,
        settings,
        headers,
        force_upload_http=True,
    )
    return other_images + uploaded_characters


def _inline_reference_assets(reference_images: list[dict[str, str]]) -> list[dict[str, str]]:
    inline_assets: list[dict[str, str]] = []
    for item in reference_images:
        candidate = str(item.get("url", "")).strip()
        if not candidate:
            continue
        if _is_http_url(candidate) or candidate.startswith("data:"):
            inline_assets.append(dict(item))
            continue
        local_path = Path(candidate)
        if not local_path.exists():
            continue
        inline_assets.append({**item, "url": _resolve_local_reference_upload_url(local_path)})
    return inline_assets


def _build_strict_reference_candidates(
    storyboard_asset: dict[str, str] | None,
    scene_asset: dict[str, str] | None,
    blocking_asset: dict[str, str] | None,
    char_assets: list[dict[str, str]],
    *,
    deprioritize_kinds: set[str] | None = None,
) -> list[list[dict[str, str]]]:
    candidates: list[list[dict[str, str]]] = []
    deprioritized = deprioritize_kinds or set()
    if scene_asset and blocking_asset and char_assets:
        candidates.append(_dedupe_assets([scene_asset, blocking_asset, *char_assets], limit=5))
        candidates.append(_dedupe_assets([scene_asset, blocking_asset, *char_assets], limit=None))
    if scene_asset and char_assets:
        candidates.append(_dedupe_assets([scene_asset, *char_assets], limit=5))
    if blocking_asset and char_assets:
        candidates.append(_dedupe_assets([blocking_asset, *char_assets], limit=5))
    if scene_asset and blocking_asset:
        candidates.append(_dedupe_assets([scene_asset, blocking_asset], limit=5))
    storyboard_candidates: list[list[dict[str, str]]] = []
    if storyboard_asset and storyboard_asset.get("url") and scene_asset and blocking_asset and char_assets:
        storyboard_candidates.append(_dedupe_assets([storyboard_asset, scene_asset, blocking_asset, *char_assets], limit=5))
    if storyboard_asset and storyboard_asset.get("url") and scene_asset and char_assets:
        storyboard_candidates.append(_dedupe_assets([storyboard_asset, scene_asset, *char_assets], limit=5))
    if storyboard_asset and storyboard_asset.get("url") and char_assets:
        storyboard_candidates.append(_dedupe_assets([storyboard_asset, *char_assets], limit=5))
    if storyboard_asset and storyboard_asset.get("url") and scene_asset:
        storyboard_candidates.append(_dedupe_assets([storyboard_asset, scene_asset], limit=5))
    if scene_asset:
        candidates.append([scene_asset])
    if blocking_asset:
        candidates.append([blocking_asset])
    if char_assets:
        candidates.append(_dedupe_assets(char_assets, limit=5))
    if storyboard_asset and storyboard_asset.get("url"):
        storyboard_candidates.append([storyboard_asset])
    if "storyboard" in deprioritized:
        candidates.extend(storyboard_candidates)
    else:
        candidates.extend(storyboard_candidates)
    return [candidate for candidate in candidates if candidate]


def _submit_video_task_for_segment(segment: dict[str, Any], manifest: dict[str, Any], settings) -> dict[str, Any]:
    base_url = _seedance_base_url(settings)
    headers = {}
    video_api_key = settings.video_api_key or os.environ.get("VIDEO_API_KEY") or ""
    if video_api_key:
        headers["Authorization"] = f"Bearer {video_api_key}"

    prompt = build_seedance_segment_video_prompt(segment, manifest)
    reference_preflight = _video_reference_conflict_preflight(segment, manifest, prompt)
    if clean_field_text(reference_preflight.get("status", "")) == "conflict":
        appendix = clean_field_text(reference_preflight.get("prompt_appendix", ""))
        if not appendix and (reference_preflight.get("findings", []) or []):
            appendix = (
                "检测到参考图与动作/空间逻辑冲突；遇到冲突时，优先服从视频提示词中的动作文字、场景底图的空间骨架和人物参考图的身份锁定，"
                "有问题的分镜图只参考构图密度与人物关系，不锁错误朝向、错误门向和错误服装。"
            )
        if appendix:
            prompt = f"{prompt} 参考图冲突仲裁：{appendix}。"
    storyboard_asset = _storyboard_reference_asset(segment, manifest)
    scene_asset = _scene_reference_asset(segment, manifest)
    blocking_asset = _blocking_reference_asset(segment, manifest)
    char_assets = _character_reference_assets(segment, manifest)
    required_character_names = _character_ref_names(char_assets)
    require_character_lock = bool(required_character_names) and bool(getattr(settings, "video_require_character_lock", True))
    audio_reference_urls = _normalized_audio_reference_urls(segment, manifest, settings)
    duration = _segment_duration_for_video(segment)
    payload_candidates: list[dict[str, Any]] = []
    seen_payload_urls: set[tuple[str, ...]] = set()
    deprioritize_kinds = set(reference_preflight.get("deprioritize_reference_kinds", []) or [])
    if clean_field_text(reference_preflight.get("status", "")) == "conflict":
        problematic = set(reference_preflight.get("problematic_reference_kinds", []) or [])
        if "storyboard" in problematic:
            deprioritize_kinds.add("storyboard")
    for reference_images in _build_strict_reference_candidates(
        storyboard_asset,
        scene_asset,
        blocking_asset,
        char_assets,
        deprioritize_kinds=deprioritize_kinds,
    ):
        if require_character_lock and _character_ref_names(reference_images) != required_character_names:
            continue
        urls = tuple(item["url"] for item in reference_images if item.get("url"))
        if not urls or urls in seen_payload_urls:
            continue
        seen_payload_urls.add(urls)
        payload_candidates.append({"reference_images": [dict(item) for item in reference_images], "image_urls": list(urls)})

    if require_character_lock and not payload_candidates:
        raise RuntimeError(
            "人物参考图锁定失败: 当前分镜存在人物参考图，但没有构造出包含全部人物参考图的有效提交候选。"
        )

    if not payload_candidates:
        payload = {
            "model": settings.video_model,
            "prompt": prompt,
            "ratio": settings.video_ratio,
            "duration": duration,
            "generate_audio": settings.video_generate_audio,
        }
        if audio_reference_urls:
            payload["audio_urls"] = list(audio_reference_urls)
        if settings.video_resolution:
            payload["resolution"] = settings.video_resolution
        payload_candidates.append({"payload": payload})

    last_submission: dict[str, Any] | None = None
    candidate_errors: list[str] = []
    for candidate in payload_candidates:
        if "payload" in candidate:
            payload = candidate["payload"]
            endpoint = f"{base_url}/text-to-video"
            submission = post_json_with_retries(
                url=endpoint,
                payload=payload,
                headers=headers,
                timeout=settings.video_poll_timeout,
                retries=2,
                retry_delay_sec=6,
            )
            last_submission = submission
            if submission.get("successful", False) and _response_code(submission) == 0:
                task_id = str(((submission.get("data", {}) if isinstance(submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                if not task_id:
                    raise RuntimeError(f"视频任务提交返回缺少 task_id: {submission}")
                return {
                    "endpoint": endpoint,
                    "payload": payload,
                    "submission": submission,
                    "task_id": task_id,
                    "reference_preflight": reference_preflight,
                }
            raise RuntimeError(f"视频任务提交失败: {submission}")

        reference_images = candidate.get("reference_images", []) if isinstance(candidate.get("reference_images", []), list) else []
        prepared_images = reference_images
        has_http_character_refs = any(
            clean_field_text(image.get("kind", "")) == "character"
            and _is_http_url(str(image.get("url", "")).strip())
            for image in reference_images
        )
        if required_character_names and has_http_character_refs:
            try:
                prepared_images = _assetify_character_references(reference_images, segment, manifest, settings, headers)
            except Exception as exc:
                if require_character_lock:
                    raise RuntimeError(f"人物参考图锁定失败: {exc}") from exc
                candidate_errors.append(f"pre_assetify_failed[{','.join(candidate.get('image_urls', []))}]: {exc}")
                prepared_images = reference_images
            if require_character_lock:
                prepared_character_names = _character_ref_names(prepared_images)
                if prepared_character_names != required_character_names:
                    raise RuntimeError(
                        "人物参考图锁定失败: 提交前的人物参考图集合不完整，已阻止退化到缺角色情况。"
                    )
        has_local_file_refs = any(
            str(image.get("url", "")).strip()
            and not _is_http_url(image.get("url", ""))
            and not str(image.get("url", "")).startswith("data:")
            for image in prepared_images
        )
        if has_local_file_refs:
            inline_images = _inline_reference_assets(prepared_images)
            if not inline_images:
                candidate_errors.append(f"inline_reference_prepare_failed[{','.join(candidate.get('image_urls', []))}]")
                continue
            if require_character_lock:
                inline_character_names = _character_ref_names(inline_images)
                if inline_character_names != required_character_names:
                    raise RuntimeError(
                        "人物参考图锁定失败: 内联提交前的人物参考图集合不完整，已阻止退化到缺角色情况。"
                    )
            payload = _build_reference_image_payload(prompt, inline_images, audio_reference_urls, duration, settings, as_create_task=True)
            endpoint = f"{base_url}/create-task"
            submission = _submit_video_payload(endpoint, payload, headers, settings)
            last_submission = submission
            if submission.get("successful", False) and _response_code(submission) == 0:
                task_id = str(((submission.get("data", {}) if isinstance(submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                if not task_id:
                    raise RuntimeError(f"视频任务提交返回缺少 task_id: {submission}")
                return {
                    "endpoint": endpoint,
                    "payload": payload,
                    "submission": submission,
                    "task_id": task_id,
                    "reference_preflight": reference_preflight,
                }
            candidate_errors.append(f"inline_submission_failed[{','.join(candidate.get('image_urls', []))}]: {submission}")
            continue
        inline_images: list[dict[str, str]] = []
        try:
            if any(not _is_http_url(image.get("url", "")) for image in prepared_images):
                prepared_images = _upload_reference_assets(prepared_images, segment, manifest, settings, headers)
        except Exception as exc:
            inline_images = _inline_reference_assets(reference_images)
            if require_character_lock and inline_images:
                inline_character_names = _character_ref_names(inline_images)
                if inline_character_names != required_character_names:
                    raise RuntimeError(f"人物参考图锁定失败: {exc}") from exc
            elif require_character_lock:
                raise RuntimeError(f"人物参考图锁定失败: {exc}") from exc
            candidate_errors.append(f"reference_prepare_failed[{','.join(candidate.get('image_urls', []))}]: {exc}")
            if not inline_images:
                continue
            payload = _build_reference_image_payload(prompt, inline_images, audio_reference_urls, duration, settings, as_create_task=True)
            endpoint = f"{base_url}/create-task"
            submission = _submit_video_payload(endpoint, payload, headers, settings)
            last_submission = submission
            if submission.get("successful", False) and _response_code(submission) == 0:
                task_id = str(((submission.get("data", {}) if isinstance(submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                if not task_id:
                    raise RuntimeError(f"视频任务提交返回缺少 task_id: {submission}")
                return {
                    "endpoint": endpoint,
                    "payload": payload,
                    "submission": submission,
                    "task_id": task_id,
                    "reference_preflight": reference_preflight,
                }
            candidate_errors.append(f"inline_submission_failed[{','.join(candidate.get('image_urls', []))}]: {submission}")
            continue
        if require_character_lock:
            create_first_payload = _build_reference_image_payload(prompt, prepared_images, audio_reference_urls, duration, settings, as_create_task=True)
            create_first_endpoint = f"{base_url}/create-task"
            create_first_submission = _submit_video_payload(create_first_endpoint, create_first_payload, headers, settings)
            last_submission = create_first_submission
            if create_first_submission.get("successful", False) and _response_code(create_first_submission) == 0:
                task_id = str(((create_first_submission.get("data", {}) if isinstance(create_first_submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                if not task_id:
                    raise RuntimeError(f"视频任务提交返回缺少 task_id: {create_first_submission}")
                return {
                    "endpoint": create_first_endpoint,
                    "payload": create_first_payload,
                    "submission": create_first_submission,
                    "task_id": task_id,
                    "reference_preflight": reference_preflight,
                }
            raise RuntimeError(f"人物参考图锁定失败: {create_first_submission}")
        prefer_create_task_first = bool(audio_reference_urls) or any(
            clean_field_text(image.get("kind", "")) == "character" for image in prepared_images
        )
        if prefer_create_task_first:
            create_first_payload = _build_reference_image_payload(prompt, prepared_images, audio_reference_urls, duration, settings, as_create_task=True)
            create_first_endpoint = f"{base_url}/create-task"
            create_first_submission = _submit_video_payload(create_first_endpoint, create_first_payload, headers, settings)
            last_submission = create_first_submission
            if create_first_submission.get("successful", False) and _response_code(create_first_submission) == 0:
                task_id = str(((create_first_submission.get("data", {}) if isinstance(create_first_submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                if not task_id:
                    raise RuntimeError(f"视频任务提交返回缺少 task_id: {create_first_submission}")
                return {
                    "endpoint": create_first_endpoint,
                    "payload": create_first_payload,
                    "submission": create_first_submission,
                    "task_id": task_id,
                    "reference_preflight": reference_preflight,
                }
            candidate_errors.append(f"create_task_submission_failed[{','.join(candidate.get('image_urls', []))}]: {create_first_submission}")
        reference_payload = _build_reference_image_payload(prompt, prepared_images, audio_reference_urls, duration, settings, as_create_task=False)
        reference_endpoint = f"{base_url}/reference-image-to-video"
        reference_submission = _submit_video_payload(reference_endpoint, reference_payload, headers, settings)
        last_submission = reference_submission
        if reference_submission.get("successful", False) and _response_code(reference_submission) == 0:
            task_id = str(((reference_submission.get("data", {}) if isinstance(reference_submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
            if not task_id:
                raise RuntimeError(f"视频任务提交返回缺少 task_id: {reference_submission}")
            return {
                "endpoint": reference_endpoint,
                "payload": reference_payload,
                "submission": reference_submission,
                "task_id": task_id,
                "reference_preflight": reference_preflight,
            }
        candidate_errors.append(f"reference_image_submission_failed[{','.join(candidate.get('image_urls', []))}]: {reference_submission}")
        create_task_images = inline_images or prepared_images
        payload = _build_reference_image_payload(prompt, create_task_images, audio_reference_urls, duration, settings, as_create_task=True)
        endpoint = f"{base_url}/create-task"
        submission = _submit_video_payload(endpoint, payload, headers, settings)
        last_submission = submission
        if submission.get("successful", False) and _response_code(submission) == 0:
            task_id = str(((submission.get("data", {}) if isinstance(submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
            if not task_id:
                raise RuntimeError(f"视频任务提交返回缺少 task_id: {submission}")
            return {
                "endpoint": endpoint,
                "payload": payload,
                "submission": submission,
                "task_id": task_id,
                "reference_preflight": reference_preflight,
            }
        if _is_asset_processing_rejection(submission):
            asset_submission: dict[str, Any] = submission
            for asset_attempt in range(4):
                time.sleep(8 * (asset_attempt + 1))
                asset_submission = _submit_video_payload(endpoint, payload, headers, settings)
                last_submission = asset_submission
                if asset_submission.get("successful", False) and _response_code(asset_submission) == 0:
                    task_id = str(((asset_submission.get("data", {}) if isinstance(asset_submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                    if not task_id:
                        raise RuntimeError(f"视频任务提交返回缺少 task_id: {asset_submission}")
                    return {
                        "endpoint": endpoint,
                        "payload": payload,
                        "submission": asset_submission,
                        "task_id": task_id,
                        "reference_preflight": reference_preflight,
                    }
                if _is_asset_processing_rejection(asset_submission):
                    continue
                candidate_errors.append(f"asset_processing_retry_failed[{','.join(candidate.get('image_urls', []))}]: {asset_submission}")
                break
            if _is_asset_processing_rejection(asset_submission):
                candidate_errors.append(f"asset_processing_retry_timeout[{','.join(candidate.get('image_urls', []))}]: {asset_submission}")
            continue
        if _is_privacy_rejection(submission):
            asset_images = _assetify_character_references(reference_images, segment, manifest, settings, headers)
            if asset_images:
                asset_payload = _build_reference_image_payload(prompt, asset_images, audio_reference_urls, duration, settings, as_create_task=True)
                asset_endpoint = f"{base_url}/create-task"
                asset_submission: dict[str, Any] = {}
                for asset_attempt in range(4):
                    if asset_attempt > 0:
                        time.sleep(8 * asset_attempt)
                    asset_submission = _submit_video_payload(asset_endpoint, asset_payload, headers, settings)
                    last_submission = asset_submission
                    if asset_submission.get("successful", False) and _response_code(asset_submission) == 0:
                        task_id = str(((asset_submission.get("data", {}) if isinstance(asset_submission.get("data", {}), dict) else {}) or {}).get("task_id", "")).strip()
                        if not task_id:
                            raise RuntimeError(f"视频任务提交返回缺少 task_id: {asset_submission}")
                        return {
                            "endpoint": asset_endpoint,
                            "payload": asset_payload,
                            "submission": asset_submission,
                            "task_id": task_id,
                            "reference_preflight": reference_preflight,
                        }
                    if _is_asset_processing_rejection(asset_submission):
                        continue
                    if _is_privacy_rejection(asset_submission):
                        break
                    candidate_errors.append(f"asset_submission_failed[{','.join(candidate.get('image_urls', []))}]: {asset_submission}")
                    break
                if _is_privacy_rejection(asset_submission):
                    continue
                candidate_errors.append(f"asset_submission_failed[{','.join(candidate.get('image_urls', []))}]: {asset_submission}")
                continue
            continue
        if not _is_privacy_rejection(submission):
            candidate_errors.append(f"submission_failed[{','.join(candidate.get('image_urls', []))}]: {submission}")
            continue
    error_suffix = f" | candidate_errors={' || '.join(candidate_errors[:8])}" if candidate_errors else ""
    raise RuntimeError(f"视频任务提交失败: {last_submission}{error_suffix}")


def _poll_video_task(task_id: str, segment: dict[str, Any], settings) -> dict[str, Any]:
    base_url = _seedance_base_url(settings)
    headers = {}
    video_api_key = settings.video_api_key or os.environ.get("VIDEO_API_KEY") or ""
    if video_api_key:
        headers["Authorization"] = f"Bearer {video_api_key}"

    deadline = time.time() + settings.video_poll_timeout
    payload = {
        "task_id": task_id,
        "video_name": f"segment_{int(segment.get('index', 0) or 0):03d}",
        "aspect_ratio": _aspect_ratio_bucket(settings.video_ratio),
    }
    last_response: dict[str, Any] = {}
    while time.time() < deadline:
        response = post_json_with_retries(
            url=f"{base_url}/task-status",
            payload=payload,
            headers=headers,
            timeout=min(settings.video_poll_interval + 30, settings.video_poll_timeout),
            retries=1,
            retry_delay_sec=4,
        )
        last_response = response
        if not response.get("successful", False) or _response_code(response) != 0:
            time.sleep(settings.video_poll_interval)
            continue
        data = response.get("data", {}) if isinstance(response.get("data", {}), dict) else {}
        status = clean_field_text(data.get("status", "")).lower()
        if status in {"success", "succeeded"} and (data.get("oss_url") or data.get("video_url")):
            return response
        if status in {"failed", "failure"}:
            return response
        time.sleep(settings.video_poll_interval)
    return last_response or {"successful": False, "code": 1, "message": "video_poll_timeout", "data": {"task_id": task_id}}


def _write_video_generation_progress(output_dir: Path, stem: str, records: list[dict[str, Any]]) -> None:
    progress_path = output_dir / f"{stem}_video_generation_tasks.partial.json"
    progress_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


def generate_seedance_videos_v2(bundle: dict[str, Any], manifest: dict[str, Any], output_dir: Path, stem: str, settings) -> list[dict[str, Any]]:
    if not settings.generate_videos:
        return []
    compiled = bundle.get("seedance_compiled", {}) if isinstance(bundle.get("seedance_compiled", {}), dict) else {}
    segments = compiled.get("segments", []) if isinstance(compiled.get("segments", []), list) else []
    base_segments = {int(item.get("index", 0) or 0): item for item in bundle.get("segments", []) if isinstance(item, dict)}
    results: list[dict[str, Any]] = []
    pending_polls: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for compiled_segment in segments:
        if not isinstance(compiled_segment, dict):
            continue
        index = int(compiled_segment.get("index", 0) or 0)
        base_segment = dict(base_segments.get(index, {}))
        working_segment = {**base_segment, **compiled_segment}
        try:
            submitted = _submit_video_task_for_segment(working_segment, manifest, settings)
            record = {
                "segment_index": index,
                "scene_name": clean_field_text(working_segment.get("scene_name", "")),
                "task_id": submitted["task_id"],
                "endpoint": submitted["endpoint"],
                "request_payload": submitted["payload"],
                "submission": submitted["submission"],
                "reference_preflight": submitted.get("reference_preflight", {}),
                "status_response": {},
                "status": "submitted",
                "progress": 0,
                "video_url": "",
                "oss_url": "",
                "error": "",
            }
            results.append(record)
            pending_polls.append((record, working_segment))
            _write_video_generation_progress(output_dir, stem, results)
        except Exception as exc:  # pragma: no cover
            results.append(
                {
                    "segment_index": index,
                    "scene_name": clean_field_text(working_segment.get("scene_name", "")),
                    "task_id": "",
                    "endpoint": "",
                    "request_payload": {},
                    "submission": {},
                    "reference_preflight": {},
                    "status_response": {},
                    "status": "failed",
                    "progress": 0,
                    "video_url": "",
                    "oss_url": "",
                    "error": str(exc),
                }
            )
            _write_video_generation_progress(output_dir, stem, results)
            if bool(getattr(settings, "video_require_character_lock", True)) and _character_reference_assets(working_segment, manifest):
                break

    for record, working_segment in pending_polls:
        polled = _poll_video_task(str(record.get("task_id", "")).strip(), working_segment, settings)
        data = polled.get("data", {}) if isinstance(polled.get("data", {}), dict) else {}
        record["status_response"] = polled
        record["status"] = clean_field_text(data.get("status", "")) or "failed"
        record["progress"] = int(data.get("progress", 0) or 0)
        record["video_url"] = str(data.get("video_url", "")).strip()
        record["oss_url"] = str(data.get("oss_url", "")).strip()
        if record["status"] in {"failed", "failure"} and not record.get("error"):
            record["error"] = str(data.get("message", "") or polled.get("message", "") or "video_task_failed").strip()
        _write_video_generation_progress(output_dir, stem, results)

    return results
