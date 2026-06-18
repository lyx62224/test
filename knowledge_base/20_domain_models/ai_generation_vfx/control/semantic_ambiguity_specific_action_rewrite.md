---
title: "语义歧义具体化改写"
description: "把参拜、前方、虔诚等可多解词改成更具体的文化动作、空间坐标或可见姿态。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"语义歧义\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词改写\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"具体化\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"AI视频\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite"
  - "20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/ai_generation_vfx/control/冲突检测与折中预测"
  - "20_domain_models/ai_generation_vfx/control/视觉化程度评估法"
related_domains:
  - "scene_space"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 语义歧义具体化改写

## 定义

语义歧义具体化改写，是把模型可多解的词换成更具体、更有视觉模板的词，例如把“参拜”改成“拜佛”，把“前方”改成画面坐标。

## 解决什么问题

解决模型按概率关系自由解释抽象词，结果看似符合提示词但不符合创作者脑内画面的问题。

## 操作要点

- 抽象情绪词要落到可见姿态。
- 多义动作要换成更明确动作。
- 相对方向要换成画面坐标或主体坐标。
- 文化动作可用更稳定模板降低随机性。

## 提示词写法

`把“参拜前方佛像”改成“人物背对镜头，面向画面中心深处的巨大佛像，双手合十后做拜佛动作”。`

## 常见误区

- 以为人能理解的词，模型也能按同一逻辑理解。
- 用“前方”“旁边”等相对词但不定义参照物。
- 只加解释，不替换歧义词。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite|动作强度降级改写]]
- [[20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates|画外空间坐标显化]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/ai_generation_vfx/control/冲突检测与折中预测|冲突检测与折中预测]]
- [[20_domain_models/ai_generation_vfx/control/视觉化程度评估法|视觉化程度评估法]]
- [[20_domain_models/scene_space|scene_space]]

## 来源

- 何止维《新手必看！一个能快速修正提示词的写作思路》
