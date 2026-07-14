# AI短剧一键生成 关键代码版

这个目录是从 `/Users/4paradigm/Downloads/test-main-2` 抽出来的精简版，只保留核心代码和运行所需知识库，不包含任何 `outputs/`、已生成视频、参考图、探针结果或缓存文件。

## 包含内容

- `run_shortdrama.py`
  从剧本文本出发，完成分段、结构化、知识库增强、角色/场景提示词、blocking、storyboard 编译。
- `phanrouter_sd2_generate_from_existing.py`
  用已有 `structured.json + resolved_manifest.json + overlay manifest` 直接调用 `PhanRouter / SD2` 生成分段视频并可自动拼接。
- `qnaigc_generate_character_refs.py`
  基于已有角色参考图，走七牛 / QNAIGC 图生图接口生成人物锁定图。
- `rebuild_shortdrama_from_existing.py`
  基于旧 bundle / manifest 重新补角色图、场景图、blocking 和视频。
- `run_existing_bundle_videos_v2.py`
  用已有 bundle / manifest 直接跑视频，不重建前置素材。
- `stitch_downloaded_videos.py`
  把 `segment_*.mp4` 拼接成 1 分钟成片。
- `seedance_kb_v2/`
  主流程实现。
- `knowledge_base/20_domain_models/`
  `run_shortdrama.py` 默认使用的知识库。
- `continuity_story_prompt_builder.py`
  连续性筛选和提示词辅助。
- `hybrid_prompt_knowledge_retriever_v1.py`
  知识库召回器。
- `一键生成AI短剧.command`
  命令行快捷入口。

## 不包含内容

- `outputs/`
- `__pycache__/`
- 已生成人物图、场景图、blocking 图
- 已生成视频和拼接成片
- 调试试跑目录

## 依赖安装

```bash
cd /Users/4paradigm/Downloads/test-main-2/AI短剧一键生成_关键代码版
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

依赖非常少：

- `requests`
- `Pillow`
- 系统命令：`ffmpeg`
- macOS 下如果要本地参考图压缩上传，会调用 `sips`

## 代码说明

### 1. 从剧本直接生成 bundle

入口：

- `run_shortdrama.py`

实际逻辑在：

- `seedance_kb_v2/pipeline.py`

产物包括：

- `*_segments.json`
- `*_structured.json`
- `*_resolved_manifest.json`
- `*_characters.md`
- `*_scenes.md`
- `*_seedance2_storyboard.md`

最小命令：

```bash
python3 run_shortdrama.py \
  --input /绝对路径/剧本.txt \
  --output-dir /绝对路径/outputs/demo \
  --api-key YOUR_LLM_KEY \
  --base-url https://api.openai.com/v1 \
  --model gpt-4.1
```

如果还要同时生图和直接出视频：

```bash
python3 run_shortdrama.py \
  --input /绝对路径/剧本.txt \
  --output-dir /绝对路径/outputs/demo \
  --api-key YOUR_LLM_KEY \
  --base-url https://api.openai.com/v1 \
  --model gpt-4.1 \
  --generate-character-images \
  --generate-scene-images \
  --image-api-key YOUR_IMAGE_KEY \
  --generate-videos \
  --video-api-key YOUR_VIDEO_KEY \
  --video-ratio 9:16
```

### 2. 用已有 bundle 直接生成 SD2 视频

入口：

- `phanrouter_sd2_generate_from_existing.py`

适用场景：

- 已经有人物参考图、场景图、blocking 图
- 已经有 `structured.json`
- 已经有 `resolved_manifest.json`
- 只想重跑视频，不重跑 LLM 结构化

关键能力：

- 支持 `asset://` 参考图
- 支持本地参考图自动转 `data:` 内联
- 支持 `overlay manifest`
- 支持 `9:16`
- 支持原生音频生成
- 支持下载分段视频和自动拼接

### 3. 人物参考图生成

入口：

- `qnaigc_generate_character_refs.py`

适用场景：

- 你已经有真人参考底图
- 想走七牛 / QNAIGC 图生图，生成更适合视频锁人的角色参考图

### 4. 只拼接已下载视频

入口：

- `stitch_downloaded_videos.py`

命令：

```bash
python3 stitch_downloaded_videos.py \
  --video-dir /绝对路径/downloaded_videos \
  --output /绝对路径/final_1min.mp4
```

## 最近成功调用

下面这套是目录时间戳为 `20260713` 的实际成功链路，目标是《磨刀石》竖屏 `9:16`、每段 `15s`、`PhanRouter / SD2.0-fast`、带原生音频、提示词里显式禁止字幕。

已落盘成片：

- `/Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_sd2_asset_audio_ref_verbatim_full_fix3_20260713/modaoshi_sd2_asset_audio_ref_verbatim_full_fix3_1min.mp4`

固定参考资产：

- 场景：`asset://asset-20260713101925-qlgvh`
- 刘婶：`asset://asset-20260713101927-lvn4z`
- 桂花：`asset://asset-20260713101930-wf26w`
- overlay manifest：
  `/Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_asset_overlay_registered_retry2_20260713.json`

先设置：

```bash
export PHANROUTER_API_KEY='你的 PhanRouter / SD2 Key'
```

第 1 段成功调用：

```bash
cd /Users/4paradigm/Downloads/test-main-2

python3 phanrouter_sd2_generate_from_existing.py \
  --source-bundle /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_project_public_refs_audio_run_20260703/modaoshi_script_structured.json \
  --manifest /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_project_public_refs_audio_run_20260703/modaoshi_script_resolved_manifest.json \
  --overlay-manifest /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_asset_overlay_registered_retry2_20260713.json \
  --output-dir /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_sd2_asset_audio_ref_verbatim_probe_seg001_fix3_20260713 \
  --segments 1 \
  --base-url https://cloud.phanthy.com/phanrouter \
  --api-key "$PHANROUTER_API_KEY" \
  --model sd2.0-fast \
  --ratio 9:16 \
  --resolution 720p \
  --duration 15 \
  --generate-audio \
  --include-blocking-ref \
  --require-character-refs \
  --require-scene-ref \
  --download-videos \
  --no-stitch
```

第 2-4 段成功调用：

```bash
cd /Users/4paradigm/Downloads/test-main-2

python3 phanrouter_sd2_generate_from_existing.py \
  --source-bundle /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_project_public_refs_audio_run_20260703/modaoshi_script_structured.json \
  --manifest /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_project_public_refs_audio_run_20260703/modaoshi_script_resolved_manifest.json \
  --overlay-manifest /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_asset_overlay_registered_retry2_20260713.json \
  --output-dir /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_sd2_asset_audio_ref_verbatim_seg234_fix3_20260713 \
  --segments 2-4 \
  --base-url https://cloud.phanthy.com/phanrouter \
  --api-key "$PHANROUTER_API_KEY" \
  --model sd2.0-fast \
  --ratio 9:16 \
  --resolution 720p \
  --duration 15 \
  --generate-audio \
  --include-blocking-ref \
  --require-character-refs \
  --require-scene-ref \
  --download-videos \
  --no-stitch
```

拼接命令：

```bash
python3 stitch_downloaded_videos.py \
  --video-dir /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_sd2_asset_audio_ref_verbatim_full_fix3_20260713/downloaded_videos \
  --output /Users/4paradigm/Downloads/test-main-2/outputs/modaoshi_sd2_asset_audio_ref_verbatim_full_fix3_20260713/modaoshi_sd2_asset_audio_ref_verbatim_full_fix3_1min.mp4
```

## 目录位置

新目录：

- `/Users/4paradigm/Downloads/test-main-2/AI短剧一键生成_关键代码版`

原完整工程：

- `/Users/4paradigm/Downloads/test-main-2`

如果你只想保留这一份精简代码版，直接在这个新目录上继续维护即可。
