---
title: "原生音频提示：环境音、定向音效、对白、完整音景分层"
description: "Veo、Kling、HappyHorse、Wan 等支持音频或口型能力的模型，需要把声音写成独立层，而不是附在画面描述末尾。"
domain: "sound_music"
subdomain: "prompting"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "原生音频"
  - "Dialogue"
  - "Audio"
  - "音画同步"
  - "视频模型"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/character_performance/performance/emotion_externalization_prompting"
  - "20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting"
  - "20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 原生音频提示：环境音、定向音效、对白、完整音景分层

## 定义

原生音频提示把声音拆成可执行层级：环境音底噪、定向音效、对白与环境、完整音景。不同模型需要不同标签或触发短语。

## 方法

- Veo：显式写 Dialogue: 和 Audio:。
- Kling：在 Audio & Style 层写对白、音效和音乐。
- HappyHorse：用 with X audible / speaking English at natural pace 激活音频路径。
- Wan：Sound 段是数字人和口型同步的关键。

## 常见失败

- 只写“有音乐”，没有说明来源、节奏和是否画内声。
- 对白过长，超过短视频模型可稳定生成范围。
- 没有把声音与动作事件绑定。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/character_performance/performance/emotion_externalization_prompting|情绪外化：把心理状态写成可见身体线索]]
- [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring|模型版本端点监控：用 GitHub Action 发现官方文档变化]]
