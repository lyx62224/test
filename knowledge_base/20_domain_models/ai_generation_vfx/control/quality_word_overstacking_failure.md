---
title: "质量词堆叠导致过度完成"
description: "在 GPT-image2 人像提示词中重复堆叠质量词，容易让画面过度锐化、过度精修并增强 AI 后期味。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "质量词"
  - "过度锐化"
  - "AI后期味"
  - "失败模式"
source_refs:
  - "../../../10_verified_sources/records/2026-06-01_x_2060944188150087769_gpt-image2-portrait-subtractive-prompts.verified.md"
  - "../../../../web/raw/2026-06-01_x_2060944188150087769_gpt-image2-portrait-subtractive-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/gpt_image2_subtractive_portrait_prompting"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
created_at: "2026-06-01"
updated_at: "2026-06-01"
---

# 质量词堆叠导致过度完成

## 定义

质量词堆叠导致过度完成，是指在 GPT-image2 人像提示词中同时使用大量 `ultra realistic`、`photorealistic`、`highly detailed`、`8k`、`masterpiece`、`best quality`、`sharp focus` 等词，使模型把画面做得过度精修，而不是更真实。

## 失败表现

- 皮肤细节被过度强调。
- 人脸像 3D 渲染或精修广告图。
- 光影和边缘过度锐化。
- 胶片颗粒、毛孔和高清细节互相叠加，产生脏噪点。
- 画面看似完成度高，但不像真实摄影。

## 修正方法

- 删除重复质量词，只保留一个核心画面方向。
- 用“干净真实摄影质感”“专业编辑肖像”“自然柔和光影”等审美目标替代质量词堆叠。
- 如果脸假，只加一个针对性修正，例如 `realistic skin texture`。
- 如果光影硬，只加 `natural soft lighting`。
- 如果背景乱，只加 `minimal clean background`。

## 判断标准

当提示词里的质量词数量超过人物、情绪、风格和光影信息时，应优先删词，而不是继续加词。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/gpt_image2_subtractive_portrait_prompting|GPT-image2 人像提示词做减法]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
