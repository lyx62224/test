from __future__ import annotations

import re
from typing import Callable

from .compat import build_seedance_markdown_from_compiled, chunk_segments, clean_field_text, configure_kb_retriever, enrich_structure_with_kb, merge_structure_batches

from .llm_client import LLMClient
from .normalizers import coalesce_physical_scenes_v2, normalize_scene_visuals_v2, normalize_seedance_compiled_v2, normalize_segment_blocking_v2, normalize_structure_v2, normalize_layout
from .prompts import (
    build_character_prompts_prompts,
    build_extract_structure_prompts,
    build_scene_dedup_audit_prompts,
    build_scene_visuals_audit_prompts,
    build_scene_visuals_prompts,
    build_seedance_storyboard_audit_prompts,
    build_seedance_storyboard_prompts,
    build_segment_blocking_audit_prompts,
    build_segment_blocking_prompts,
)
from .utils import uniq_strings


def attach_character_prompts_v2(structure: dict, payload: dict) -> dict:
    prompt_map = {item.get("name", "").strip(): item for item in (payload.get("characters", []) or []) if isinstance(item, dict) and str(item.get("name", "")).strip()}
    updated_characters: list[dict] = []
    for character in structure.get("characters", []):
        updated = dict(character)
        prompt_item = prompt_map.get(str(character.get("name", "")).strip(), {})
        if prompt_item:
            updated["description"] = str(prompt_item.get("description", "")).strip() or updated.get("description", "")
            updated["image_prompt"] = str(prompt_item.get("image_prompt", "")).strip()
            updated["identity_anchor"] = str(prompt_item.get("identity_anchor", "")).strip()
            updated["continuity_features"] = [str(item).strip() for item in (prompt_item.get("continuity_features", []) or []) if str(item).strip()]
            updated["negative_constraints"] = [str(item).strip() for item in (prompt_item.get("negative_constraints", []) or []) if str(item).strip()]
        updated_characters.append(updated)
    structure["characters"] = updated_characters
    structure["llm_character_prompts"] = [prompt_map[name] for name in prompt_map]
    return structure


def merge_scene_visuals_v2(structure: dict, payload: dict) -> dict:
    scene_map = normalize_scene_visuals_v2(payload)
    merged_scenes: list[dict] = []
    for scene in structure.get("scenes", []):
        current = dict(scene)
        update = scene_map.get(scene["name"], {})
        if update:
            current["description"] = update.get("description", "") or current.get("description", "")
            current["image_prompt"] = update.get("image_prompt", "") or current.get("description", "")
            current["anchor_type"] = update.get("anchor_type", "") or current.get("anchor_type", "")
            current["semantic_family"] = update.get("semantic_family", "") or current.get("semantic_family", "")
            current["layout"] = update.get("layout", {"camera": {"x": 0.50, "y": 0.86}, "notes": [], "entries": []})
            current["visual_logic"] = update.get("visual_logic", [])
        else:
            current["layout"] = normalize_layout(current.get("layout", {}) if isinstance(current.get("layout", {}), dict) else {})
        merged_scenes.append(current)
    structure["scenes"] = merged_scenes
    structure["llm_scene_visuals_v2"] = payload.get("scenes", [])
    return structure


def apply_scene_dedup_audit_v2(structure: dict, payload: dict) -> dict:
    decisions = payload.get("scene_decisions", []) if isinstance(payload.get("scene_decisions", []), list) else []
    rename_map: dict[str, str] = {}
    confidence_map: dict[str, str] = {}
    for item in decisions:
        if not isinstance(item, dict):
            continue
        name = clean_field_text(item.get("name", ""))
        canonical_name = clean_field_text(item.get("canonical_name", ""))
        confidence = clean_field_text(item.get("confidence", "")).lower()
        if not name or not canonical_name:
            continue
        rename_map[name] = canonical_name
        confidence_map[name] = confidence

    merged_scenes_by_name: dict[str, dict] = {}
    for scene in structure.get("scenes", []):
        if not isinstance(scene, dict):
            continue
        current = dict(scene)
        original_name = clean_field_text(current.get("name", ""))
        if not original_name:
            continue
        canonical_name = rename_map.get(original_name, original_name)
        confidence = confidence_map.get(original_name, "")
        if canonical_name != original_name and confidence not in {"high", "medium"}:
            canonical_name = original_name
        current["name"] = canonical_name
        aliases = [clean_field_text(item) for item in (current.get("aliases", []) or []) if clean_field_text(item)]
        if canonical_name != original_name:
            aliases.append(original_name)
        current["aliases"] = uniq_strings(aliases)

        existing = merged_scenes_by_name.get(canonical_name)
        if existing is None:
            merged_scenes_by_name[canonical_name] = current
            continue
        existing["segments"] = sorted(set(list(existing.get("segments", [])) + list(current.get("segments", []))))
        existing["characters"] = uniq_strings(list(existing.get("characters", [])) + list(current.get("characters", [])))
        existing["aliases"] = uniq_strings(list(existing.get("aliases", [])) + list(current.get("aliases", [])))
        if len(clean_field_text(current.get("description", ""))) > len(clean_field_text(existing.get("description", ""))):
            existing["description"] = current.get("description", "")
        if len(clean_field_text(current.get("anchor_type", ""))) > len(clean_field_text(existing.get("anchor_type", ""))):
            existing["anchor_type"] = current.get("anchor_type", "")
        if len(clean_field_text(current.get("semantic_family", ""))) > len(clean_field_text(existing.get("semantic_family", ""))):
            existing["semantic_family"] = current.get("semantic_family", "")

    updated_segments: list[dict] = []
    for segment in structure.get("segments", []):
        if not isinstance(segment, dict):
            continue
        current = dict(segment)
        original_scene_name = clean_field_text(current.get("scene_name", ""))
        canonical_name = rename_map.get(original_scene_name, original_scene_name)
        confidence = confidence_map.get(original_scene_name, "")
        if canonical_name != original_scene_name and confidence in {"high", "medium"}:
            current["scene_name"] = canonical_name
            current["scene_alias_original"] = original_scene_name
        updated_segments.append(current)

    structure["segments"] = updated_segments
    structure["scenes"] = sorted(merged_scenes_by_name.values(), key=lambda item: min(item.get("segments", []) or [999999]))
    structure["scene_dedup_audit_v2"] = payload if isinstance(payload, dict) else {}
    return structure


def merge_segment_blocking_v2(structure: dict, payload: dict) -> dict:
    blocking_map = normalize_segment_blocking_v2(payload)
    merged_segments: list[dict] = []
    for segment in structure.get("segments", []):
        current = dict(segment)
        update = blocking_map.get(int(segment["index"]))
        if update:
            current["blocking_notes"] = update.get("notes", [])
            current["blocking_layout"] = update.get("layout", {"camera": {"x": 0.50, "y": 0.86}, "notes": [], "entries": []})
            current["llm_reasoning"] = update.get("llm_reasoning", {})
            current["blocking_audit"] = update.get("audit", {})
        else:
            current["blocking_notes"] = current.get("blocking_notes", [])
            current["blocking_layout"] = normalize_layout(current.get("blocking_layout", {}) if isinstance(current.get("blocking_layout", {}), dict) else {})
            current["blocking_audit"] = current.get("blocking_audit", {})
        merged_segments.append(current)
    structure["segments"] = merged_segments
    structure["llm_segment_blocking_v2"] = payload.get("segments", [])
    return structure


def _has_meaningful_arrow(entry: dict) -> bool:
    arrow_from = entry.get("arrow_from")
    arrow_to = entry.get("arrow_to")
    if not isinstance(arrow_from, (list, tuple)) or not isinstance(arrow_to, (list, tuple)):
        return False
    if len(arrow_from) != 2 or len(arrow_to) != 2:
        return False
    try:
        delta = abs(float(arrow_from[0]) - float(arrow_to[0])) + abs(float(arrow_from[1]) - float(arrow_to[1]))
    except (TypeError, ValueError):
        return False
    return delta >= 0.04


def _layout_entry_map(layout: dict) -> dict[str, dict]:
    mapping: dict[str, dict] = {}
    for entry in layout.get("entries", []) or []:
        if not isinstance(entry, dict):
            continue
        label = clean_field_text(entry.get("label", ""))
        if label:
            mapping[label] = entry
    return mapping


def _layouts_are_reusable(previous_layout: dict, current_layout: dict) -> bool:
    previous_entries = _layout_entry_map(previous_layout)
    current_entries = _layout_entry_map(current_layout)
    if not previous_entries or previous_entries.keys() != current_entries.keys():
        return False
    if any(_has_meaningful_arrow(entry) for entry in current_entries.values()):
        return False
    for label, previous_entry in previous_entries.items():
        current_entry = current_entries[label]
        if clean_field_text(previous_entry.get("posture", "")) != clean_field_text(current_entry.get("posture", "")):
            return False
        if clean_field_text(previous_entry.get("support_anchor", "")) != clean_field_text(current_entry.get("support_anchor", "")):
            return False
        if clean_field_text(previous_entry.get("relative_to", "")) != clean_field_text(current_entry.get("relative_to", "")):
            return False
        if clean_field_text(previous_entry.get("facing", "")) != clean_field_text(current_entry.get("facing", "")):
            return False
        if abs(float(previous_entry.get("x", 0.0) or 0.0) - float(current_entry.get("x", 0.0) or 0.0)) > 0.04:
            return False
        if abs(float(previous_entry.get("y", 0.0) or 0.0) - float(current_entry.get("y", 0.0) or 0.0)) > 0.04:
            return False
        if abs(float(previous_entry.get("w", 0.0) or 0.0) - float(current_entry.get("w", 0.0) or 0.0)) > 0.03:
            return False
        if abs(float(previous_entry.get("h", 0.0) or 0.0) - float(current_entry.get("h", 0.0) or 0.0)) > 0.03:
            return False
    return True


def stabilize_segment_blocking_v2(structure: dict) -> dict:
    last_segment_by_scene: dict[str, dict] = {}
    stabilized_segments: list[dict] = []
    ordered_segments = sorted(structure.get("segments", []), key=lambda item: int(item.get("index", 0) or 0))
    for segment in ordered_segments:
        current = dict(segment)
        scene_name = clean_field_text(current.get("scene_name", ""))
        current_layout = normalize_layout(current.get("blocking_layout", {}) if isinstance(current.get("blocking_layout", {}), dict) else {})
        current["blocking_layout"] = current_layout
        previous = last_segment_by_scene.get(scene_name)
        if previous:
            current_characters = set(current.get("present_characters", []) or [])
            previous_characters = set(previous.get("present_characters", []) or [])
            if current_characters == previous_characters and _layouts_are_reusable(previous.get("blocking_layout", {}), current_layout):
                current["blocking_layout"] = previous["blocking_layout"]
                current["blocking_reuse_from"] = int(previous.get("index", 0) or 0)
        last_segment_by_scene[scene_name] = current
        stabilized_segments.append(current)
    structure["segments"] = stabilized_segments
    return structure


def _segment_text_blob(segment: dict) -> str:
    parts: list[str] = [
        clean_field_text(segment.get("title", "")),
        clean_field_text(segment.get("core_action", "")),
        clean_field_text(segment.get("raw_text", "")),
    ]
    parts.extend(clean_field_text(item) for item in (segment.get("timeline", []) or []))
    return " ".join(part for part in parts if part)


def _strip_redundant_entry_arrow(segment: dict, entry: dict) -> dict:
    current = dict(entry)
    if not _has_meaningful_arrow(current):
        current.pop("arrow_from", None)
        current.pop("arrow_to", None)
        return current

    posture = clean_field_text(current.get("posture", ""))
    support_anchor = clean_field_text(current.get("support_anchor", ""))
    relative_to = clean_field_text(current.get("relative_to", ""))
    reason = clean_field_text(current.get("reason", ""))
    segment_text = _segment_text_blob(segment)
    combined_text = f"{segment_text} {reason}".strip()

    if posture == "坐" or support_anchor == "chair":
        current.pop("arrow_from", None)
        current.pop("arrow_to", None)
        return current

    settled_door_state = (
        relative_to == "door"
        and ("站定" in combined_text or "立定" in combined_text or "停住" in combined_text or "敬礼" in combined_text)
        and "跨出门槛" not in combined_text
        and "跨出" not in combined_text
        and "离开" not in combined_text
    )
    if settled_door_state:
        current.pop("arrow_from", None)
        current.pop("arrow_to", None)
        return current

    # If the segment only describes hand action or emotional beats and no bodily relocation,
    # arrows are more misleading than useful.
    movement_verbs = re.compile(r"走到|走向|逼近|靠近|后退|退一步|跨出|跨步|迈步|离开|起身|站起|扑向|冲向|抵达")
    if not movement_verbs.search(segment_text) and not movement_verbs.search(reason):
        current.pop("arrow_from", None)
        current.pop("arrow_to", None)
        return current

    return current


def strip_redundant_segment_arrows_v2(structure: dict) -> dict:
    updated_segments: list[dict] = []
    for segment in structure.get("segments", []):
        current_segment = dict(segment)
        layout = dict(current_segment.get("blocking_layout", {}) if isinstance(current_segment.get("blocking_layout", {}), dict) else {})
        entries: list[dict] = []
        for entry in layout.get("entries", []) or []:
            if not isinstance(entry, dict):
                continue
            entries.append(_strip_redundant_entry_arrow(current_segment, entry))
        layout["entries"] = entries
        current_segment["blocking_layout"] = normalize_layout(layout)
        updated_segments.append(current_segment)
    structure["segments"] = updated_segments
    return structure


def _structure_subset_for_segments(structure: dict, segment_batch: list[dict]) -> dict:
    segment_indexes = {int(segment.get("index", 0) or 0) for segment in segment_batch if isinstance(segment, dict)}
    scene_names = {clean_field_text(segment.get("scene_name", "")) for segment in segment_batch if isinstance(segment, dict)}
    character_names = {
        clean_field_text(name)
        for segment in segment_batch
        if isinstance(segment, dict)
        for name in (segment.get("present_characters", []) or [])
        if clean_field_text(name)
    }
    return {
        **structure,
        "characters": [dict(character) for character in structure.get("characters", []) if clean_field_text(character.get("name", "")) in character_names],
        "scenes": [dict(scene) for scene in structure.get("scenes", []) if clean_field_text(scene.get("name", "")) in scene_names],
        "segments": [dict(segment) for segment in structure.get("segments", []) if int(segment.get("index", 0) or 0) in segment_indexes],
    }


def compile_seedance_storyboard_v2(structure: dict, manifest: dict, llm: LLMClient, style_reference_text: str) -> dict:
    system_prompt, user_prompt = build_seedance_storyboard_prompts(structure, manifest, style_reference_text)
    compiled_draft_raw = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.2)
    system_prompt, user_prompt = build_seedance_storyboard_audit_prompts(
        structure,
        manifest,
        style_reference_text,
        compiled_draft_raw if isinstance(compiled_draft_raw, dict) else {},
    )
    compiled_audited_raw = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.1)
    compiled_source = compiled_audited_raw if isinstance(compiled_audited_raw, dict) and compiled_audited_raw.get("segments") else compiled_draft_raw
    compiled = normalize_seedance_compiled_v2(compiled_source if isinstance(compiled_source, dict) else {}, {segment["index"] for segment in structure.get("segments", [])})
    structure["seedance_compiled_draft"] = compiled_draft_raw if isinstance(compiled_draft_raw, dict) else {}
    structure["seedance_storyboard_audit"] = compiled_audited_raw if isinstance(compiled_audited_raw, dict) else {}
    structure["seedance_compiled"] = compiled
    structure["seedance_markdown"] = build_seedance_markdown_from_compiled(compiled, structure, manifest)
    return structure


def extract_structure_v2(raw_text: str, segments: list[dict], seed_sections: dict[str, dict[str, str]], llm: LLMClient) -> dict:
    if len(segments) <= 6:
        system_prompt, user_prompt = build_extract_structure_prompts(raw_text, segments, seed_sections)
        structure_raw = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.15)
        return normalize_structure_v2(structure_raw if isinstance(structure_raw, dict) else {}, segments)

    partials: list[dict] = []
    for chunk in chunk_segments(segments, 4):
        chunk_raw_text = "\n\n".join(
            f"{str(segment.get('header', '')).strip()}\n{str(segment.get('raw_text', '')).strip()}".strip()
            for segment in chunk
            if isinstance(segment, dict)
        ).strip()
        system_prompt, user_prompt = build_extract_structure_prompts(chunk_raw_text or raw_text, chunk, seed_sections)
        structure_raw = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.15)
        partials.append(normalize_structure_v2(structure_raw if isinstance(structure_raw, dict) else {}, chunk))
    return merge_structure_batches(partials)


def build_bundle_v2(
    raw_text: str,
    segments: list[dict],
    seed_sections: dict[str, dict[str, str]],
    manifest: dict,
    llm: LLMClient,
    style_reference_text: str,
    kb_top_k: int,
    kb_dir,
    progress_callback: Callable[[str, dict], None] | None = None,
) -> dict:
    configure_kb_retriever(kb_dir)

    structure = extract_structure_v2(raw_text, segments, seed_sections, llm)
    structure = coalesce_physical_scenes_v2(structure)
    system_prompt, user_prompt = build_scene_dedup_audit_prompts(structure)
    scene_dedup_audit = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.1)
    structure = apply_scene_dedup_audit_v2(structure, scene_dedup_audit if isinstance(scene_dedup_audit, dict) else {})
    structure = enrich_structure_with_kb(structure, top_k=max(8, kb_top_k))
    if progress_callback:
        progress_callback("structure_kb", structure)

    system_prompt, user_prompt = build_character_prompts_prompts(structure, seed_sections)
    character_prompts = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.2)
    structure = attach_character_prompts_v2(structure, character_prompts if isinstance(character_prompts, dict) else {})
    if progress_callback:
        progress_callback("character_prompts", structure)

    system_prompt, user_prompt = build_scene_visuals_prompts(structure, seed_sections)
    scene_visuals_draft = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.2)
    system_prompt, user_prompt = build_scene_visuals_audit_prompts(structure, scene_visuals_draft if isinstance(scene_visuals_draft, dict) else {})
    scene_visuals = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.1)
    structure = merge_scene_visuals_v2(structure, scene_visuals if isinstance(scene_visuals, dict) else {})
    if progress_callback:
        progress_callback("scene_visuals", structure)

    blocking_batches: list[dict] = []
    blocking_draft_batches: list[dict] = []
    for segment_batch in chunk_segments(list(structure.get("segments", [])), 4):
        batch_structure = _structure_subset_for_segments(structure, segment_batch)
        system_prompt, user_prompt = build_segment_blocking_prompts(batch_structure)
        segment_blocking_draft = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.2)
        if isinstance(segment_blocking_draft, dict):
            blocking_draft_batches.append(segment_blocking_draft)
        system_prompt, user_prompt = build_segment_blocking_audit_prompts(batch_structure, segment_blocking_draft if isinstance(segment_blocking_draft, dict) else {})
        segment_blocking = llm.request(system_prompt=system_prompt, user_prompt=user_prompt, response_json=True, temperature=0.1)
        if isinstance(segment_blocking, dict):
            blocking_batches.append(segment_blocking)
    merged_segment_blocking_payload = {"segments": [segment for batch in blocking_batches for segment in (batch.get("segments", []) or []) if isinstance(segment, dict)]}
    structure = merge_segment_blocking_v2(structure, merged_segment_blocking_payload)
    structure["llm_segment_blocking_draft_v2"] = [segment for batch in blocking_draft_batches for segment in (batch.get("segments", []) or []) if isinstance(segment, dict)]
    structure["llm_segment_blocking_audit_v2"] = merged_segment_blocking_payload.get("segments", [])
    structure = stabilize_segment_blocking_v2(structure)
    structure = strip_redundant_segment_arrows_v2(structure)
    if progress_callback:
        progress_callback("segment_blocking", structure)

    structure = compile_seedance_storyboard_v2(structure, manifest, llm, style_reference_text)
    if progress_callback:
        progress_callback("storyboard_compiled", structure)
    return structure
