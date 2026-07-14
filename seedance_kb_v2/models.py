from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


JSONDict = dict[str, Any]


@dataclass(frozen=True)
class PipelineV2Settings:
    input_path: Path
    output_dir: Path
    selected_segments: set[int]
    seed_descriptions: Path | None
    manifest_path: Path | None
    style_reference_path: Path | None
    kb_dir: Path | None
    kb_top_k: int
    generate_character_images: bool
    regenerate_character_images: bool
    generate_scene_images: bool
    regenerate_scene_images: bool
    image_api_url: str
    image_edit_api_url: str
    image_model: str
    image_size: str
    image_quality: str
    image_api_key: str | None
    image_timeout: int
    generate_videos: bool
    video_api_base_url: str
    video_api_key: str | None
    video_model: str
    video_ratio: str
    video_resolution: str | None
    video_generate_audio: bool
    video_poll_interval: int
    video_poll_timeout: int
    video_audio_reference_urls: tuple[str, ...] = ()
    video_require_character_lock: bool = True


@dataclass(frozen=True)
class LLMClientConfig:
    base_url: str
    api_key: str
    model: str
    backend: str = "openai_compatible"
    timeout: int = 180
    max_retries: int = 4
    base_retry_delay_sec: int = 2
