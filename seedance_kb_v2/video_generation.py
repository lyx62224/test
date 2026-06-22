from __future__ import annotations

import base64
import mimetypes
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

from .compat import clean_field_text, post_json_with_retries


DEFAULT_VIDEO_API_BASE_URL = "https://vb.movieflow.ai/seedance2"
DEFAULT_VIDEO_MODEL = "sd2.0-fast"


def _is_http_url(value: Any) -> bool:
    text = str(value or "").strip()
    return text.startswith(("http://", "https://", "asset://"))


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


def _dedupe_assets(items: list[dict[str, str]], limit: int = 5) -> list[dict[str, str]]:
    seen: set[tuple[str, str]] = set()
    result: list[dict[str, str]] = []
    for item in items:
        key = (item.get("url", ""), item.get("role", ""))
        if not key[0] or key in seen:
            continue
        seen.add(key)
        result.append(item)
        if len(result) >= limit:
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


def _reference_binding_prompt_lines(segment: dict[str, Any]) -> list[str]:
    bindings = segment.get("reference_bindings", {}) if isinstance(segment.get("reference_bindings", {}), dict) else {}
    lines: list[str] = []
    character_refs = bindings.get("character_refs", []) if isinstance(bindings.get("character_refs", []), list) else []
    if character_refs:
        details = []
        for item in character_refs:
            if not isinstance(item, dict):
                continue
            name = clean_field_text(item.get("name", ""))
            ref = clean_field_text(item.get("ref_label", "")) or clean_field_text(item.get("asset_path", ""))
            if name and ref:
                details.append(f"{name}={ref}")
        if details:
            lines.append(f"人物参考图绑定：{'；'.join(details)}")
    scene_ref = bindings.get("scene_ref", {}) if isinstance(bindings.get("scene_ref", {}), dict) else {}
    scene_name = clean_field_text(scene_ref.get("name", ""))
    scene_label = clean_field_text(scene_ref.get("ref_label", "")) or clean_field_text(scene_ref.get("asset_path", ""))
    if scene_name and scene_label:
        lines.append(f"场景参考图绑定：{scene_name}={scene_label}")
    blocking_ref = bindings.get("blocking_ref", {}) if isinstance(bindings.get("blocking_ref", {}), dict) else {}
    blocking_name = clean_field_text(blocking_ref.get("name", ""))
    blocking_label = clean_field_text(blocking_ref.get("ref_label", "")) or clean_field_text(blocking_ref.get("asset_path", ""))
    if blocking_name and blocking_label:
        lines.append(f"站位图绑定：{blocking_name}={blocking_label}")
    return lines


def build_seedance_segment_video_prompt(segment: dict[str, Any]) -> str:
    timeline = "；".join(clean_field_text(item) for item in (segment.get("timeline", []) or []) if clean_field_text(item))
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
    parts.extend(_reference_binding_prompt_lines(segment))
    return "。".join(part for part in parts if clean_field_text(part.split("：", 1)[-1])) + "。"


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
    base_url = settings.video_api_base_url.rstrip("/")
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
            upload_url = candidate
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
    if settings.video_resolution:
        payload["resolution"] = settings.video_resolution
    return payload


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


def _submit_video_task_for_segment(segment: dict[str, Any], manifest: dict[str, Any], settings) -> dict[str, Any]:
    base_url = settings.video_api_base_url.rstrip("/")
    headers = {}
    video_api_key = settings.video_api_key or os.environ.get("VIDEO_API_KEY") or ""
    if video_api_key:
        headers["Authorization"] = f"Bearer {video_api_key}"

    prompt = build_seedance_segment_video_prompt(segment)
    scene_asset = _scene_reference_asset(segment, manifest)
    blocking_asset = _blocking_reference_asset(segment, manifest)
    char_assets = _character_reference_assets(segment, manifest)
    duration = _segment_duration_for_video(segment)
    all_reference_images = _dedupe_assets(
        ([scene_asset] if scene_asset else []) + ([blocking_asset] if blocking_asset else []) + char_assets,
        limit=5,
    )
    direct_reference_images = _dedupe_assets([item for item in all_reference_images if _is_http_url(item.get("url", ""))], limit=5)
    non_character_reference_images = _dedupe_assets(
        ([scene_asset] if scene_asset else []) + ([blocking_asset] if blocking_asset else []),
        limit=5,
    )
    direct_non_character_reference_images = _dedupe_assets([item for item in non_character_reference_images if _is_http_url(item.get("url", ""))], limit=5)
    direct_scene_reference_images = _dedupe_assets(
        [item for item in ([scene_asset] if scene_asset else []) if _is_http_url(item.get("url", ""))],
        limit=5,
    )

    payload_candidates: list[dict[str, Any]] = []
    seen_payload_urls: set[tuple[str, ...]] = set()
    for reference_images in [
        direct_reference_images,
        direct_non_character_reference_images,
        direct_scene_reference_images,
        all_reference_images,
        non_character_reference_images,
        [scene_asset] if scene_asset else [],
        [blocking_asset] if blocking_asset else [],
    ]:
        urls = tuple(item["url"] for item in reference_images if item.get("url"))
        if not urls or urls in seen_payload_urls:
            continue
        seen_payload_urls.add(urls)
        payload_candidates.append({"reference_images": [dict(item) for item in reference_images], "image_urls": list(urls)})

    if not payload_candidates:
        payload = {
            "model": settings.video_model,
            "prompt": prompt,
            "ratio": settings.video_ratio,
            "duration": duration,
            "generate_audio": settings.video_generate_audio,
        }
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
                }
            raise RuntimeError(f"视频任务提交失败: {submission}")

        reference_images = candidate.get("reference_images", []) if isinstance(candidate.get("reference_images", []), list) else []
        prepared_images = reference_images
        try:
            if any(not _is_http_url(image.get("url", "")) for image in reference_images):
                prepared_images = _upload_reference_assets(reference_images, segment, manifest, settings, headers)
        except Exception as exc:
            candidate_errors.append(f"reference_prepare_failed[{','.join(candidate.get('image_urls', []))}]: {exc}")
            continue
        payload = _build_reference_image_payload(prompt, prepared_images, duration, settings, as_create_task=True)
        endpoint = f"{base_url}/create-task"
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
            }
        if _is_privacy_rejection(submission):
            asset_images = _assetify_character_references(reference_images, segment, manifest, settings, headers)
            if asset_images:
                asset_payload = _build_reference_image_payload(prompt, asset_images, duration, settings, as_create_task=True)
                asset_endpoint = f"{base_url}/create-task"
                asset_submission: dict[str, Any] = {}
                for asset_attempt in range(4):
                    if asset_attempt > 0:
                        time.sleep(8 * asset_attempt)
                    asset_submission = post_json_with_retries(
                        url=asset_endpoint,
                        payload=asset_payload,
                        headers=headers,
                        timeout=settings.video_poll_timeout,
                        retries=2,
                        retry_delay_sec=6,
                    )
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
    base_url = settings.video_api_base_url.rstrip("/")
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


def generate_seedance_videos_v2(bundle: dict[str, Any], manifest: dict[str, Any], output_dir: Path, stem: str, settings) -> list[dict[str, Any]]:
    del output_dir, stem
    if not settings.generate_videos:
        return []
    compiled = bundle.get("seedance_compiled", {}) if isinstance(bundle.get("seedance_compiled", {}), dict) else {}
    segments = compiled.get("segments", []) if isinstance(compiled.get("segments", []), list) else []
    base_segments = {int(item.get("index", 0) or 0): item for item in bundle.get("segments", []) if isinstance(item, dict)}
    results: list[dict[str, Any]] = []
    for compiled_segment in segments:
        if not isinstance(compiled_segment, dict):
            continue
        index = int(compiled_segment.get("index", 0) or 0)
        base_segment = dict(base_segments.get(index, {}))
        working_segment = {**base_segment, **compiled_segment}
        try:
            submitted = _submit_video_task_for_segment(working_segment, manifest, settings)
            polled = _poll_video_task(submitted["task_id"], working_segment, settings)
            data = polled.get("data", {}) if isinstance(polled.get("data", {}), dict) else {}
            results.append(
                {
                    "segment_index": index,
                    "scene_name": clean_field_text(working_segment.get("scene_name", "")),
                    "task_id": submitted["task_id"],
                    "endpoint": submitted["endpoint"],
                    "request_payload": submitted["payload"],
                    "submission": submitted["submission"],
                    "status_response": polled,
                    "status": clean_field_text(data.get("status", "")),
                    "progress": int(data.get("progress", 0) or 0),
                    "video_url": str(data.get("video_url", "")).strip(),
                    "oss_url": str(data.get("oss_url", "")).strip(),
                    "error": "",
                }
            )
        except Exception as exc:  # pragma: no cover
            results.append(
                {
                    "segment_index": index,
                    "scene_name": clean_field_text(working_segment.get("scene_name", "")),
                    "task_id": "",
                    "endpoint": "",
                    "request_payload": {},
                    "submission": {},
                    "status_response": {},
                    "status": "failed",
                    "progress": 0,
                    "video_url": "",
                    "oss_url": "",
                    "error": str(exc),
                }
            )
    return results
