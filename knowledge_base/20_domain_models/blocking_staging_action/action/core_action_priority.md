---
title: "核心动作优先法"
description: "一个 AI 视频镜头先确定唯一核心动作，再添加围绕核心动作服务的辅助动作，避免动作互相争夺注意力。"
domain: "blocking_staging_action"
subdomain: "action"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "动作设计"
  - "核心动作"
  - "辅助动作"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_anchor"
  - "20_domain_models/blocking_staging_action/action/subject_object_priority_staging"
  - "20_domain_models/character_performance/performance/idle_micro_action_alive_feel"
  - "20_domain_models/cinematography/camera_movement/camera_movement_motion_budget"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 核心动作优先法

## 定义

核心动作优先法，是在一个镜头中只设置一个主动作，把其他动作都降级为辅助动作。核心动作决定镜头目标，辅助动作只增加真实感、情绪或细节。

## 解决什么问题

解决 prompt 同时要求走路、打招呼、看东西、拿花、回头等多个主动作，导致模型不知道应该执行哪个动作的问题。

## 操作步骤

- 先写核心动作，例如“女人向左走路”。
- 再加 1-3 个小幅辅助动作，例如“手轻抚发丝”“脚步匀速”“头部偶尔侧转”。
- 辅助动作不能改变核心方向和镜头目标。
- 主体动作复杂时，镜头运动要更稳定。

## 提示词写法

```text
核心动作：女人沿街道向左匀速行走。
辅助动作：手轻抚发丝，脚步保持匀速，头部偶尔轻微侧转观察街边。
不要加入打招呼、突然停下、拿起物品等新的核心动作。
```

## 常见失败

- 同时写多个核心动作。
- 辅助动作幅度过大，变成第二主动作。
- 镜头运动也很复杂，和主体动作互相抢注意力。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_anchor|绝对主体锚定法]]
- [[20_domain_models/blocking_staging_action/action/subject_object_priority_staging|主体-客体优先级调度]]
- [[20_domain_models/character_performance/performance/idle_micro_action_alive_feel|待机微动作制造活人感]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_motion_budget|AI视频运镜运动量预算]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
