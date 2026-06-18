---
title: "Seedance 视频生成 12 类问题诊断"
description: "将人物 ID 漂移、字幕、水印、风格漂移、延长跳变、双胞胎、画质劣化、音频问题等归为可定位根因的诊断表。"
domain: "ai_generation_vfx"
subdomain: "debugging"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Seedance"
  - "debugging"
  - "问题诊断"
  - "修复提示词"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/seedance_8_element_formula"
  - "20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# Seedance 视频生成 12 类问题诊断

## 诊断范围

12 类常见问题包括：人物 ID 漂移、视频中出现字幕、Logo/水印、风格漂移、延长视频跳变、双胞胎、延长后画质劣化、特效不符合预期、参考人物过多、结尾噪音、中文发音不准、音色参考不准。

## 方法

- 先按症状归类，不直接重写 prompt。
- 每类问题对应根因：参考图混用、文字污染、主体定义不清、续写误差、素材过多、音频提示缺失等。
- 修复要同时包含素材建议、提示词改写和必要后期处理。

## 价值

把“效果不对”变成可复盘的工程问题，适合企业项目积累问题库。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/seedance_8_element_formula|Seedance 8 要素工程化提示词]]
- [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]]
