---
title: "GPT-image2 人像提示词做减法"
description: "GPT-image2 人像生成更适合极简高信号提示词，不宜直接套用适合 Nano Banana 的长提示词堆叠。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "GPT-image2"
  - "人像生图"
  - "短提示词"
  - "模型适配"
source_refs:
  - "../../../10_verified_sources/records/2026-06-01_x_2060944188150087769_gpt-image2-portrait-subtractive-prompts.verified.md"
  - "../../../../web/raw/2026-06-01_x_2060944188150087769_gpt-image2-portrait-subtractive-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule"
  - "20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
created_at: "2026-06-01"
updated_at: "2026-06-01"
---

# GPT-image2 人像提示词做减法

## 定义

GPT-image2 人像提示词做减法，是指在 GPT-image2 生成人像时，不把所有摄影参数、质量词和质感词一次性塞入 prompt，而是用少量高信号字段传达主体、情绪、风格、光影和画面质感。

## 解决什么问题

解决长提示词在 GPT-image2 上导致的人像塑料感、过度锐化、假胶片颗粒、AI 摄影棚感和质感不统一。

## 方法

- 将提示词压缩到人物主体、情绪姿态、风格锚点、光影质感四类信号。
- 用“商业杂志编辑肖像”“专业人像写真”“自然柔和光线”“干净专业摄影风格”等整体方向词替代密集参数。
- 不直接套用 Nano Banana 式长提示词。
- 第一轮先短写，观察失败点后只追加一个针对性修正。

## 提示词模板

中文：

`商业杂志编辑肖像照，展现 {主体} 的形象，营造 {氛围/姿势} 的氛围，采用自然柔和的光线，呈现干净专业的摄影风格，展现真实的皮肤质感。`

英文：

`Commercial magazine editorial portrait of {subject}, {mood / pose}, natural soft lighting, clean professional photography style, realistic skin texture.`

## 常见误区

- 把 `8k`、`masterpiece`、`best quality` 当成真实感来源。
- 同时写过多镜头、胶片、颗粒、光圈和浅景深参数。
- 为了显得专业，把一个人像需求写成互相冲突的质感清单。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule|明确目标短提示词规则]]
- [[20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity|提示词长度随参考图复杂度调整]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
