---
title: "视觉锚点图"
description: "先生成一张审美完整的核心静帧，用来统一角色、场景、色彩和光影基调。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "分镜"
  - "视觉锚点"
  - "风格统一"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_storyboard-design-cinematic-video.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV182CNBBEgJ_storyboard-design-cinematic-video.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/ai_video_camera_movement_failure_checklist"
  - "20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix"
  - "20_domain_models/cinematography/shot_size/multi_shot_coverage"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow"
unresolved_related_cards:
  - "shot_size_information_task"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 视觉锚点图

## 定义

视觉锚点图是一张作为全片段视觉标准的核心静帧。它先确定角色形象、场景气质、色彩风格和光影基调，后续分镜围绕它展开。

## 解决什么问题

解决 AI 视频常见的角色漂移、风格跑偏、镜头之间像不同作品的问题。

## 适用场景

- 需要连续生成一组镜头。
- 同一个角色要跨多个景别出现。
- 场景、色彩、光影必须保持统一。

## 操作要点

- 先确认一张审美完整的静帧。
- 后续全景、中景、特写都引用同一视觉基调。
- 不要一边生成一边重新发明角色和场景。

## 常见失败

- 没有锚点，导致每个镜头像来自不同片子。
- 锚点只定义角色，没有定义光影和场景气质。
- 锚点图本身审美不稳定，后续越生成越偏。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/ai_video_camera_movement_failure_checklist|AI视频运镜失败检查表]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow|三步分镜生成工作流]]

## 来源

- 大师的AI小灶《AI 视频从塑料感到电影感的秘密--分镜设计》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md`
