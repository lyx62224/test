---
title: "高信号短提示词迭代"
description: "先用极简提示词验证主体和风格方向，再按失败点逐条追加修正，避免第一轮就引入互相冲突的生成信号。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "提示词迭代"
  - "高信号"
  - "短提示词"
  - "A/B测试"
source_refs:
  - "../../../10_verified_sources/records/2026-06-01_x_2060944188150087769_gpt-image2-portrait-subtractive-prompts.verified.md"
  - "../../../../web/raw/2026-06-01_x_2060944188150087769_gpt-image2-portrait-subtractive-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/gpt_image2_subtractive_portrait_prompting"
  - "20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule"
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
created_at: "2026-06-01"
updated_at: "2026-06-01"
---

# 高信号短提示词迭代

## 定义

高信号短提示词迭代，是用最少字段先锁定生成方向，再根据首轮结果的具体问题逐条追加修正，而不是在第一轮提示词里塞满所有想法。

## 流程

1. 写一条短提示词，只包含主体、情绪、风格、光影和质感。
2. 生成首轮图像。
3. 只诊断一个主要失败点。
4. 追加一句对应修正。
5. 重复迭代，直到画面稳定。

## 失败点与修正句

| 失败点 | 修正句 |
| --- | --- |
| 脸太假 | `realistic skin texture` |
| 光太硬 | `natural soft lighting` |
| 画面太网红 | `commercial editorial style` |
| 背景太乱 | `minimal clean background` |

## 适用场景

- GPT-image2 人像写真。
- 同一个主体需要快速 A/B 不同风格。
- 长提示词导致画面脏、假、锐、塑料。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/gpt_image2_subtractive_portrait_prompting|GPT-image2 人像提示词做减法]]
- [[20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule|明确目标短提示词规则]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]
