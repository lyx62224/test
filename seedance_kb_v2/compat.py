from __future__ import annotations

import argparse
import base64
import json
import math
import os
import re
import time
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET
from zipfile import ZipFile

try:
    import requests
except ModuleNotFoundError:  # pragma: no cover
    requests = None

from PIL import Image, ImageDraw, ImageFont

from continuity_story_prompt_builder import filter_retrieved_cards
from hybrid_prompt_knowledge_retriever_v1 import HybridPromptKnowledgeRetriever


CHINESE_TOKEN = re.compile(r"[A-Za-z0-9_]{2,}|[\u4e00-\u9fff]{2,}")
SAFE_FILENAME_PATTERN = re.compile(r"[^0-9A-Za-z\u4e00-\u9fff._-]+")
SECTION_SPLIT = re.compile(r"^第\s*(\d+)\s*段(?:（|\()?(?:(\d+)\s*s)?(?:）|\))?[:：]?\s*(.*)$")

CHARACTER_LAYOUT = "高分辨率专业角色设计图，角色三视图/转面图，纯白背景，横向布局，简洁极简布局。"
CHARACTER_STRUCTURE = (
    "同一角色仅作为参考视图重复出现，而非多个不同人物。"
    "左侧：全身转面视图，正面、左侧、背面。"
    "右上：六个头部参考视图，正面、俯视、背面、左侧面、3/4侧面、侧面特写。"
    "右下：六个服装与身体细节特写，优先展示最关键的面料质感、裤装结构、身体比例、眼睛与面部特征特写、完整鞋子细节。"
    "所有面板中的面部、发型、身体比例、服装和身份保持一致。"
)
CHARACTER_REALISM = (
    "写实人脸，自然骨相，不完美对称，左右脸存在细微差异，真实皮肤纹理，毛孔清晰但不过分夸张，"
    "肤色轻微不均，眼白不是纯白，虹膜纹理真实，眼球有轻微湿润感，面部阴影过渡自然，没有磨皮感，没有蜡像感。"
)
CHARACTER_LIGHTING = "中性摄影棚灯光，柔和前侧光，清晰轮廓定义，自然肤色，没有遮挡面部的剧烈阴影，材质清晰可见。"
CHARACTER_NEGATIVE = (
    "无额外角色，无复杂动作，无面部遮挡，无文字，无标签，无Logo，无水印，无UI元素，无背景场景。"
    "不要塑料皮肤，不要过度磨皮，不要完美对称脸，不要游戏角色脸，不要3D建模脸，不要现代造型。"
)

DEFAULT_IMAGE_API_URL = "https://api.qnaigc.com/v1/images/generations"
DEFAULT_IMAGE_EDIT_API_URL = "https://api.qnaigc.com/v1/images/edits"
DEFAULT_IMAGE_MODEL = "openai/gpt-image-2"
DEFAULT_IMAGE_SIZE = "1536x1024"
DEFAULT_IMAGE_QUALITY = "high"
TRAVEL_ARROW_MIN_DISTANCE = 0.12


def find_project_root(start: Path) -> Path:
    for candidate in [start, *start.parents]:
        if (candidate / "knowledge_base").exists():
            return candidate
    return start.parent


PROJECT_ROOT = find_project_root(Path(__file__).resolve())
DEFAULT_KB_DIR = PROJECT_ROOT / "knowledge_base" / "20_domain_models"

_KB_RETRIEVER: HybridPromptKnowledgeRetriever | None = None
_KB_DIR: Path = DEFAULT_KB_DIR


def clean_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def clean_field_text(text: str) -> str:
    return clean_whitespace(text).strip("，。； ")


def format_dialogue_turn(dialogue: dict[str, Any], *, include_timing: bool = False) -> str:
    if not isinstance(dialogue, dict):
        return ""
    speaker = clean_field_text(dialogue.get("speaker", ""))
    text = clean_field_text(dialogue.get("text", ""))
    if not text:
        return ""
    quote_text = f"“{text}”"
    prefix = f"{speaker}" if speaker else "人物"
    detail = f"{prefix}：{quote_text}"
    if include_timing:
        timing = clean_field_text(dialogue.get("timing_hint", ""))
        if timing:
            detail = f"{timing} {detail}"
    return detail


def _timeline_slot_labels() -> list[str]:
    return ["0-5秒", "5-10秒", "10-15秒"]


def dialogue_timing_slot_index(timing_hint: str) -> int | None:
    text = clean_whitespace(timing_hint)
    if not text:
        return None
    match = re.search(r"(\d+(?:\.\d+)?)\s*[-~到至]\s*(\d+(?:\.\d+)?)\s*秒", text)
    if match:
        start = float(match.group(1))
        if start < 5:
            return 0
        if start < 10:
            return 1
        return 2
    match = re.search(r"(\d+(?:\.\d+)?)\s*秒", text)
    if match:
        second = float(match.group(1))
        if second < 5:
            return 0
        if second < 10:
            return 1
        if second <= 15:
            return 2
    return None


def merge_dialogue_into_timeline(raw_timeline: list[Any], dialogue_turns: list[dict[str, Any]]) -> list[str]:
    labels = _timeline_slot_labels()
    slot_contents = ["", "", ""]
    for index, raw_line in enumerate(raw_timeline[:3]):
        text = clean_whitespace(raw_line)
        if not text:
            continue
        if "：" in text:
            prefix, content = text.split("：", 1)
            if clean_field_text(prefix) in labels:
                slot_contents[index] = clean_whitespace(content)
                continue
        if ":" in text:
            prefix, content = text.split(":", 1)
            if clean_field_text(prefix) in labels:
                slot_contents[index] = clean_whitespace(content)
                continue
        slot_contents[index] = text

    dialogues_by_slot: dict[int, list[str]] = {0: [], 1: [], 2: []}
    unassigned: list[str] = []
    for dialogue in dialogue_turns or []:
        detail = format_dialogue_turn(dialogue, include_timing=False)
        if not detail:
            continue
        dialogue_text = clean_field_text(dialogue.get("text", ""))
        slot_index = dialogue_timing_slot_index(str(dialogue.get("timing_hint", "")))
        if slot_index is None:
            if any(dialogue_text and dialogue_text in content for content in slot_contents):
                continue
            unassigned.append(detail)
            continue
        if dialogue_text and dialogue_text in slot_contents[slot_index]:
            continue
        dialogues_by_slot[slot_index].append(detail)

    for detail in unassigned:
        for index, content in enumerate(slot_contents):
            if content:
                dialogues_by_slot[index].append(detail)
                break
        else:
            dialogues_by_slot[0].append(detail)

    merged: list[str] = []
    for index, label in enumerate(labels):
        parts: list[str] = []
        if slot_contents[index]:
            parts.append(slot_contents[index])
        if dialogues_by_slot[index]:
            parts.append(" ".join(dialogues_by_slot[index]))
        content = " ".join(part for part in parts if part).strip()
        if content:
            merged.append(f"{label}：{content}")
        else:
            merged.append(f"{label}：")
    return merged


def clamp01(value: Any) -> float:
    try:
        numeric = float(value)
    except (TypeError, ValueError):
        numeric = 0.0
    return max(0.0, min(1.0, numeric))


def normalize_overlay_label(value: str) -> str:
    return clean_whitespace(re.split(r"[\(（]", str(value or ""), 1)[0])


def normalize_arrow_point(value: Any) -> list[float] | None:
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        return None
    return [clamp01(value[0]), clamp01(value[1])]


def entry_has_meaningful_arrow(entry: dict[str, Any], min_distance: float = TRAVEL_ARROW_MIN_DISTANCE) -> bool:
    arrow_from = normalize_arrow_point(entry.get("arrow_from"))
    arrow_to = normalize_arrow_point(entry.get("arrow_to"))
    if not arrow_from or not arrow_to:
        return False
    return math.hypot(arrow_to[0] - arrow_from[0], arrow_to[1] - arrow_from[1]) >= min_distance


def strip_layout_arrows(layout: dict[str, Any]) -> dict[str, Any]:
    updated = dict(layout or {})
    entries: list[dict[str, Any]] = []
    for entry in updated.get("entries", []) or []:
        if not isinstance(entry, dict):
            continue
        cleaned = dict(entry)
        cleaned.pop("arrow_from", None)
        cleaned.pop("arrow_to", None)
        entries.append(cleaned)
    updated["entries"] = entries
    return updated


def snapshot_layout_entries(layout: dict[str, Any]) -> dict[str, dict[str, Any]]:
    snapshot: dict[str, dict[str, Any]] = {}
    for entry in layout.get("entries", []) or []:
        if not isinstance(entry, dict):
            continue
        label = normalize_overlay_label(entry.get("label", ""))
        if not label:
            continue
        snapshot[label] = {
            "x": clamp01(entry.get("x", 0.5)),
            "y": clamp01(entry.get("y", 0.5)),
            "w": float(entry.get("w", 0.1) or 0.1),
            "h": float(entry.get("h", 0.22) or 0.22),
            "layer": clean_field_text(entry.get("layer", "")),
            "side": clean_field_text(entry.get("side", "")),
            "posture": clean_field_text(entry.get("posture", "")),
            "relative_to": clean_field_text(entry.get("relative_to", "")),
        }
    return snapshot


def safe_filename(value: str) -> str:
    cleaned = SAFE_FILENAME_PATTERN.sub("_", str(value or "")).strip("._ ")
    return cleaned or "scene"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def read_docx_text(path: Path) -> str:
    with ZipFile(path) as archive:
        data = archive.read("word/document.xml")
    root = ET.fromstring(data)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    lines: list[str] = []
    for paragraph in root.findall(".//w:p", ns):
        texts = [node.text or "" for node in paragraph.findall(".//w:t", ns)]
        text = "".join(texts).strip()
        if text:
            lines.append(text)
    return "\n".join(lines)


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        return read_docx_text(path)
    return path.read_text(encoding="utf-8")


def parse_segment_selector(raw: str | None) -> set[int]:
    if not raw:
        return set()
    result: set[int] = set()
    for part in re.split(r"[,\s]+", raw.strip()):
        if not part:
            continue
        if "-" in part:
            start_text, end_text = part.split("-", 1)
            start = int(start_text)
            end = int(end_text)
            if end < start:
                start, end = end, start
            result.update(range(start, end + 1))
        else:
            result.add(int(part))
    return result


def filter_segments(segments: list[dict[str, Any]], selected_indexes: set[int]) -> list[dict[str, Any]]:
    if not selected_indexes:
        return segments
    return [segment for segment in segments if segment["index"] in selected_indexes]


def compose_segment_text(segments: list[dict[str, Any]]) -> str:
    blocks: list[str] = []
    for segment in segments:
        blocks.append(segment["header"])
        if segment.get("raw_text"):
            blocks.append(segment["raw_text"])
    return "\n\n".join(blocks).strip()


def normalize_llm_segments(payload: dict[str, Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    raw_segments = payload.get("segments", [])
    if not isinstance(raw_segments, list):
        return result
    for fallback_index, item in enumerate(raw_segments, start=1):
        if not isinstance(item, dict):
            continue
        index = int(item.get("index") or fallback_index)
        title = clean_field_text(item.get("title", "")) or f"第{index}段"
        duration = int(item.get("duration_seconds") or 15)
        text = str(item.get("raw_text") or item.get("text") or "").strip()
        if not text:
            continue
        header = clean_field_text(item.get("header", "")) or f"第{index}段 {title}"
        result.append(
            {
                "index": index,
                "title": title,
                "duration_seconds": duration,
                "header": header,
                "lines": [line.strip() for line in text.splitlines() if line.strip()],
                "shots": [],
                "props": clean_field_text(item.get("props", "")),
                "raw_text": text,
            }
        )
    return result


def parse_seed_sections(path: Path | None) -> dict[str, dict[str, str]]:
    if not path or not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    sections: dict[str, dict[str, str]] = {}
    current_name = ""
    body: list[str] = []
    for line in text.splitlines():
        if line.startswith("# "):
            if current_name:
                sections[current_name] = {"body": "\n".join(body).strip()}
            current_name = line[2:].strip()
            body = []
        else:
            body.append(line)
    if current_name:
        sections[current_name] = {"body": "\n".join(body).strip()}
    for name, info in sections.items():
        content = info["body"]
        if "角色设计图" in content:
            info["kind"] = "character"
        elif "场景" in content or "空间" in content or "地窖" in name:
            info["kind"] = "scene"
        else:
            info["kind"] = "unknown"
    return sections


def chunk_segments(segments: list[dict[str, Any]], chunk_size: int) -> list[list[dict[str, Any]]]:
    return [segments[index:index + chunk_size] for index in range(0, len(segments), chunk_size)]


def merge_structure_batches(structures: list[dict[str, Any]]) -> dict[str, Any]:
    merged_characters: dict[str, dict[str, Any]] = {}
    merged_scenes: dict[str, dict[str, Any]] = {}
    merged_segments: list[dict[str, Any]] = []
    for structure in structures:
        for character in structure.get("characters", []):
            if not isinstance(character, dict):
                continue
            name = clean_field_text(character.get("name", ""))
            if not name:
                continue
            current = merged_characters.get(name, {})
            merged_characters[name] = {**current, **character, "name": name}
        for scene in structure.get("scenes", []):
            if not isinstance(scene, dict):
                continue
            name = clean_field_text(scene.get("name", ""))
            if not name:
                continue
            current = merged_scenes.get(name, {"name": name, "segments": [], "characters": []})
            current["description"] = clean_field_text(current.get("description", "")) or clean_field_text(scene.get("description", ""))
            current["anchor_type"] = clean_field_text(current.get("anchor_type", "")) or clean_field_text(scene.get("anchor_type", ""))
            current["semantic_family"] = clean_field_text(current.get("semantic_family", "")) or clean_field_text(scene.get("semantic_family", ""))
            current["segments"] = sorted(set(list(current.get("segments", [])) + list(scene.get("segments", []))))
            current["characters"] = sorted(set(list(current.get("characters", [])) + list(scene.get("characters", []))))
            if scene.get("layout") and not current.get("layout"):
                current["layout"] = scene.get("layout", {})
            merged_scenes[name] = current
        for segment in structure.get("segments", []):
            if isinstance(segment, dict):
                merged_segments.append(segment)
    merged_segments.sort(key=lambda item: int(item.get("index", 0) or 0))
    return {
        "characters": list(merged_characters.values()),
        "scenes": list(merged_scenes.values()),
        "segments": merged_segments,
    }


def _trim_middle(text: str, max_chars: int = 2400) -> str:
    normalized = clean_whitespace(text)
    if len(normalized) <= max_chars:
        return normalized
    head = max_chars // 2
    tail = max_chars - head - 7
    return normalized[:head] + "\n...\n" + normalized[-tail:]


def get_kb_retriever() -> HybridPromptKnowledgeRetriever:
    global _KB_RETRIEVER
    if _KB_RETRIEVER is None:
        _KB_RETRIEVER = HybridPromptKnowledgeRetriever(kb_dir=_KB_DIR)
    return _KB_RETRIEVER


def configure_kb_retriever(kb_dir: Path | None) -> None:
    global _KB_RETRIEVER, _KB_DIR
    resolved = Path(kb_dir or DEFAULT_KB_DIR)
    if not resolved.exists():
        raise ValueError(f"知识库目录不存在: {resolved}")
    if resolved != _KB_DIR:
        _KB_DIR = resolved
        _KB_RETRIEVER = None


def _summarize_kb_scene_analysis(analysis: dict[str, Any]) -> dict[str, list[str]]:
    compact: dict[str, list[str]] = {}
    for key in [
        "active_domains",
        "semantic_terms",
        "spatial_constraints",
        "lighting_constraints",
        "continuity_constraints",
        "physical_state_constraints",
        "visual_goals",
        "negative_constraints",
    ]:
        value = analysis.get(key, [])
        if isinstance(value, list):
            compact[key] = [clean_whitespace(item) for item in value[:6] if clean_whitespace(item)]
    return compact


def _compact_kb_hit(hit: dict[str, Any]) -> dict[str, Any]:
    return {
        "rank": int(hit.get("rank", 0) or 0),
        "title": clean_whitespace(hit.get("title", "")),
        "domain": clean_whitespace(hit.get("domain", "")),
        "subdomain": clean_whitespace(hit.get("subdomain", "")),
        "matched_terms": [clean_whitespace(item) for item in (hit.get("matched_terms", []) or [])[:8] if clean_whitespace(item)],
        "reasons": [clean_whitespace(item) for item in (hit.get("reasons", []) or [])[:4] if clean_whitespace(item)],
    }


def _build_scene_kb_query(scene: dict[str, Any], scene_segments: list[dict[str, Any]]) -> str:
    parts = [
        clean_whitespace(scene.get("name", "")),
        clean_whitespace(scene.get("anchor_type", "")),
        " ".join(clean_whitespace(name) for name in scene.get("characters", []) if clean_whitespace(name)),
        " ".join(
            clean_whitespace(text)
            for segment in scene_segments
            for text in [
                segment.get("absolute_subject", ""),
                segment.get("core_action", ""),
                segment.get("background_boundary", ""),
                segment.get("space_anchor", ""),
                segment.get("camera_rule", ""),
                " ".join(segment.get("timeline", []) or []),
            ]
            if clean_whitespace(text)
        ),
    ]
    return clean_whitespace(" ".join(part for part in parts if part))


def _build_segment_kb_query(segment: dict[str, Any]) -> str:
    parts = [
        clean_whitespace(segment.get("scene_name", "")),
        " ".join(clean_whitespace(name) for name in segment.get("present_characters", []) if clean_whitespace(name)),
        clean_whitespace(segment.get("absolute_subject", "")),
        clean_whitespace(segment.get("core_action", "")),
        clean_whitespace(segment.get("background_boundary", "")),
        clean_whitespace(segment.get("space_anchor", "")),
        clean_whitespace(segment.get("camera_rule", "")),
        clean_whitespace(segment.get("continuity_lock", "")),
        clean_whitespace(segment.get("forbidden_changes", "")),
        " ".join(clean_whitespace(line) for line in segment.get("timeline", []) if clean_whitespace(line)),
        clean_whitespace(segment.get("raw_text", "")),
    ]
    return clean_whitespace(" ".join(part for part in parts if part))


def _build_character_kb_query(character: dict[str, Any], structure: dict[str, Any]) -> str:
    name = clean_whitespace(character.get("name", ""))
    related_segments = [
        segment for segment in structure.get("segments", [])
        if isinstance(segment, dict) and name and name in (segment.get("present_characters", []) or [])
    ]
    related_scenes = [
        scene for scene in structure.get("scenes", [])
        if isinstance(scene, dict) and name and name in (scene.get("characters", []) or [])
    ]
    parts = [
        name,
        clean_whitespace(character.get("description", "")),
        clean_whitespace(character.get("script_importance", "")),
        " ".join(clean_whitespace(scene.get("name", "")) for scene in related_scenes if clean_whitespace(scene.get("name", ""))),
        " ".join(
            clean_whitespace(text)
            for segment in related_segments
            for text in [
                segment.get("absolute_subject", ""),
                segment.get("core_action", ""),
                segment.get("background_boundary", ""),
                segment.get("space_anchor", ""),
                segment.get("camera_rule", ""),
                " ".join(segment.get("timeline", []) or []),
                segment.get("raw_text", ""),
            ]
            if clean_whitespace(text)
        ),
    ]
    return clean_whitespace(" ".join(part for part in parts if part))


def _retrieve_kb_support(query: str, top_k: int) -> dict[str, Any]:
    if not clean_whitespace(query):
        return {"query": "", "card_titles": [], "context_pack": "", "scene_analysis": {}, "retrieved": []}
    retriever = get_kb_retriever()
    result = retriever.retrieve(query=query, top_k=max(top_k * 2, top_k))
    retrieved = result.get("retrieved", [])
    filtered_hits = filter_retrieved_cards(query, retrieved if isinstance(retrieved, list) else [], top_k=max(1, top_k))
    profile = result.get("query_profile", {})
    scene_analysis = profile.get("scene_analysis", {}) if isinstance(profile, dict) else {}
    return {
        "query": query,
        "card_titles": [clean_whitespace(item.get("title", "")) for item in filtered_hits[:top_k] if clean_whitespace(item.get("title", ""))],
        "context_pack": _trim_middle(str(result.get("context_pack", "")), max_chars=2200),
        "scene_analysis": _summarize_kb_scene_analysis(scene_analysis if isinstance(scene_analysis, dict) else {}),
        "retrieved": [_compact_kb_hit(item) for item in filtered_hits[:top_k] if isinstance(item, dict)],
    }


def _build_kb_guidance_text(kb: dict[str, Any]) -> str:
    bits: list[str] = []
    for title in kb.get("card_titles", [])[:8]:
        if clean_whitespace(title):
            bits.append(f"知识卡：{clean_whitespace(title)}")
    analysis = kb.get("scene_analysis", {})
    if isinstance(analysis, dict):
        for key in ["spatial_constraints", "lighting_constraints", "continuity_constraints", "physical_state_constraints", "visual_goals", "negative_constraints"]:
            values = analysis.get(key, [])
            if isinstance(values, list):
                bits.extend(clean_whitespace(item) for item in values[:3] if clean_whitespace(item))
    return "；".join(dict.fromkeys(bits))


def _build_character_kb_guidance_text(kb: dict[str, Any]) -> str:
    bits: list[str] = []
    for title in kb.get("card_titles", [])[:8]:
        if clean_whitespace(title):
            bits.append(f"知识卡：{clean_whitespace(title)}")
    analysis = kb.get("scene_analysis", {})
    if isinstance(analysis, dict):
        for key in ["visual_goals", "physical_state_constraints", "negative_constraints", "semantic_terms"]:
            values = analysis.get(key, [])
            if isinstance(values, list):
                bits.extend(clean_whitespace(item) for item in values[:4] if clean_whitespace(item))
    context_pack = _trim_middle(str(kb.get("context_pack", "")), max_chars=320)
    if context_pack:
        bits.append(context_pack)
    return "；".join(dict.fromkeys(bits))


def enrich_structure_with_kb(structure: dict[str, Any], top_k: int = 24) -> dict[str, Any]:
    character_kb_records: list[dict[str, Any]] = []
    for character in structure.get("characters", []):
        if not isinstance(character, dict):
            continue
        kb = _retrieve_kb_support(_build_character_kb_query(character, structure), top_k=max(8, top_k))
        character["kb_context"] = kb
        character["kb_guidance"] = _build_character_kb_guidance_text(kb)
        character_kb_records.append({"name": clean_whitespace(character.get("name", "")), **kb})

    scene_to_segments: dict[str, list[dict[str, Any]]] = {}
    for segment in structure.get("segments", []):
        if isinstance(segment, dict):
            scene_to_segments.setdefault(clean_whitespace(segment.get("scene_name", "")), []).append(segment)

    scene_kb_records: list[dict[str, Any]] = []
    for scene in structure.get("scenes", []):
        if not isinstance(scene, dict):
            continue
        scene_name = clean_whitespace(scene.get("name", ""))
        kb = _retrieve_kb_support(_build_scene_kb_query(scene, scene_to_segments.get(scene_name, [])), top_k=max(8, top_k))
        scene["kb_context"] = kb
        scene["kb_guidance"] = _build_kb_guidance_text(kb)
        scene_kb_records.append({"scene_name": scene_name, **kb})

    segment_kb_records: list[dict[str, Any]] = []
    for segment in structure.get("segments", []):
        if not isinstance(segment, dict):
            continue
        kb = _retrieve_kb_support(_build_segment_kb_query(segment), top_k=max(8, top_k))
        segment["kb_context"] = kb
        segment["kb_guidance"] = _build_kb_guidance_text(kb)
        segment_kb_records.append({"index": int(segment.get("index", 0) or 0), "scene_name": clean_whitespace(segment.get("scene_name", "")), **kb})

    structure["kb_character_retrieval"] = character_kb_records
    structure["kb_scene_retrieval"] = scene_kb_records
    structure["kb_segment_retrieval"] = segment_kb_records
    return structure


def seed_digest(seed_sections: dict[str, dict[str, str]], *, kind: str | None = None, limit: int = 8000) -> str:
    lines: list[str] = []
    for name, info in seed_sections.items():
        if kind and info.get("kind") != kind:
            continue
        body = clean_whitespace(info.get("body", ""))
        lines.append(f"## {name}\n{body[:700]}")
    return "\n\n".join(lines)[:limit]


def kb_scene_digest(structure: dict[str, Any], limit: int = 5000) -> str:
    blocks: list[str] = []
    for scene in structure.get("scenes", []):
        kb = scene.get("kb_context", {}) if isinstance(scene, dict) else {}
        if not isinstance(kb, dict):
            continue
        blocks.append(
            "\n".join(
                [
                    f"[Scene] {clean_whitespace(scene.get('name', ''))}",
                    f"query: {clean_whitespace(kb.get('query', ''))}",
                    f"cards: {' / '.join(kb.get('card_titles', [])[:8])}",
                    f"guidance: {clean_whitespace(scene.get('kb_guidance', ''))}",
                    f"context: {_trim_middle(str(kb.get('context_pack', '')), max_chars=600)}",
                ]
            )
        )
    text = "\n\n".join(blocks).strip()
    return text[:limit] + ("\n..." if len(text) > limit else "")


def kb_segment_digest(structure: dict[str, Any], limit: int = 7000) -> str:
    blocks: list[str] = []
    for segment in structure.get("segments", []):
        kb = segment.get("kb_context", {}) if isinstance(segment, dict) else {}
        if not isinstance(kb, dict):
            continue
        blocks.append(
            "\n".join(
                [
                    f"[Segment] {int(segment.get('index', 0) or 0)} {clean_whitespace(segment.get('scene_name', ''))}",
                    f"query: {clean_whitespace(kb.get('query', ''))}",
                    f"cards: {' / '.join(kb.get('card_titles', [])[:8])}",
                    f"guidance: {clean_whitespace(segment.get('kb_guidance', ''))}",
                    f"context: {_trim_middle(str(kb.get('context_pack', '')), max_chars=700)}",
                ]
            )
        )
    text = "\n\n".join(blocks).strip()
    return text[:limit] + ("\n..." if len(text) > limit else "")


def kb_character_digest(structure: dict[str, Any], limit: int = 5000) -> str:
    blocks: list[str] = []
    for character in structure.get("characters", []):
        kb = character.get("kb_context", {}) if isinstance(character, dict) else {}
        if not isinstance(kb, dict):
            continue
        blocks.append(
            "\n".join(
                [
                    f"[Character] {clean_whitespace(character.get('name', ''))}",
                    f"query: {clean_whitespace(kb.get('query', ''))}",
                    f"cards: {' / '.join(kb.get('card_titles', [])[:8])}",
                    f"guidance: {clean_whitespace(character.get('kb_guidance', ''))}",
                    f"context: {_trim_middle(str(kb.get('context_pack', '')), max_chars=600)}",
                ]
            )
        )
    text = "\n\n".join(blocks).strip()
    return text[:limit] + ("\n..." if len(text) > limit else "")


def expand_character_prompt(name: str, description: str) -> str:
    if description:
        return description
    return "".join(
        [
            CHARACTER_LAYOUT,
            f"{name}，根据剧本抽取得到的角色，请补足年代、身份、服装、年龄、体态和面部状态。",
            CHARACTER_REALISM,
            CHARACTER_STRUCTURE,
            CHARACTER_LIGHTING,
            CHARACTER_NEGATIVE,
        ]
    )


def build_character_image_prompt(character: dict[str, Any]) -> str:
    prompt = clean_field_text(character.get("image_prompt", ""))
    if prompt:
        return prompt
    description = clean_field_text(character.get("description", ""))
    continuity = "；".join(clean_field_text(item) for item in (character.get("continuity_features", []) or []) if clean_field_text(item))
    negative = "；".join(clean_field_text(item) for item in (character.get("negative_constraints", []) or []) if clean_field_text(item))
    base = expand_character_prompt(clean_field_text(character.get("name", "")), description)
    suffix = " ".join(item for item in [continuity, negative] if item)
    return clean_whitespace(f"{base} {suffix}")


def get_effective_present_characters(base: dict[str, Any], scene: dict[str, Any]) -> list[str]:
    characters = [name for name in base.get("present_characters", []) if clean_field_text(name)]
    if scene.get("anchor_type") == "cellar_interrogation":
        victim = next((name for name in scene.get("characters", []) if "叛徒" in name or "审讯" in name or "被绑" in name), "")
        if victim and victim not in characters:
            characters.append(victim)
    return list(dict.fromkeys(characters))


def _clean_ref_value(value: Any) -> str:
    return str(value or "").strip()


def _compose_seedance_ref_detail(ref_label: str, asset_path: str) -> str:
    parts: list[str] = []
    if ref_label:
        parts.append(f"引用={ref_label}")
    if asset_path and asset_path != ref_label:
        parts.append(f"文件={asset_path}")
    return "；".join(parts)


def _lookup_segment_blocking_ref(manifest: dict[str, Any], segment_index: int) -> str:
    mapping = manifest.get("segment_blocking_refs", {})
    if not isinstance(mapping, dict):
        return ""
    return _clean_ref_value(mapping.get(str(segment_index)) or mapping.get(segment_index) or "")


def build_seedance_reference_bundle(segment: dict[str, Any], scene: dict[str, Any], manifest: dict[str, Any]) -> dict[str, Any]:
    character_refs = manifest.get("character_refs", {}) if isinstance(manifest.get("character_refs", {}), dict) else {}
    character_image_paths = manifest.get("character_image_paths", {}) if isinstance(manifest.get("character_image_paths", {}), dict) else {}
    scene_refs = manifest.get("scene_refs", {}) if isinstance(manifest.get("scene_refs", {}), dict) else {}
    scene_image_paths = manifest.get("scene_image_paths", {}) if isinstance(manifest.get("scene_image_paths", {}), dict) else {}
    blocking_refs = manifest.get("blocking_refs", {}) if isinstance(manifest.get("blocking_refs", {}), dict) else {}
    scene_name = clean_field_text(scene.get("name", "")) or clean_field_text(segment.get("scene_name", ""))
    segment_index = int(segment.get("index", 0) or 0)
    effective_characters = get_effective_present_characters(segment, scene)

    character_entries: list[dict[str, str]] = []
    for name in effective_characters:
        ref_label = _clean_ref_value(character_refs.get(name, ""))
        asset_path = _clean_ref_value(character_image_paths.get(name, ""))
        detail = _compose_seedance_ref_detail(ref_label, asset_path)
        character_entries.append(
            {
                "name": name,
                "ref_label": ref_label,
                "asset_path": asset_path,
                "detail": detail,
            }
        )

    scene_ref_label = _clean_ref_value(scene_refs.get(scene_name, ""))
    scene_asset_path = _clean_ref_value(scene_image_paths.get(scene_name, ""))
    scene_entry = {
        "name": scene_name,
        "ref_label": scene_ref_label,
        "asset_path": scene_asset_path,
        "detail": _compose_seedance_ref_detail(scene_ref_label, scene_asset_path),
    }

    blocking_ref_label = _lookup_segment_blocking_ref(manifest, segment_index)
    blocking_asset_path = blocking_ref_label
    if not blocking_ref_label and scene_name:
        fallback_scene_ref = _clean_ref_value(blocking_refs.get(scene_name, ""))
        blocking_ref_label = fallback_scene_ref
        blocking_asset_path = fallback_scene_ref
    blocking_entry = {
        "name": f"第{segment_index}段站位图" if segment_index else f"{scene_name}站位图",
        "ref_label": blocking_ref_label,
        "asset_path": blocking_asset_path,
        "detail": _compose_seedance_ref_detail(blocking_ref_label, blocking_asset_path),
    }
    return {
        "segment_index": segment_index,
        "scene_name": scene_name,
        "characters": character_entries,
        "scene": scene_entry,
        "blocking": blocking_entry,
    }


def build_seedance_segment_reference_plan(structure: dict[str, Any], manifest: dict[str, Any]) -> list[dict[str, Any]]:
    scenes_by_name = {
        clean_field_text(scene.get("name", "")): scene
        for scene in structure.get("scenes", [])
        if isinstance(scene, dict) and clean_field_text(scene.get("name", ""))
    }
    plan: list[dict[str, Any]] = []
    for segment in sorted(structure.get("segments", []), key=lambda item: int(item.get("index", 0) or 0)):
        if not isinstance(segment, dict):
            continue
        scene_name = clean_field_text(segment.get("scene_name", ""))
        scene = scenes_by_name.get(scene_name, {})
        plan.append(build_seedance_reference_bundle(segment, scene if isinstance(scene, dict) else {}, manifest))
    return plan


def build_seedance_reference_materials(segment: dict[str, Any], scene: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    reference_bundle = build_seedance_reference_bundle(segment, scene, manifest)
    materials: list[str] = []
    for item in reference_bundle.get("characters", []):
        detail = clean_field_text(item.get("detail", ""))
        materials.append(f"{item.get('name', '')}人物参考图（{detail}）" if detail else f"{item.get('name', '')}人物参考图")
    scene_entry = reference_bundle.get("scene", {})
    scene_name = clean_field_text(scene_entry.get("name", ""))
    scene_detail = clean_field_text(scene_entry.get("detail", ""))
    if scene_name:
        materials.append(f"{scene_name}场景参考图（{scene_detail}）" if scene_detail else f"{scene_name}场景参考图")
    blocking_entry = reference_bundle.get("blocking", {})
    blocking_name = clean_field_text(blocking_entry.get("name", ""))
    blocking_detail = clean_field_text(blocking_entry.get("detail", ""))
    if blocking_name:
        materials.append(f"{blocking_name}（{blocking_detail}）" if blocking_detail else blocking_name)
    return materials


def build_seedance_markdown_from_compiled(compiled: dict[str, Any], structure: dict[str, Any], manifest: dict[str, Any]) -> str:
    structure_segment_map = {segment["index"]: segment for segment in structure["segments"]}
    character_refs = manifest.get("character_refs", {})
    scene_refs = manifest.get("scene_refs", {})
    parts = ["# Seedance2.0 剧本分镜提示词", ""]
    parts.append("以下每段都按 Seedance 可执行结构编写：参考素材职责 + 绝对主体 + 关键站位 + 动作走位 + 时间轴 + 连续性锁 + 禁止变化。对白若在原段中出现，优先保留原句，不改写成摘要。")
    parts.append("上传到 Seedance2.0 时，按每段下方的“人物参考图绑定 / 场景参考图绑定 / 站位图绑定”对应上传和引用，不要混用。")
    parts.append("")
    global_constraints = compiled.get("global_constraints", [])
    if global_constraints:
        parts.append("## 全局固定约束")
        parts.append("")
        for item in global_constraints:
            parts.append(f"- {item}")
        parts.append("")
    for segment in compiled.get("segments", []):
        base = structure_segment_map.get(segment["index"], {})
        scene_name = base.get("scene_name", "")
        scene = next((item for item in structure.get("scenes", []) if item.get("name") == scene_name), {})
        effective_characters = get_effective_present_characters(base, scene)
        reference_bundle = build_seedance_reference_bundle(base, scene, manifest)
        reference_materials = "，".join(build_seedance_reference_materials(base, scene, manifest))
        continuity_scene = f"【连续性场景】{scene_name}{scene_refs.get(scene_name, '')}" if scene_name else ""
        cast_labels = []
        for name in effective_characters:
            ref = character_refs.get(name, "")
            cast_labels.append(f"{name}{ref}" if ref else name)
        cast_binding = "【在场角色】" + " 、".join(cast_labels) if cast_labels else ""
        parts.append(f"## 第{segment['index']}段")
        parts.append("")
        parts.append(f"参考素材：{reference_materials.strip()}。")
        parts.append("")
        character_bindings = []
        for item in reference_bundle.get("characters", []):
            detail = clean_field_text(item.get("detail", ""))
            character_bindings.append(f"{item.get('name', '')} -> {detail}" if detail else f"{item.get('name', '')} -> 未提供具体引用")
        if character_bindings:
            parts.append("人物参考图绑定：")
            for item in character_bindings:
                parts.append(f"- {item}")
            parts.append("")
        scene_entry = reference_bundle.get("scene", {})
        if clean_field_text(scene_entry.get("name", "")):
            scene_binding = clean_field_text(scene_entry.get("detail", "")) or "未提供具体引用"
            parts.append(f"场景参考图绑定：{scene_entry.get('name', '')} -> {scene_binding}")
        blocking_entry = reference_bundle.get("blocking", {})
        if clean_field_text(blocking_entry.get("name", "")):
            blocking_binding = clean_field_text(blocking_entry.get("detail", "")) or "未提供具体引用"
            parts.append(f"站位图绑定：{blocking_entry.get('name', '')} -> {blocking_binding}")
        reference_usage = clean_whitespace(segment.get("reference_usage", ""))
        if reference_usage:
            parts.append(f"参考图使用规则：{reference_usage}")
        if character_bindings or clean_field_text(scene_entry.get("name", "")) or clean_field_text(blocking_entry.get("name", "")) or reference_usage:
            parts.append("")
        if continuity_scene:
            parts.append(continuity_scene)
        if cast_binding:
            parts.append(cast_binding)
        if continuity_scene or cast_binding:
            parts.append("")
        parts.append(f"绝对主体：{clean_whitespace(segment.get('absolute_subject', ''))}")
        parts.append(f"核心动作：{clean_whitespace(segment.get('core_action', ''))}")
        parts.append(f"背景客体边界：{clean_whitespace(segment.get('background_boundary', ''))}")
        parts.append(f"空间锚点：{clean_whitespace(segment.get('space_anchor', ''))}")
        blocking_points = clean_whitespace(segment.get("blocking_points", ""))
        if blocking_points:
            parts.append(f"站位落点：{blocking_points}")
        movement_rule = clean_whitespace(segment.get("movement_rule", ""))
        if movement_rule:
            parts.append(f"动作走位：{movement_rule}")
        parts.append(f"镜头：{clean_whitespace(segment.get('camera', ''))}")
        parts.append("时间轴：")
        for line in segment.get("timeline", []):
            parts.append(line.strip())
        parts.append(f"连续性锁：{clean_whitespace(segment.get('continuity_lock', ''))}")
        parts.append(f"禁止变化：{clean_whitespace(segment.get('forbidden_changes', ''))}")
        parts.append("")
    return "\n".join(parts).strip() + "\n"


def download_binary_file(url: str, output_path: Path, timeout: int = 300) -> None:
    if requests is None:
        raise RuntimeError("缺少 requests 依赖，无法下载生图结果。")
    last_error: Exception | None = None
    temp_path = output_path.with_suffix(output_path.suffix + ".part")
    for attempt in range(3):
        try:
            with requests.get(url, timeout=timeout, stream=True) as response:
                response.raise_for_status()
                with temp_path.open("wb") as handle:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        if chunk:
                            handle.write(chunk)
            temp_path.replace(output_path)
            return
        except Exception as exc:
            last_error = exc
            temp_path.unlink(missing_ok=True)
            if attempt + 1 >= 3:
                break
            time.sleep(4 * (attempt + 1))
    if last_error:
        raise last_error
    raise RuntimeError(f"下载文件失败：{url}")


def iter_image_items(payload: dict[str, Any]) -> list[dict[str, Any]]:
    data = payload.get("data", {})
    if isinstance(data, dict):
        nested = data.get("data", [])
        if isinstance(nested, list):
            return [item for item in nested if isinstance(item, dict)]
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    return []


def extract_image_url(payload: dict[str, Any]) -> str:
    for item in iter_image_items(payload):
        for key in ("url", "image_url", "oss_url"):
            value = item.get(key)
            if isinstance(value, str) and value.startswith(("http://", "https://")):
                return value
    return ""


def extract_image_b64(payload: dict[str, Any]) -> str:
    for item in iter_image_items(payload):
        value = item.get("b64_json") or item.get("b64")
        if isinstance(value, str) and value:
            return value
    return ""


def save_generated_image(payload: dict[str, Any], output_path: Path, timeout: int = 300) -> str:
    image_url = extract_image_url(payload)
    if image_url:
        download_binary_file(image_url, output_path, timeout=timeout)
        return image_url
    b64_value = extract_image_b64(payload)
    if b64_value:
        output_path.write_bytes(base64.b64decode(b64_value))
        return ""
    raise RuntimeError("生图接口返回中未找到可保存的图片 URL 或 base64 数据")


def post_json_with_retries(
    *,
    url: str,
    payload: dict[str, Any],
    headers: dict[str, str] | None = None,
    timeout: int = 300,
    retries: int = 3,
    retry_delay_sec: int = 6,
) -> dict[str, Any]:
    if requests is None:
        raise RuntimeError("缺少 requests 依赖，无法执行网络请求式生图。")
    last_error: Exception | None = None
    request_headers = {"Content-Type": "application/json", **(headers or {})}
    for attempt in range(retries + 1):
        try:
            response = requests.post(url, headers=request_headers, json=payload, timeout=timeout)
            response.raise_for_status()
            try:
                return response.json()
            except Exception as exc:
                body = response.text[:1000]
                raise RuntimeError(
                    f"POST {url} returned non-JSON response: status={response.status_code}, body={body}"
                ) from exc
        except Exception as exc:  # pragma: no cover
            last_error = exc
            if attempt >= retries:
                break
            time.sleep(retry_delay_sec)
    if last_error:
        raise last_error
    raise RuntimeError(f"POST {url} failed without error detail")


def render_blocking_overlay(
    scene_name: str,
    scene_image: Path,
    layout: dict[str, Any],
    allowed_labels: set[str] | None,
    output_path: Path,
) -> None:
    image = Image.open(scene_image).convert("RGBA")
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    width, height = image.size
    font = None
    for candidate in [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]:
        if Path(candidate).exists():
            font = ImageFont.truetype(candidate, 28)
            break
    if font is None:
        font = ImageFont.load_default()
    normalized_allowed = {normalize_overlay_label(label) for label in allowed_labels} if allowed_labels else None
    for entry in layout.get("entries", []) or []:
        if not isinstance(entry, dict):
            continue
        entry_label = entry.get("label", "")
        if normalized_allowed is not None and normalize_overlay_label(entry_label) not in normalized_allowed:
            continue
        arrow_from = normalize_arrow_point(entry.get("arrow_from"))
        arrow_to = normalize_arrow_point(entry.get("arrow_to"))
        if arrow_from and arrow_to:
            start_x = arrow_from[0] * width
            start_y = arrow_from[1] * height
            end_x = arrow_to[0] * width
            end_y = arrow_to[1] * height
            if math.hypot(end_x - start_x, end_y - start_y) >= 18:
                draw.line((start_x, start_y, end_x, end_y), fill=(255, 255, 255, 215), width=4)
                draw.ellipse((start_x - 5, start_y - 5, start_x + 5, start_y + 5), fill=(255, 255, 255, 210))
                dx = end_x - start_x
                dy = end_y - start_y
                length = max(math.hypot(dx, dy), 1.0)
                ux = dx / length
                uy = dy / length
                px = -uy
                py = ux
                draw.polygon(
                    [
                        (end_x, end_y),
                        (end_x - ux * 18 + px * 7, end_y - uy * 18 + py * 7),
                        (end_x - ux * 18 - px * 7, end_y - uy * 18 - py * 7),
                    ],
                    fill=(255, 255, 255, 220),
                )
        x = clamp01(entry.get("x", 0.5)) * width
        y = clamp01(entry.get("y", 0.5)) * height
        w = float(entry.get("w", 0.1) or 0.1) * width
        h = float(entry.get("h", 0.22) or 0.22) * height
        left = x - w / 2
        top = y - h / 2
        right = x + w / 2
        bottom = y + h / 2
        draw.rectangle((left, top, right, bottom), outline=(255, 255, 255, 235), width=3)
        stance_y = min(height - 6, bottom + 8)
        draw.line((x - 16, stance_y, x + 16, stance_y), fill=(255, 255, 255, 220), width=3)
        side = entry.get("side", "center")
        text_box_probe = draw.textbbox((0, 0), entry_label, font=font)
        text_w = text_box_probe[2] - text_box_probe[0]
        text_h = text_box_probe[3] - text_box_probe[1]
        if side == "left":
            text_left = max(12, left - text_w - 18)
        elif side == "right":
            text_left = min(width - text_w - 18, right + 12)
        else:
            text_left = min(max(12, x - text_w / 2), width - text_w - 18)
        text_top = max(12, top - text_h - 18)
        text_box = draw.textbbox((text_left, text_top), entry_label, font=font)
        draw.rectangle((text_box[0] - 8, text_box[1] - 6, text_box[2] + 8, text_box[3] + 6), fill=(0, 0, 0, 150))
        draw.text((text_left, text_top), entry_label, fill=(255, 255, 255, 255), font=font)
    Image.alpha_composite(image, overlay).save(output_path)


def _scene_layout_by_name(bundle: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        clean_field_text(scene.get("name", "")): scene.get("layout", {})
        for scene in bundle.get("scenes", [])
        if isinstance(scene, dict) and clean_field_text(scene.get("name", ""))
    }


def _cleanup_overlay_outputs(output_dir: Path, stem: str) -> None:
    patterns = [
        f"{stem}_*_blocking_overlay.png",
        f"{stem}_segment_*_blocking_overlay.png",
        f"{stem}_blocking_*.png",
        f"{stem}_blocking_assets.json",
        f"{stem}_segment_blocking_image_map.json",
    ]
    for pattern in patterns:
        for path in output_dir.glob(pattern):
            if path.is_file():
                path.unlink()


def _filter_layout_for_labels(layout: dict[str, Any], allowed_labels: set[str] | None) -> dict[str, Any]:
    normalized_allowed = {normalize_overlay_label(label) for label in (allowed_labels or set())}
    entries: list[dict[str, Any]] = []
    for entry in layout.get("entries", []) or []:
        if not isinstance(entry, dict):
            continue
        label = normalize_overlay_label(entry.get("label", ""))
        if normalized_allowed and label not in normalized_allowed:
            continue
        cleaned = dict(entry)
        if not entry_has_meaningful_arrow(cleaned):
            cleaned.pop("arrow_from", None)
            cleaned.pop("arrow_to", None)
        entries.append(cleaned)
    return {
        "camera": dict(layout.get("camera", {}) if isinstance(layout.get("camera", {}), dict) else {"x": 0.50, "y": 0.86}),
        "notes": list(layout.get("notes", []) or []),
        "entries": entries,
    }


def _layout_fingerprint(scene_key: str, scene_image_path: str, allowed_labels: set[str] | None, layout: dict[str, Any]) -> str:
    payload = {
        "scene_key": scene_key,
        "scene_image_path": scene_image_path,
        "allowed_labels": sorted(normalize_overlay_label(label) for label in (allowed_labels or set()) if normalize_overlay_label(label)),
        "layout": _filter_layout_for_labels(layout, allowed_labels),
    }
    return json.dumps(payload, ensure_ascii=False, sort_keys=True)


def render_overlays(
    bundle: dict[str, Any],
    manifest: dict[str, Any],
    output_dir: Path,
    stem: str,
    action_family_specs: list[dict[str, Any]] | None = None,
) -> list[str]:
    del action_family_specs
    outputs: list[str] = []
    _cleanup_overlay_outputs(output_dir, stem)
    scene_image_paths = manifest.get("scene_image_paths", {})
    scene_layouts = _scene_layout_by_name(bundle)

    unique_assets: list[dict[str, Any]] = []
    fingerprint_to_asset: dict[str, dict[str, Any]] = {}
    segment_map: list[dict[str, Any]] = []
    segment_blocking_refs = manifest.setdefault("segment_blocking_refs", {})
    scene_blocking_refs = manifest.setdefault("blocking_refs", {})
    for segment in sorted(bundle.get("segments", []), key=lambda item: int(item.get("index", 0) or 0)):
        if not isinstance(segment, dict):
            continue
        scene_name = clean_field_text(segment.get("scene_name", ""))
        scene_path = scene_image_paths.get(scene_name)
        if not scene_path:
            continue
        source = Path(scene_path)
        if not source.exists():
            continue
        allowed_labels = set(segment.get("present_characters", [])) if segment.get("present_characters") else None
        blocking_layout = segment.get("blocking_layout", {})
        if not isinstance(blocking_layout, dict) or not blocking_layout.get("entries"):
            blocking_layout = scene_layouts.get(scene_name, {})
        fingerprint = _layout_fingerprint(scene_name, str(source), allowed_labels, blocking_layout)
        asset = fingerprint_to_asset.get(fingerprint)
        if asset is None:
            asset_index = len(unique_assets) + 1
            output_path = output_dir / f"{stem}_blocking_{asset_index:03d}.png"
            render_blocking_overlay(scene_name, source, blocking_layout, allowed_labels, output_path)
            asset = {
                "blocking_asset_id": asset_index,
                "scene_name": scene_name,
                "scene_image": str(source),
                "output_path": str(output_path),
                "present_characters": sorted(segment.get("present_characters", []) or []),
                "segments": [int(segment.get("index", 0) or 0)],
            }
            fingerprint_to_asset[fingerprint] = asset
            unique_assets.append(asset)
            outputs.append(str(output_path))
        else:
            asset["segments"].append(int(segment.get("index", 0) or 0))
        segment_map.append(
            {
                "segment_index": int(segment.get("index", 0) or 0),
                "scene_name": scene_name,
                "blocking_asset_id": asset["blocking_asset_id"],
                "blocking_image": asset["output_path"],
                "scene_image": asset["scene_image"],
                "blocking_reuse_from": int(segment.get("blocking_reuse_from", 0) or 0),
            }
        )
        segment_blocking_refs[str(int(segment.get("index", 0) or 0))] = asset["output_path"]
        if scene_name and not _clean_ref_value(scene_blocking_refs.get(scene_name, "")):
            scene_blocking_refs[scene_name] = asset["output_path"]

    write_json(output_dir / f"{stem}_blocking_assets.json", {"assets": unique_assets})
    write_json(output_dir / f"{stem}_segment_blocking_image_map.json", {"segments": segment_map})
    return outputs


def load_manifest(path: Path | None) -> dict[str, Any]:
    if not path or not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def read_style_reference(path: Path | None) -> str:
    if not path or not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def write_stage_checkpoint(output_dir: Path, stem: str, stage: str, payload: dict[str, Any] | list[Any] | None = None) -> None:
    safe_stage = safe_filename(stage) or "stage"
    write_json(output_dir / f"{stem}_stage_status.json", {"stage": stage, "updated_at": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())})
    if payload is not None:
        write_json(output_dir / f"{stem}_{safe_stage}.json", payload)


def write_markdown_outputs(bundle: dict[str, Any], manifest: dict[str, Any], output_dir: Path, stem: str) -> None:
    characters_md = ["# 角色形象提示词\n"]
    for character in bundle.get("characters", []):
        characters_md.append(f"## {character['name']}\n")
        if clean_field_text(character.get("description", "")):
            characters_md.append("### 角色描述\n")
            characters_md.append(character["description"].strip() + "\n")
        if clean_field_text(character.get("identity_anchor", "")):
            characters_md.append("### 身份锚点\n")
            characters_md.append(character["identity_anchor"].strip() + "\n")
        continuity_features = [clean_field_text(item) for item in (character.get("continuity_features", []) or []) if clean_field_text(item)]
        if continuity_features:
            characters_md.append("### 连续性特征\n")
            for item in continuity_features:
                characters_md.append(f"- {item}")
            characters_md.append("")
        negative_constraints = [clean_field_text(item) for item in (character.get("negative_constraints", []) or []) if clean_field_text(item)]
        if negative_constraints:
            characters_md.append("### 负面约束\n")
            for item in negative_constraints:
                characters_md.append(f"- {item}")
            characters_md.append("")
        characters_md.append("### 角色图提示词\n")
        characters_md.append(build_character_image_prompt(character) + "\n")
    (output_dir / f"{stem}_characters.md").write_text("\n".join(characters_md), encoding="utf-8")

    scenes_md = ["# 场景与站位规格\n"]
    blocking_json = {"scenes": []}
    segment_blocking_json = {"segments": []}
    for scene in bundle.get("scenes", []):
        scenes_md.append(f"## {scene['name']}\n")
        scenes_md.append("### 无人物场景图提示\n")
        scenes_md.append(clean_whitespace(scene.get("description", "")) + "\n")
        scenes_md.append("### 站位图规格\n")
        scenes_md.append(f"- 场景类型：`{scene.get('anchor_type', 'unknown')}`")
        for note in scene.get("layout", {}).get("notes", []):
            scenes_md.append(f"- {note}")
        for entry in scene.get("layout", {}).get("entries", []):
            scenes_md.append(f"- {entry['label']}：中心点=({entry['x']:.2f}, {entry['y']:.2f})，框尺寸=({entry['w']:.2f}, {entry['h']:.2f})")
        scenes_md.append("")
        blocking_json["scenes"].append(
            {
                "name": scene["name"],
                "layout": strip_layout_arrows(scene.get("layout", {})),
                "scene_image": manifest.get("scene_image_paths", {}).get(scene["name"], ""),
            }
        )
    (output_dir / f"{stem}_scenes.md").write_text("\n".join(scenes_md), encoding="utf-8")
    write_json(output_dir / f"{stem}_blocking_specs.json", blocking_json)

    for segment in bundle.get("segments", []):
        segment_blocking_json["segments"].append(
            {
                "index": segment["index"],
                "scene_name": segment["scene_name"],
                "notes": segment.get("blocking_layout", {}).get("notes", []) or segment.get("blocking_notes", []),
                "layout": segment.get("blocking_layout", {}),
                "scene_image": manifest.get("scene_image_paths", {}).get(segment["scene_name"], ""),
            }
        )
    write_json(output_dir / f"{stem}_segment_blocking_specs.json", segment_blocking_json)

    if bundle.get("seedance_markdown"):
        (output_dir / f"{stem}_seedance2_storyboard.md").write_text(bundle["seedance_markdown"], encoding="utf-8")


def resolve_llm_config(args: argparse.Namespace) -> tuple[str, str, str, str]:
    provider = (
        args.llm_provider
        or os.environ.get("LLM_PROVIDER")
        or ("gemini_openai_compatible" if (os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_MODEL")) else "openai_compatible")
    )
    api_key = (
        args.api_key
        or os.environ.get("OPENAI_API_KEY")
        or os.environ.get("LLM_API_KEY")
        or os.environ.get("GEMINI_API_KEY")
        or ""
    )
    base_url = (
        args.base_url
        or os.environ.get("OPENAI_BASE_URL")
        or os.environ.get("LLM_BASE_URL")
        or os.environ.get("GEMINI_BASE_URL")
        or ""
    )
    model = (
        args.model
        or os.environ.get("OPENAI_MODEL")
        or os.environ.get("LLM_MODEL")
        or os.environ.get("GEMINI_MODEL")
        or ""
    )
    return provider, api_key, base_url, model


def resolve_vision_llm_config(args: argparse.Namespace) -> tuple[str, str, str, str]:
    provider = (
        getattr(args, "vision_llm_provider", None)
        or os.environ.get("VISION_LLM_PROVIDER")
        or os.environ.get("VISION_PROVIDER")
        or "openai_compatible"
    )
    api_key = (
        getattr(args, "vision_api_key", None)
        or os.environ.get("VISION_API_KEY")
        or os.environ.get("VISION_LLM_API_KEY")
        or ""
    )
    base_url = (
        getattr(args, "vision_base_url", None)
        or os.environ.get("VISION_BASE_URL")
        or os.environ.get("VISION_LLM_BASE_URL")
        or ""
    )
    model = (
        getattr(args, "vision_model", None)
        or os.environ.get("VISION_MODEL")
        or os.environ.get("VISION_LLM_MODEL")
        or ""
    )
    return provider, api_key, base_url, model
