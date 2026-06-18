---
title: "主体跟随式镜头锁定"
description: "镜头运动围绕主体展开，保持同速、同向、焦距稳定或渐进慢推，让主体始终是画面执行中心。"
domain: "cinematography"
subdomain: "camera_movement"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "跟拍"
  - "主体锁定"
  - "运镜"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/blocking_staging_action/action/core_action_priority"
  - "20_domain_models/cinematography/camera_movement/camera_movement_motion_budget"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/cinematography/camera_movement/slow_dolly_in_focus"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 主体跟随式镜头锁定

## 定义

主体跟随式镜头锁定，是让镜头运动始终围绕主体展开：主体向左，镜头同速同向；主体保持核心动作，镜头可从全身慢慢推到近景。

## 解决什么问题

解决“镜头动一动”“画面拉近点”这类模糊运镜指令导致的镜头乱跑、主体丢失、焦点漂移。

## 操作步骤

- 明确主体运动方向和速度。
- 明确镜头是否同速同向跟随。
- 明确焦距固定还是缓慢推进。
- 明确主体在画面中的位置，例如中心或三分线。

## 提示词写法

```text
镜头与向左行走的女人同速向左移动，焦距固定，主体始终位于画面中心，背景缓慢滑过但不抢主体。
```

或：

```text
镜头从全身跟拍缓慢推至面部近景，女人保持向左行走的核心动作，主体位置稳定，镜头运动平滑克制。
```

## 常见失败

- 只写“运镜自然”。
- 镜头方向和主体方向不一致。
- 主体动作已经复杂，还叠加复杂推拉摇移。
- 没有规定主体在画面中的位置。

## 关联知识

- [[20_domain_models/blocking_staging_action/action/core_action_priority|核心动作优先法]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_motion_budget|AI视频运镜运动量预算]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/cinematography/camera_movement/slow_dolly_in_focus|慢速推近建立情绪焦点]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
