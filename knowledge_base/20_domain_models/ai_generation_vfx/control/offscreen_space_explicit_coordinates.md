---
title: "画外空间坐标显化"
description: "把前方、背景、画外等隐含空间关系改成画面中心、人物右侧、背景深处等明确坐标。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"空间关系\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"画外空间\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"坐标化\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite"
  - "20_domain_models/ai_generation_vfx/control/semantic_ambiguity_specific_action_rewrite"
  - "20_domain_models/ai_generation_vfx/control/参考图惯性利用与对抗"
  - "20_domain_models/cinematography/composition/composition_position_prompt_explicit_control"
  - "20_domain_models/scene_space/environment/object_presence_interference_control"
related_domains:
  - "scene_space"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 画外空间坐标显化

## 定义

画外空间坐标显化，是把“前方”“背景”“画外”等人类默认能理解的空间关系，改写成模型可执行的画面坐标和主体坐标。

## 解决什么问题

解决参考图中人物朝向、画外空间和目标物位置被模型重新解释的问题。模型可能把人物左侧画外空间也当作“前方”。

## 操作要点

- 用画面中心、画面右侧、背景深处等绝对坐标。
- 同时说明主体朝向和目标物位置。
- 参考图已有朝向惯性时，要显式对抗或利用。
- 避免只写“前方有佛像”。

## 提示词写法

`巨大佛像位于画面中心背景深处，人物背对镜头站在画面左下，头部轻微转向画面中心佛像，而不是看向画面外。`

## 常见误区

- 使用“前方”但没有定义是谁的前方。
- 忽略参考图人物原始朝向。
- 只靠剧情逻辑，不给可见空间坐标。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite|动作强度降级改写]]
- [[20_domain_models/ai_generation_vfx/control/semantic_ambiguity_specific_action_rewrite|语义歧义具体化改写]]
- [[20_domain_models/ai_generation_vfx/control/参考图惯性利用与对抗|参考图惯性利用与对抗]]
- [[20_domain_models/cinematography/composition/composition_position_prompt_explicit_control|构图位置显性化提示词]]
- [[20_domain_models/scene_space/environment/object_presence_interference_control|客体存在感与干扰控制]]
- [[20_domain_models/scene_space|scene_space]]

## 来源

- 何止维《新手必看！一个能快速修正提示词的写作思路》
