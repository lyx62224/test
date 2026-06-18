---
title: "主体-客体优先级调度"
description: "为背景客体和互动客体制定动作边界，让它们配合主体而不是抢夺镜头注意力。"
domain: "blocking_staging_action"
subdomain: "action"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "场面调度"
  - "客体调度"
  - "主体优先"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_anchor"
  - "20_domain_models/blocking_staging_action/action/core_action_priority"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/scene_space/environment/类型片场景符号建立人物地位"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 主体-客体优先级调度

## 定义

主体-客体优先级调度，是在一个镜头里给非主体元素制定明确动作边界：背景客体只提供环境，互动客体只轻微回应主体，不承担新的核心戏份。

## 解决什么问题

解决 AI 视频里配角、车辆、路人、道具突然抢镜，导致主体动作被打断、画面目标不清的问题。

## 操作步骤

- 把客体分成两类：背景客体和互动客体。
- 背景客体：静止、缓慢、虚化、低对比，不产生强动作。
- 互动客体：只做与主体有关的小动作，例如看向主体、递出物品、轻微避让。
- 每个客体动作都必须回答：它如何服务主体？

## 提示词写法

```text
主体是向左行走的女人。背景建筑保持静止，路人缓慢移动且不抢镜；花摊小贩只轻抬手递花并看向主体，动作幅度克制；出租车驶过后，路人轻微侧身避让，所有客体反应都围绕主体行走展开。
```

## 常见失败

- 客体动作写得比主体更强。
- 路人、车、动物同时大幅运动。
- 互动客体没有和主体建立视线、方向或动作关系。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_anchor|绝对主体锚定法]]
- [[20_domain_models/blocking_staging_action/action/core_action_priority|核心动作优先法]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/scene_space/environment/类型片场景符号建立人物地位|类型片场景符号建立人物地位]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
