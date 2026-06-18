---
title: "高干扰动作删除法"
description: "删除会抢占模型注意力的强动作，让空间关系、主体朝向和核心目标重新获得执行权重。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"强动作\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"干扰删除\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词修正\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"权重竞争\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite"
  - "20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/ai_generation_vfx/control/冲突检测与折中预测"
  - "20_domain_models/ai_generation_vfx/control/词强度分级法"
related_domains:
  - "blocking_staging_action"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 高干扰动作删除法

## 定义

高干扰动作删除法，是识别并删除“捧起、合十、抬头”等会强烈吸引模型注意力的动作，避免模型为了展示这些动作牺牲空间关系和身体结构。

## 解决什么问题

解决提示词写得详细但结果不对的问题。模型不是理解剧本，而是在竞争性抓取强信号；强动作过多时，弱空间关系会被压掉。

## 操作要点

- 找出最容易视觉化、最强动作化的词。
- 判断该动作是否服务核心目标。
- 不服务时删除，而不是继续补更多解释。
- 删除后保留核心姿态或空间关系。

## 提示词写法

`删除“双手捧起”这类高干扰动作，只保留人物面对背景佛像、身体克制停顿、轻微转头凝视。`

## 常见误区

- 发现不听话后继续加词，反而制造更多强信号。
- 把所有动作都保留，期待模型自动理解优先级。
- 删除动作后没有保留核心目标。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite|动作强度降级改写]]
- [[20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates|画外空间坐标显化]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/ai_generation_vfx/control/冲突检测与折中预测|冲突检测与折中预测]]
- [[20_domain_models/ai_generation_vfx/control/词强度分级法|词强度分级法]]
- [[20_domain_models/blocking_staging_action|blocking_staging_action]]

## 来源

- 何止维《新手必看！一个能快速修正提示词的写作思路》
