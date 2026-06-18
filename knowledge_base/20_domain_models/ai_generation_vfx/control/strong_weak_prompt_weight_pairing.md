---
title: "强词弱词配合控制"
description: "用强词负责主权重控制，弱词负责补充感觉和节奏，避免提示词只有情绪没有执行。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"强词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"弱词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"权重\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition"
  - "20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule"
  - "20_domain_models/ai_generation_vfx/control/词强度分级法"
related_domains:
  - "blocking_staging_action"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 强词弱词配合控制

## 定义

强词弱词配合控制，是让参数化、可视觉化、可执行的强词负责主权重控制，让感觉词、节奏词和氛围词作为补充说明。

## 解决什么问题

解决提示词只有“高级、氛围、质感”等弱词，模型无法稳定执行的问题；也避免所有词都写成强约束导致画面僵硬。

## 操作要点

- 背景层：强词控制体积光、雾、密集细雨等可见要素，弱词补充沉浸感。
- 主体层：强词精准描述动作和道具，弱词补充神态、气质和节奏。
- 强词先稳定结构，弱词再提升感觉。
- 不要让弱词替代空间、动作和光影约束。

## 提示词写法

`强词：背景体积光、细密小雨、主体持刀、手臂机械结构；弱词：沉浸、压迫、克制、缓慢节奏。`

## 常见误区

- 把所有感觉词当成可执行指令。
- 强词过多且互相冲突。
- 弱词没有对应的可见画面支点。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition|复杂画面层级提示词拆分]]
- [[20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity|提示词长度随参考图复杂度调整]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule|明确目标短提示词规则]]
- [[20_domain_models/ai_generation_vfx/control/词强度分级法|词强度分级法]]
- [[20_domain_models/blocking_staging_action|blocking_staging_action]]

## 来源

- 何止维《想要画面具有层次感，提示词是写多还是少？》
