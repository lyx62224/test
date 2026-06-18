---
title: "动作强度降级改写"
description: "把抬头、捧起等高幅度动作改成转头、停顿等低强度动作，降低模型为展示动作付出的构图代价。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"动作强度\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词改写\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"生成稳定性\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"AI视频\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/high_interference_action_deletion"
  - "20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates"
  - "20_domain_models/ai_generation_vfx/control/词强度分级法"
  - "20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy"
  - "20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule"
related_domains:
  - "blocking_staging_action"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 动作强度降级改写

## 定义

动作强度降级改写，是把高幅度、高能量、需要明显展示的动作改成低幅度、低干扰动作，让模型更容易保留空间和身体结构。

## 解决什么问题

解决“抬头”这类动作让模型强行展示面部，破坏背影、朝向或空间关系的问题。

## 操作要点

- 高强度动作：抬头、捧起、俯身参拜、大幅转身。
- 低强度替代：转头、停顿、轻微侧身、视线停留。
- 降级后明确动作目的，例如看向佛像而非展示脸。
- 和镜头稳定策略配合使用。

## 提示词写法

`把“抬头望向佛像”改为“身体保持背向镜头，头部轻微转向画面中心的佛像，动作克制且幅度小”。`

## 常见误区

- 动作降级后仍然加入多个强动作。
- 用抽象词“克制”替代具体低幅度动作。
- 忘记说明主体朝向和空间坐标。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/high_interference_action_deletion|高干扰动作删除法]]
- [[20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates|画外空间坐标显化]]
- [[20_domain_models/ai_generation_vfx/control/词强度分级法|词强度分级法]]
- [[20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy|核心动作与辅助动作层级]]
- [[20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule|动作强度决定镜头稳定度]]
- [[20_domain_models/blocking_staging_action|blocking_staging_action]]

## 来源

- 何止维《新手必看！一个能快速修正提示词的写作思路》
