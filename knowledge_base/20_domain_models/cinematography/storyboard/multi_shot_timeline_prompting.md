---
title: "多镜头时序 Prompt：复杂剧情拆 3-5 个镜头"
description: "复杂剧情不要塞进一段 prose，拆为按事件顺序排列的 3-5 个镜头，每镜头写运镜、动作表情、空间变化和音频。"
domain: "cinematography"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "分镜"
  - "时序"
  - "Seedance"
  - "剧情视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/seedance_8_element_formula"
  - "20_domain_models/ai_generation_vfx/debugging/seedance_12_issue_debugging"
  - "20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 多镜头时序 Prompt：复杂剧情拆 3-5 个镜头

## 定义

多镜头时序 Prompt 将复杂剧情拆成镜头 1、镜头 2、镜头 3 等节拍，让模型按事件顺序生成，而不是从一段长文本里猜时序。

## 每个镜头的 4 个维度

- 运镜或镜头切换方式。
- 主体动作与表情。
- 位置或空间变化。
- 音频信息。

## 规则

- 3-5 个镜头最稳。
- 不强制写死每段秒数，除非模型明确支持。
- 多主体必须用稳定标签或素材引用。
- 动作具体到肢体和表情，避免“战斗、崩溃、奔跑”这类抽象词。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/seedance_8_element_formula|Seedance 8 要素工程化提示词]]
- [[20_domain_models/ai_generation_vfx/debugging/seedance_12_issue_debugging|Seedance 视频生成 12 类问题诊断]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring|模型版本端点监控：用 GitHub Action 发现官方文档变化]]
