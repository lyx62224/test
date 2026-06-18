from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .compat import clean_field_text, clamp01
from .llm_client import LLMClient
from .normalizers import normalize_layout
from .utils import clamp_box, uniq_strings


def _build_scene_anchor_grounding_prompts(scene: dict[str, Any]) -> tuple[str, str]:
    scene_excerpt = {
        "name": scene.get("name", ""),
        "description": scene.get("description", ""),
        "anchor_type": scene.get("anchor_type", ""),
        "semantic_family": scene.get("semantic_family", ""),
        "characters": scene.get("characters", []),
        "segments": scene.get("segments", []),
        "layout": scene.get("layout", {}),
        "visual_logic": scene.get("visual_logic", []),
    }
    schema_hint = {
        "scene_name": "场景名",
        "notes": ["定位依据"],
        "chair_back_slot_bbox": {"x": 0.0, "y": 0.0, "w": 0.0, "h": 0.0},
        "door_stand_slot_bbox": {"x": 0.0, "y": 0.0, "w": 0.0, "h": 0.0},
        "table_front_slot_bbox": {"x": 0.0, "y": 0.0, "w": 0.0, "h": 0.0},
    }
    system_prompt = (
        "你是 scene anchor slot detector。"
        "你会看到一张已经生成完成的无人物主场景图。"
        "你的任务不是重写剧情，而是只在图像中识别后续 overlay 可复用的人物站位槽位。"
        "输出必须是纯 JSON。"
        "x/y/w/h 都是 0-1 归一化，表示 bbox 左上角与宽高。"
    )
    user_prompt = (
        "请基于这张无人物主场景图，只返回可供人物叠框复用的三个槽位。\n\n"
        "定义：\n"
        "1. chair_back_slot_bbox：如果有人坐在桌后椅位，他的上半身 overlay 应落在哪里；这是人物框，不是整把椅子。\n"
        "2. door_stand_slot_bbox：如果有人站在门内侧门槛处敬礼、报到或停住，他整个人 overlay 应落在哪里；不要包含门外雨幕。\n"
        "3. table_front_slot_bbox：如果有人站在桌前近距离受令、递接物件或短暂停留，他整个人 overlay 应落在哪里；不要压住桌后坐姿槽位。\n"
        "4. 如果某个槽位图上不存在，就返回 null。\n"
        "5. notes 只简要说明你如何判断椅位、门内净空和桌前受令区。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"当前场景结构：\n{json.dumps(scene_excerpt, ensure_ascii=False)[:14000]}"
    )
    return system_prompt, user_prompt


def _normalize_slot_box(raw_box: Any) -> dict[str, float] | None:
    if not isinstance(raw_box, dict):
        return None
    try:
        x = clamp01(raw_box.get("x", 0.0))
        y = clamp01(raw_box.get("y", 0.0))
        w = float(raw_box.get("w", 0.0) or 0.0)
        h = float(raw_box.get("h", 0.0) or 0.0)
    except (TypeError, ValueError):
        return None
    if w <= 0 or h <= 0:
        return None
    w = max(0.0, min(1.0 - x, w))
    h = max(0.0, min(1.0 - y, h))
    if w <= 0 or h <= 0:
        return None
    return {"x": x, "y": y, "w": w, "h": h}


def _scene_anchor_grounding_item(scene_name: str, payload: dict[str, Any]) -> dict[str, Any]:
    root = payload
    if isinstance(payload.get("scene"), dict):
        root = payload.get("scene", {})
    return {
        "name": clean_field_text(root.get("scene_name", "")) or clean_field_text(scene_name),
        "grounding_notes": uniq_strings(list(root.get("notes", []) or root.get("grounding_notes", []) or [])),
        "chair_back_slot_bbox": _normalize_slot_box(root.get("chair_back_slot_bbox")),
        "door_stand_slot_bbox": _normalize_slot_box(root.get("door_stand_slot_bbox")),
        "table_front_slot_bbox": _normalize_slot_box(root.get("table_front_slot_bbox")),
    }


def _slot_box_to_entry_geometry(slot_box: dict[str, float]) -> dict[str, float]:
    return {
        "x": clamp01(slot_box["x"] + slot_box["w"] / 2.0),
        "y": clamp01(slot_box["y"] + slot_box["h"] / 2.0),
        "w": clamp_box(slot_box["w"], 0.10),
        "h": clamp_box(slot_box["h"], 0.22),
    }


def _pick_anchor_slot(entry: dict[str, Any], anchors: dict[str, Any]) -> tuple[str | None, dict[str, float] | None]:
    posture = clean_field_text(entry.get("posture", ""))
    support_anchor = clean_field_text(entry.get("support_anchor", ""))
    relative_to = clean_field_text(entry.get("relative_to", ""))

    if support_anchor == "chair" or posture == "坐" or relative_to in {"chair", "chair_back"}:
        return "chair_back", anchors.get("chair_back_slot_bbox")
    if relative_to == "door":
        return "door", anchors.get("door_stand_slot_bbox")
    if relative_to == "table" and posture != "坐":
        return "table", anchors.get("table_front_slot_bbox")
    return None, None


def _apply_scene_anchor_slots_to_layout(layout: dict[str, Any], anchors: dict[str, Any]) -> dict[str, Any]:
    normalized = normalize_layout(layout if isinstance(layout, dict) else {})
    updated_entries: list[dict[str, Any]] = []
    for entry in normalized.get("entries", []):
        current = dict(entry)
        slot_kind, slot_box = _pick_anchor_slot(current, anchors)
        if slot_box:
            current.update(_slot_box_to_entry_geometry(slot_box))
            if slot_kind == "chair_back":
                current["relative_to"] = "chair_back"
            elif slot_kind == "door":
                current["relative_to"] = "door"
            elif slot_kind == "table":
                current["relative_to"] = "table"
        updated_entries.append(current)
    normalized["entries"] = updated_entries
    return normalize_layout(normalized)


def _merge_scene_grounding(bundle: dict[str, Any], grounded_items: list[dict[str, Any]]) -> dict[str, Any]:
    grounded_map = {item["name"]: item for item in grounded_items if item.get("name")}
    updated_scenes: list[dict[str, Any]] = []
    for scene in bundle.get("scenes", []):
        current = dict(scene)
        grounded = grounded_map.get(clean_field_text(scene.get("name", "")))
        if grounded:
            current["layout"] = _apply_scene_anchor_slots_to_layout(current.get("layout", {}), grounded)
            current["image_grounding_notes"] = grounded["grounding_notes"]
            current["image_anchor_slots"] = {
                "chair_back_slot_bbox": grounded.get("chair_back_slot_bbox"),
                "door_stand_slot_bbox": grounded.get("door_stand_slot_bbox"),
                "table_front_slot_bbox": grounded.get("table_front_slot_bbox"),
            }
        updated_scenes.append(current)
    bundle["scenes"] = updated_scenes
    bundle["llm_scene_image_grounding_v2"] = grounded_items
    return bundle


def _merge_segment_grounding_from_scene_anchors(bundle: dict[str, Any]) -> dict[str, Any]:
    scene_anchor_map = {
        clean_field_text(scene.get("name", "")): scene.get("image_anchor_slots", {})
        for scene in bundle.get("scenes", [])
        if isinstance(scene, dict)
    }
    updated_segments: list[dict[str, Any]] = []
    grounded_items: list[dict[str, Any]] = []
    for segment in bundle.get("segments", []):
        current = dict(segment)
        scene_name = clean_field_text(current.get("scene_name", ""))
        anchors = scene_anchor_map.get(scene_name, {})
        if anchors:
            current["blocking_layout"] = _apply_scene_anchor_slots_to_layout(current.get("blocking_layout", {}), anchors)
            current["image_grounding_notes"] = uniq_strings(
                list(current.get("image_grounding_notes", []) or []) + ["projected_from_scene_anchor_slots"]
            )
        updated_segments.append(current)
        grounded_items.append(
            {
                "index": int(current.get("index", 0) or 0),
                "grounding_notes": list(current.get("image_grounding_notes", []) or []),
                "layout": current.get("blocking_layout", {}),
            }
        )
    bundle["segments"] = updated_segments
    bundle["llm_segment_image_grounding_v2"] = grounded_items
    return bundle


def ground_overlays_from_scene_images_v2(
    bundle: dict[str, Any],
    manifest: dict[str, Any],
    llm: LLMClient,
) -> tuple[dict[str, Any], dict[str, Any]]:
    if not llm.supports_vision:
        return bundle, {"skipped": True, "reason": "llm_backend_has_no_vision"}

    scene_image_paths = manifest.get("scene_image_paths", {}) if isinstance(manifest.get("scene_image_paths", {}), dict) else {}
    scene_lookup = {clean_field_text(scene.get("name", "")): scene for scene in bundle.get("scenes", []) if isinstance(scene, dict)}

    grounded_scenes: list[dict[str, Any]] = []
    scene_payloads: list[dict[str, Any]] = []
    for scene_name, scene in scene_lookup.items():
        scene_path = Path(str(scene_image_paths.get(scene_name, "")).strip())
        if not scene_name or not scene_path.exists():
            continue
        system_prompt, user_prompt = _build_scene_anchor_grounding_prompts(scene)
        try:
            payload = llm.request(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                response_json=True,
                temperature=0.1,
                image_paths=[scene_path],
            )
        except Exception as exc:
            scene_payloads.append(
                {
                    "scene_name": scene_name,
                    "image_path": str(scene_path),
                    "error": str(exc),
                }
            )
            continue
        if not isinstance(payload, dict):
            scene_payloads.append(
                {
                    "scene_name": scene_name,
                    "image_path": str(scene_path),
                    "error": "non_dict_payload",
                }
            )
            continue
        scene_payloads.append({"scene_name": scene_name, "image_path": str(scene_path), "payload": payload})
        grounded_scenes.append(_scene_anchor_grounding_item(scene_name, payload))

    bundle = _merge_scene_grounding(bundle, grounded_scenes)
    bundle = _merge_segment_grounding_from_scene_anchors(bundle)

    return bundle, {
        "skipped": False,
        "scene_grounding": scene_payloads,
        "segment_grounding": list(bundle.get("llm_segment_image_grounding_v2", []) or []),
    }
