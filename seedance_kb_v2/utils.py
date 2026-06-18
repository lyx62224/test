from __future__ import annotations

from typing import Any

from .compat import clean_field_text, clamp01


def uniq_strings(values: list[Any]) -> list[str]:
    result: list[str] = []
    for value in values:
        text = clean_field_text(value)
        if text and text not in result:
            result.append(text)
    return result


def clamp_box(value: Any, default: float, *, low: float = 0.04, high: float = 0.60) -> float:
    try:
        numeric = float(value)
    except (TypeError, ValueError):
        numeric = default
    return max(low, min(high, numeric))


def normalize_point(value: Any, default_x: float = 0.50, default_y: float = 0.50) -> list[float] | None:
    if not isinstance(value, list) or len(value) != 2:
        return None
    return [clamp01(value[0] if value else default_x), clamp01(value[1] if value else default_y)]
