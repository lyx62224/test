---
title: "明确目标短提示词规则"
description: "当参考图目标单一、动作少且背景弱化时，用短提示词保留稳定性，不额外引入干扰。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"短提示词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"目标明确\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"稳定生成\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"图生视频\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor"
  - "20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition"
  - "20_domain_models/ai_generation_vfx/control/local_edit_boundary_control"
  - "20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity"
  - "20_domain_models/cinematography/composition/背景柔焦分离法"
related_domains:
  - "cinematography"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 明确目标短提示词规则

## 定义

明确目标短提示词规则，是在画面目标极清楚、人物不需要复杂动作、背景已经弱化时，用短提示词完成图生视频控制。

## 解决什么问题

解决明明参考图已经稳定，却因为写太多补充信息而引入额外动作、额外主体或背景误执行的问题。

## 操作要点

- 人物没有动作，只要静态氛围时，不需要长写。
- 背景被大光圈景深虚化时，不必展开背景细节。
- 前景只有人物身体局部且不容易产生歧义时，短写更稳。
- 短提示词仍要保留唯一目标和关键运动。

## 提示词写法

`保持人物静止，只让衣摆和环境微动，维持原图光影和景深。`

## 常见误区

- 为了显得专业，把简单目标写成复杂动作链。
- 对虚化背景追加大量细节，导致背景重新抢戏。
- 短提示词省掉核心目标。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor|绝对主体注意力锚定]]
- [[20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition|复杂画面层级提示词拆分]]
- [[20_domain_models/ai_generation_vfx/control/local_edit_boundary_control|局部编辑边界控制]]
- [[20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity|提示词长度随参考图复杂度调整]]
- [[20_domain_models/cinematography/composition/背景柔焦分离法|背景柔焦分离法]]
- [[20_domain_models/cinematography|cinematography]]

## 来源

- 何止维《想要画面具有层次感，提示词是写多还是少？》
