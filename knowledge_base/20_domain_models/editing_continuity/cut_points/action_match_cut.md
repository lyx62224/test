---
title: "动作节点切换"
description: "在动作相近、姿态连续的位置切换镜头，让 AI 片段之间像同一组拍摄镜头。"
domain: "editing_continuity"
subdomain: "cut_points"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "剪辑"
  - "动作切点"
  - "连续性"
  - "分镜"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_storyboard-design-cinematic-video.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV182CNBBEgJ_storyboard-design-cinematic-video.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/cinematography/shot_size/multi_shot_coverage"
  - "20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 动作节点切换

## 定义

动作节点切换是在人物旋转、转头、伸手、行走等连续动作的相近位置切到下一镜头。

## 解决什么问题

解决多个 AI 片段生硬拼接、动作状态突然跳变、镜头之间没有连接逻辑的问题。

## 适用场景

- 人物连续动作跨多个镜头。
- 同一动作需要从不同景别呈现。
- 需要让分镜剪起来顺。

## 操作要点

- 在头部转向一致处切。
- 在姿态和动作方向连续处切。
- 保持主体运动方向、视线方向和空间关系不突然反转。

## 常见失败

- 从完全不同的动作状态硬切。
- 上一镜头动作未完成，下一镜头姿态已经跳到别处。
- 景别变了，但动作方向和轴线也乱了。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule|动作强度决定镜头稳定度]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]]
- [[20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow|三步分镜生成工作流]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]

## 来源

- 大师的AI小灶《AI 视频从塑料感到电影感的秘密--分镜设计》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md`
