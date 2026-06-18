from __future__ import annotations

import re
from typing import Any

from .compat import clean_field_text, clean_whitespace, clamp01

from .utils import clamp_box, normalize_point, uniq_strings


STRONG_LOCATION_TOKENS = (
    "地窖",
    "地下室",
    "审讯室",
    "牢房",
    "病房",
    "医院",
    "车厢",
    "船舱",
    "码头",
    "街口",
    "巷子",
    "院子",
    "厨房",
    "卧室",
    "客厅",
    "办公室",
    "仓库",
    "走廊",
    "楼道",
    "山洞",
    "树林",
    "天台",
)

LOCAL_ANCHOR_TOKENS = (
    "门",
    "门口",
    "门槛",
    "门框",
    "门缝",
    "桌",
    "桌案",
    "桌面",
    "桌角",
    "椅",
    "椅背",
    "椅位",
    "窗",
    "窗边",
    "墙",
    "墙角",
    "墙边",
    "油灯",
    "吊灯",
    "信纸",
    "铁椅",
    "地板",
    "木地板",
    "门内",
    "门外",
    "屋内",
    "室内",
)

COMMON_SCENE_SUFFIXES = (
    "一楼观众席侧面",
    "一楼观众席",
    "二楼包间",
    "内部营业区",
    "门前街道路段",
    "门前街道",
    "街道路段",
    "门前",
    "门口",
    "前厅",
    "大厅",
    "街道",
)

GENERIC_VENUE_PREFIXES = (
    "青楼",
    "酒楼",
    "饭店",
    "客栈",
    "茶馆",
    "银行",
    "医院",
    "学校",
    "警局",
    "戏院",
    "剧院",
    "店铺",
    "商铺",
    "宅院",
    "院子",
    "旅馆",
    "车站",
    "码头",
)

SCENE_TOKEN_STOPWORDS = {
    "场景",
    "空间",
    "镜头",
    "人物",
    "前景",
    "背景",
    "状态",
    "位置",
    "关系",
    "动作",
    "画面",
    "夜景",
    "内景",
    "外景",
    "二楼",
    "一楼",
    "门口",
    "门前",
    "包间",
    "大厅",
    "前厅",
    "街道",
    "观众席",
}


def _scene_text_blob(scene: dict[str, Any], segments_by_index: dict[int, dict[str, Any]]) -> str:
    parts = [clean_field_text(scene.get("name", "")), clean_field_text(scene.get("description", ""))]
    for index in scene.get("segments", []) or []:
        segment = segments_by_index.get(int(index))
        if not segment:
            continue
        parts.extend(
            [
                clean_field_text(segment.get("title", "")),
                clean_field_text(segment.get("space_anchor", "")),
                clean_field_text(segment.get("core_action", "")),
                clean_whitespace(str(segment.get("raw_text", "") or "")),
            ]
        )
    return "\n".join(part for part in parts if part)


def _extract_scene_tokens(text: str, candidates: tuple[str, ...]) -> set[str]:
    normalized = re.sub(r"\s+", "", text)
    return {token for token in candidates if token and token in normalized}


def _scene_suffix_key(name: str) -> str:
    normalized_name = clean_field_text(name)
    for suffix in COMMON_SCENE_SUFFIXES:
        if normalized_name.endswith(suffix):
            return suffix
    return ""


def _scene_prefix(name: str) -> str:
    normalized_name = clean_field_text(name)
    suffix = _scene_suffix_key(normalized_name)
    if suffix and normalized_name.endswith(suffix):
        return clean_field_text(normalized_name[: -len(suffix)])
    return normalized_name


def _is_generic_venue_prefix(prefix: str) -> bool:
    normalized_prefix = clean_field_text(prefix)
    return any(normalized_prefix == item or normalized_prefix.endswith(item) for item in GENERIC_VENUE_PREFIXES)


def _scene_descriptor_terms(scene: dict[str, Any], segments_by_index: dict[int, dict[str, Any]]) -> set[str]:
    text = "\n".join(
        part
        for part in [
            clean_field_text(scene.get("name", "")),
            clean_field_text(scene.get("description", "")),
            clean_field_text(scene.get("anchor_type", "")),
            clean_field_text(scene.get("semantic_family", "")),
            _scene_text_blob(scene, segments_by_index),
        ]
        if part
    )
    terms = {token for token in re.findall(r"[\u4e00-\u9fff]{2,6}", text) if token not in SCENE_TOKEN_STOPWORDS}
    prefix = _scene_prefix(clean_field_text(scene.get("name", "")))
    if prefix:
        terms.discard(prefix)
    return terms


def _should_merge_with_previous_scene(
    previous_scene: dict[str, Any],
    current_scene: dict[str, Any],
    segments_by_index: dict[int, dict[str, Any]],
) -> bool:
    previous_characters = set(previous_scene.get("characters", []) or [])
    current_characters = set(current_scene.get("characters", []) or [])
    if not previous_characters or not current_characters:
        return False
    if current_characters != previous_characters and not current_characters.issubset(previous_characters):
        return False

    previous_text = _scene_text_blob(previous_scene, segments_by_index)
    current_text = _scene_text_blob(current_scene, segments_by_index)
    previous_strong = _extract_scene_tokens(previous_text, STRONG_LOCATION_TOKENS)
    current_strong = _extract_scene_tokens(current_text, STRONG_LOCATION_TOKENS)
    if current_strong - previous_strong:
        return False

    previous_local = _extract_scene_tokens(previous_text, LOCAL_ANCHOR_TOKENS)
    current_local = _extract_scene_tokens(current_text, LOCAL_ANCHOR_TOKENS)
    if not current_local:
        return False

    return len(previous_local & current_local) >= 2


def _pick_more_specific_scene_name(name_a: str, name_b: str) -> str:
    prefix_a = _scene_prefix(name_a)
    prefix_b = _scene_prefix(name_b)
    a_generic = _is_generic_venue_prefix(prefix_a)
    b_generic = _is_generic_venue_prefix(prefix_b)
    if a_generic != b_generic:
        return name_b if a_generic else name_a
    return name_a if len(name_a) >= len(name_b) else name_b


def _should_merge_scene_alias(
    existing_scene: dict[str, Any],
    current_scene: dict[str, Any],
    segments_by_index: dict[int, dict[str, Any]],
) -> bool:
    existing_name = clean_field_text(existing_scene.get("name", ""))
    current_name = clean_field_text(current_scene.get("name", ""))
    if not existing_name or not current_name or existing_name == current_name:
        return False

    existing_suffix = _scene_suffix_key(existing_name)
    current_suffix = _scene_suffix_key(current_name)
    if not existing_suffix or existing_suffix != current_suffix:
        return False

    existing_chars = set(existing_scene.get("characters", []) or [])
    current_chars = set(current_scene.get("characters", []) or [])
    if existing_chars and current_chars and not (existing_chars & current_chars):
        return False

    term_overlap = _scene_descriptor_terms(existing_scene, segments_by_index) & _scene_descriptor_terms(current_scene, segments_by_index)
    generic_specific_pair = _is_generic_venue_prefix(_scene_prefix(existing_name)) != _is_generic_venue_prefix(_scene_prefix(current_name))
    if generic_specific_pair and term_overlap:
        return True
    return len(term_overlap) >= 2


def coalesce_physical_scenes_v2(structure: dict[str, Any]) -> dict[str, Any]:
    segments = sorted(
        [dict(segment) for segment in structure.get("segments", []) if isinstance(segment, dict)],
        key=lambda item: int(item.get("index", 0) or 0),
    )
    scenes = sorted(
        [dict(scene) for scene in structure.get("scenes", []) if isinstance(scene, dict)],
        key=lambda item: min(item.get("segments", []) or [999999]),
    )
    if not scenes or not segments:
        return structure

    segments_by_index = {int(segment.get("index", 0) or 0): segment for segment in segments}
    alias_map: dict[str, str] = {}
    merged_scenes: list[dict[str, Any]] = []

    for scene in scenes:
        scene_name = clean_field_text(scene.get("name", ""))
        if not scene_name:
            continue
        scene["name"] = scene_name
        scene["aliases"] = uniq_strings(list(scene.get("aliases", []) or []))
        previous_scene = merged_scenes[-1] if merged_scenes else None
        if previous_scene and _should_merge_with_previous_scene(previous_scene, scene, segments_by_index):
            alias_map[scene_name] = previous_scene["name"]
            previous_scene["segments"] = sorted(set(list(previous_scene.get("segments", [])) + list(scene.get("segments", []))))
            previous_scene["characters"] = uniq_strings(list(previous_scene.get("characters", [])) + list(scene.get("characters", [])))
            previous_scene["aliases"] = uniq_strings(list(previous_scene.get("aliases", [])) + [scene_name] + list(scene.get("aliases", [])))
            continue
        alias_map[scene_name] = scene_name
        merged_scenes.append(scene)

    canonical_scenes: list[dict[str, Any]] = []
    for scene in merged_scenes:
        scene_name = clean_field_text(scene.get("name", ""))
        target_scene = next(
            (candidate for candidate in canonical_scenes if _should_merge_scene_alias(candidate, scene, segments_by_index)),
            None,
        )
        if target_scene is None:
            canonical_scenes.append(scene)
            continue

        target_name = clean_field_text(target_scene.get("name", ""))
        preferred_name = _pick_more_specific_scene_name(target_name, scene_name)
        if preferred_name != target_name:
            alias_map[target_name] = preferred_name
            target_scene["aliases"] = uniq_strings(list(target_scene.get("aliases", [])) + [target_name])
            target_scene["name"] = preferred_name
        alias_map[scene_name] = clean_field_text(target_scene.get("name", ""))
        target_scene["segments"] = sorted(set(list(target_scene.get("segments", [])) + list(scene.get("segments", []))))
        target_scene["characters"] = uniq_strings(list(target_scene.get("characters", [])) + list(scene.get("characters", [])))
        target_scene["aliases"] = uniq_strings(list(target_scene.get("aliases", [])) + [scene_name] + list(scene.get("aliases", [])))
        if len(clean_field_text(scene.get("description", ""))) > len(clean_field_text(target_scene.get("description", ""))):
            target_scene["description"] = clean_field_text(scene.get("description", ""))
        if len(clean_field_text(scene.get("semantic_family", ""))) > len(clean_field_text(target_scene.get("semantic_family", ""))):
            target_scene["semantic_family"] = clean_field_text(scene.get("semantic_family", ""))
        if len(clean_field_text(scene.get("anchor_type", ""))) > len(clean_field_text(target_scene.get("anchor_type", ""))):
            target_scene["anchor_type"] = clean_field_text(scene.get("anchor_type", ""))

    updated_segments: list[dict[str, Any]] = []
    for segment in segments:
        current = dict(segment)
        original_scene_name = clean_field_text(current.get("scene_name", ""))
        merged_scene_name = alias_map.get(original_scene_name, original_scene_name)
        current["scene_name"] = merged_scene_name
        if merged_scene_name != original_scene_name:
            current["scene_alias_original"] = original_scene_name
        updated_segments.append(current)

    for scene in canonical_scenes:
        scene_name = scene["name"]
        scene_segments = [segment for segment in updated_segments if clean_field_text(segment.get("scene_name", "")) == scene_name]
        scene["segments"] = [int(segment.get("index", 0) or 0) for segment in scene_segments]
        scene["characters"] = uniq_strings(
            [name for segment in scene_segments for name in (segment.get("present_characters", []) or []) if clean_field_text(name)]
        )

    structure["segments"] = updated_segments
    structure["scenes"] = canonical_scenes
    return structure


def normalize_layout_entry(entry: dict[str, Any]) -> dict[str, Any]:
    label = clean_field_text(entry.get("label", "")) or "未命名角色"
    normalized = {
        "label": label,
        "x": clamp01(entry.get("x", 0.50)),
        "y": clamp01(entry.get("y", 0.65)),
        "w": clamp_box(entry.get("w", 0.10), 0.10),
        "h": clamp_box(entry.get("h", 0.22), 0.22),
        "posture": clean_field_text(entry.get("posture", "")),
        "support_anchor": clean_field_text(entry.get("support_anchor", "")),
        "layer": clean_field_text(entry.get("layer", "")) or "midground",
        "side": clean_field_text(entry.get("side", "")) or "center",
        "relative_to": clean_field_text(entry.get("relative_to", "")) or "other",
        "facing": clean_field_text(entry.get("facing", "")) or "toward_character",
        "reason": clean_field_text(entry.get("reason", "")),
    }
    arrow_from = normalize_point(entry.get("arrow_from"))
    arrow_to = normalize_point(entry.get("arrow_to"))
    if arrow_from:
        normalized["arrow_from"] = arrow_from
    if arrow_to:
        normalized["arrow_to"] = arrow_to
    return normalized


def normalize_layout(layout: dict[str, Any]) -> dict[str, Any]:
    camera = layout.get("camera", {}) if isinstance(layout.get("camera", {}), dict) else {}
    entries = [normalize_layout_entry(item) for item in (layout.get("entries", []) or []) if isinstance(item, dict)]
    return {
        "camera": {"x": clamp01(camera.get("x", 0.50)), "y": clamp01(camera.get("y", 0.86))},
        "notes": uniq_strings(list(layout.get("notes", []) or [])),
        "entries": entries,
    }


def normalize_structure_v2(payload: dict[str, Any], source_segments: list[dict[str, Any]]) -> dict[str, Any]:
    source_map = {int(segment.get("index", 0) or 0): segment for segment in source_segments if isinstance(segment, dict)}
    expected_indexes = set(source_map)
    ordered_source_segments = sorted(source_map.values(), key=lambda segment: int(segment.get("index", 0) or 0))
    ordered_source_indexes = [int(segment.get("index", 0) or 0) for segment in ordered_source_segments]
    payload_segment_items = [item for item in (payload.get("segments", []) or []) if isinstance(item, dict)]
    payload_indexes = [int(item.get("index", 0) or 0) for item in payload_segment_items]
    has_direct_index_hit = any(index in expected_indexes for index in payload_indexes)
    relative_index_map = {position + 1: ordered_source_indexes[position] for position in range(len(ordered_source_indexes))}

    def resolve_segment_index(raw_index: Any, fallback_position: int) -> int:
        index = int(raw_index or 0)
        if index in expected_indexes:
            return index
        if not has_direct_index_hit and index in relative_index_map:
            return relative_index_map[index]
        if 0 <= fallback_position < len(ordered_source_indexes):
            return ordered_source_indexes[fallback_position]
        return index

    characters_map: dict[str, dict[str, Any]] = {}
    for item in payload.get("characters", []) or []:
        if not isinstance(item, dict):
            continue
        name = clean_field_text(item.get("name", ""))
        if not name:
            continue
        characters_map[name] = {
            "name": name,
            "description": clean_field_text(item.get("description", "")),
            "script_importance": clean_field_text(item.get("script_importance", "")) or "supporting",
        }

    normalized_segments: list[dict[str, Any]] = []
    for position, item in enumerate(payload.get("segments", []) or []):
        if not isinstance(item, dict):
            continue
        index = resolve_segment_index(item.get("index", 0), position)
        if index not in expected_indexes:
            continue
        source = source_map[index]
        scene_name = clean_field_text(item.get("scene_name", "")) or clean_field_text(source.get("scene_name", "")) or f"场景_{index}"
        present_characters = uniq_strings(list(item.get("present_characters", []) or []))
        if not present_characters:
            present_characters = uniq_strings(list(source.get("present_characters", []) or []))
        for name in present_characters:
            characters_map.setdefault(name, {"name": name, "description": "", "script_importance": "supporting"})
        timeline = [clean_whitespace(line) for line in (item.get("timeline", []) or []) if clean_whitespace(line)]
        normalized_segments.append(
            {
                "index": index,
                "title": clean_field_text(item.get("title", "")) or clean_field_text(source.get("title", "")) or f"第{index}段",
                "duration_seconds": int(item.get("duration_seconds") or source.get("duration_seconds") or 15),
                "header": clean_field_text(source.get("header", "")) or f"第{index}段",
                "scene_name": scene_name,
                "present_characters": present_characters,
                "absolute_subject": clean_field_text(item.get("absolute_subject", "")),
                "core_action": clean_field_text(item.get("core_action", "")),
                "background_boundary": clean_field_text(item.get("background_boundary", "")),
                "space_anchor": clean_field_text(item.get("space_anchor", "")),
                "camera_rule": clean_field_text(item.get("camera_rule", "")),
                "timeline": timeline,
                "continuity_lock": clean_field_text(item.get("continuity_lock", "")),
                "forbidden_changes": clean_field_text(item.get("forbidden_changes", "")),
                "props": clean_field_text(item.get("props", "")) or clean_field_text(source.get("props", "")),
                "raw_text": clean_whitespace(str(source.get("raw_text", "") or item.get("raw_text", ""))),
                "shots": list(source.get("shots", []) or []),
                "dialogue_snippets": list(item.get("dialogue_snippets", []) or []),
                "dialogue_turns": list(item.get("dialogue_turns", []) or []),
            }
        )
    normalized_segments.sort(key=lambda segment: int(segment.get("index", 0) or 0))

    scenes_map: dict[str, dict[str, Any]] = {}
    for item in payload.get("scenes", []) or []:
        if not isinstance(item, dict):
            continue
        name = clean_field_text(item.get("name", ""))
        if not name:
            continue
        scenes_map[name] = {
            "name": name,
            "description": clean_field_text(item.get("description", "")),
            "anchor_type": clean_field_text(item.get("anchor_type", "")) or "semantic_open",
            "semantic_family": clean_field_text(item.get("semantic_family", "")),
            "segments": sorted(
                {
                    resolve_segment_index(value, position)
                    for position, value in enumerate(item.get("segments", []) or [])
                    if str(value).isdigit() and resolve_segment_index(value, position) in expected_indexes
                }
            ),
            "characters": uniq_strings(list(item.get("characters", []) or [])),
        }

    for segment in normalized_segments:
        scene = scenes_map.setdefault(
            segment["scene_name"],
            {"name": segment["scene_name"], "description": "", "anchor_type": "semantic_open", "semantic_family": "", "segments": [], "characters": []},
        )
        scene["segments"] = sorted(set(list(scene.get("segments", [])) + [int(segment["index"])]))
        scene["characters"] = uniq_strings(list(scene.get("characters", [])) + list(segment.get("present_characters", [])))

    used_scene_names = {segment["scene_name"] for segment in normalized_segments}
    scenes = [scene for name, scene in scenes_map.items() if name in used_scene_names]
    scenes.sort(key=lambda scene: min(scene.get("segments", []) or [999999]))

    used_characters = sorted({name for segment in normalized_segments for name in segment.get("present_characters", [])})
    characters = [characters_map[name] for name in used_characters]
    return {"characters": characters, "scenes": scenes, "segments": normalized_segments}


def normalize_scene_visuals_v2(payload: dict[str, Any]) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for item in payload.get("scenes", []) or []:
        if not isinstance(item, dict):
            continue
        name = clean_field_text(item.get("name", ""))
        if not name:
            continue
        result[name] = {
            "name": name,
            "description": clean_field_text(item.get("description", "")),
            "image_prompt": clean_field_text(item.get("image_prompt", "")),
            "anchor_type": clean_field_text(item.get("anchor_type", "")) or "semantic_open",
            "semantic_family": clean_field_text(item.get("semantic_family", "")),
            "layout": normalize_layout(item.get("layout", {}) if isinstance(item.get("layout", {}), dict) else {}),
            "visual_logic": uniq_strings(list(item.get("visual_logic", []) or [])),
        }
    return result


def normalize_kb_supplement_needs(items: Any) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []
    if not isinstance(items, list):
        return result
    for item in items:
        if isinstance(item, dict):
            domain = clean_field_text(item.get("domain", ""))
            need = clean_field_text(item.get("need", ""))
            why = clean_field_text(item.get("why", ""))
            if domain or need or why:
                result.append({"domain": domain, "need": need, "why": why})
            continue
        text = clean_field_text(item)
        if text:
            result.append({"domain": "", "need": text, "why": ""})
    return result


def normalize_audit_block(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        return {
            "clarity_assessment": "",
            "audit_findings": [],
            "unsatisfied_standards": [],
            "kb_supplement_needs": [],
            "repair_strategy": [],
        }
    return {
        "clarity_assessment": clean_field_text(payload.get("clarity_assessment", "")),
        "audit_findings": uniq_strings(list(payload.get("audit_findings", []) or [])),
        "unsatisfied_standards": uniq_strings(list(payload.get("unsatisfied_standards", []) or [])),
        "kb_supplement_needs": normalize_kb_supplement_needs(payload.get("kb_supplement_needs", [])),
        "repair_strategy": uniq_strings(list(payload.get("repair_strategy", []) or [])),
    }


def normalize_reference_bindings(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        return {
            "character_refs": [],
            "scene_ref": {"name": "", "ref_label": "", "asset_path": ""},
            "blocking_ref": {"name": "", "ref_label": "", "asset_path": ""},
        }

    def normalize_ref_entry(item: Any) -> dict[str, str]:
        if not isinstance(item, dict):
            return {"name": "", "ref_label": "", "asset_path": ""}
        return {
            "name": clean_field_text(item.get("name", "")),
            "ref_label": clean_field_text(item.get("ref_label", "")),
            "asset_path": clean_field_text(item.get("asset_path", "")),
        }

    return {
        "character_refs": [normalize_ref_entry(item) for item in (payload.get("character_refs", []) or []) if isinstance(item, dict)],
        "scene_ref": normalize_ref_entry(payload.get("scene_ref", {})),
        "blocking_ref": normalize_ref_entry(payload.get("blocking_ref", {})),
    }


def normalize_segment_blocking_v2(payload: dict[str, Any]) -> dict[int, dict[str, Any]]:
    result: dict[int, dict[str, Any]] = {}
    for item in payload.get("segments", []) or []:
        if not isinstance(item, dict):
            continue
        index = int(item.get("index", 0) or 0)
        if not index:
            continue
        result[index] = {
            "index": index,
            "notes": uniq_strings(list(item.get("notes", []) or [])),
            "layout": normalize_layout(item.get("layout", {}) if isinstance(item.get("layout", {}), dict) else {}),
            "llm_reasoning": item.get("llm_reasoning", {}) if isinstance(item.get("llm_reasoning", {}), dict) else {},
            "audit": normalize_audit_block(item.get("audit", {})),
        }
    return result


def normalize_seedance_compiled_v2(payload: dict[str, Any], valid_indexes: set[int]) -> dict[str, Any]:
    def normalize_fifteen_second_timeline(raw_timeline: list[Any]) -> list[str]:
        slots = ["0-5秒", "5-10秒", "10-15秒"]
        contents: list[str] = []
        for raw_line in raw_timeline:
            text = clean_whitespace(raw_line)
            if not text:
                continue
            if "：" in text:
                text = clean_whitespace(text.split("：", 1)[1])
            elif ":" in text:
                text = clean_whitespace(text.split(":", 1)[1])
            contents.append(text)
        if len(contents) > 3:
            tail = " ".join(item for item in contents[3:] if item).strip()
            contents = contents[:3]
            if tail:
                contents[-1] = f"{contents[-1]} {tail}".strip() if contents[-1] else tail
        while len(contents) < 3:
            contents.append("")
        return [f"{slot}：{contents[index]}".rstrip() for index, slot in enumerate(slots)]

    segments: list[dict[str, Any]] = []
    for item in payload.get("segments", []) or []:
        if not isinstance(item, dict):
            continue
        index = int(item.get("index", 0) or 0)
        if index not in valid_indexes:
            continue
        timeline = normalize_fifteen_second_timeline(list(item.get("timeline", []) or []))
        segments.append(
            {
                "index": index,
                "absolute_subject": clean_field_text(item.get("absolute_subject", "")),
                "core_action": clean_field_text(item.get("core_action", "")),
                "background_boundary": clean_field_text(item.get("background_boundary", "")),
                "space_anchor": clean_field_text(item.get("space_anchor", "")),
                "blocking_points": clean_field_text(item.get("blocking_points", "")),
                "movement_rule": clean_field_text(item.get("movement_rule", "")),
                "camera": clean_field_text(item.get("camera", "")),
                "timeline": timeline,
                "continuity_lock": clean_field_text(item.get("continuity_lock", "")),
                "forbidden_changes": clean_field_text(item.get("forbidden_changes", "")),
                "reference_bindings": normalize_reference_bindings(item.get("reference_bindings", {})),
                "reference_usage": clean_field_text(item.get("reference_usage", "")),
                "audit": normalize_audit_block(item.get("audit", {})),
            }
        )
    segments.sort(key=lambda segment: int(segment["index"]))
    return {
        "header_intro": clean_field_text(payload.get("header_intro", "")),
        "global_constraints": uniq_strings(list(payload.get("global_constraints", []) or [])),
        "global_audit": normalize_audit_block(payload.get("global_audit", {})),
        "segments": segments,
    }
