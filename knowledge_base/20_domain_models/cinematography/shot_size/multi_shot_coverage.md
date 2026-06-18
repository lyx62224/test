---
title: "多景别覆盖"
description: "用全景、中景、特写分别承担空间、动作和情绪任务，避免 AI 视频停留在单一镜头。"
domain: "cinematography"
subdomain: "shot_size"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "景别"
  - "分镜"
  - "全景"
  - "中景"
  - "特写"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_storyboard-design-cinematic-video.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV182CNBBEgJ_storyboard-design-cinematic-video.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/cinematography/camera_movement/spatial_relationship_camera_movement_rule"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 多景别覆盖

## 定义

多景别覆盖是围绕同一场景生成不同景别：全景交代空间，中景推进动作，特写集中情绪。

## 解决什么问题

解决 AI 视频像会动的单帧图、缺少节奏层次、情绪没有递进的问题。

## 适用场景

- 人物处在明确环境中。
- 动作和情绪都需要被表达。
- 单一远景或单一特写无法讲清楚内容。

## 操作要点

- 远景/全景：建立环境和人物处境。
- 中景：展示动作、关系和状态。
- 特写：放大情绪、表情或关键细节。

## 常见失败

- 只生成一个景别，导致视频像 PPT。
- 景别变化没有信息分工，只是随机拉近拉远。
- 特写缺少情绪点，全景缺少空间信息。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule|动作强度决定镜头稳定度]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/cinematography/camera_movement/spatial_relationship_camera_movement_rule|空间关系决定运镜方向]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]

## 来源

- 大师的AI小灶《AI 视频从塑料感到电影感的秘密--分镜设计》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md`
