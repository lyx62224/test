---
title: "提示词长度随参考图复杂度调整"
description: "根据参考图复杂度和歧义风险决定提示词长短，简单目标短写，复杂层次展开写。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"复杂度\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"图生视频\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"生成控制\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule"
  - "20_domain_models/ai_generation_vfx/control/strong_weak_prompt_weight_pairing"
related_domains:
  - "cinematography"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 提示词长度随参考图复杂度调整

## 定义

提示词长度不是越长越好，也不是越短越稳，而是由参考图复杂度、目标明确度和画面歧义风险决定。

## 解决什么问题

解决新手在复杂画面里只写主体动作，导致前景、背景、光感和细节随机生成的问题；也避免简单画面被长提示词污染。

## 操作要点

- 画面简单、目标明确、动作单一时，用一句话短写。
- 画面层次复杂、主体动作复杂、背景容易误读时，必须展开写。
- 展开不是堆词，而是分别约束构图、背景动态、主体动作、光感和强弱词。
- 如果背景已被大光圈虚化且不参与叙事，不需要把背景写长。

## 提示词写法

`参考图复杂：前景、主体、背景、光线、构图各写一层；参考图简单：只写主体目标和必要动作。`

## 常见误区

- 用“短提示词”处理复杂群像或复杂景深。
- 用长提示词重复描述简单目标，增加误执行风险。
- 只描述主体，不约束背景元素的生成概率。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition|复杂画面层级提示词拆分]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule|明确目标短提示词规则]]
- [[20_domain_models/ai_generation_vfx/control/strong_weak_prompt_weight_pairing|强词弱词配合控制]]
- [[20_domain_models/cinematography|cinematography]]

## 来源

- 何止维《想要画面具有层次感，提示词是写多还是少？》
