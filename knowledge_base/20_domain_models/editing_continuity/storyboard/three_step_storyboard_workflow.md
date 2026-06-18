---
title: "三步分镜生成工作流"
description: "先定视觉锚点，再生成多景别分身，最后通过电影级转场让 AI 视频摆脱单镜头感。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "分镜"
  - "AI视频"
  - "工作流"
  - "多景别"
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
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 三步分镜生成工作流

## 定义

三步分镜生成工作流包括：定基调生成视觉锚点图、围绕锚点输出多景别分镜、再让镜头通过转场和动作关系动起来。

## 解决什么问题

解决 AI 视频只有一个枯燥镜头、没有镜头组、缺少剪辑节奏和电影感的问题。

## 步骤 1：视觉锚点图

先确定一张核心静帧，锁定角色、场景、色彩、光影和审美方向。

## 步骤 2：多景别分身

围绕同一锚点生成全景、中景、近景、特写等镜头，让每个景别承担不同信息任务。

## 步骤 3：电影级转场

用动作节点、视线方向、空间方向或镜头运动连接片段，让多个 AI 片段像一组镜头，而不是素材拼贴。

## 常见失败

- 没有锚点就直接生成多段，角色和风格漂移。
- 多景别只是随机远近变化，没有信息分工。
- 转场只追求炫技，没有动作和空间连续性。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/ai_video_camera_movement_failure_checklist|AI视频运镜失败检查表]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]

## 来源

- 大师的AI小灶《AI 视频从塑料感到电影感的秘密--分镜设计》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.md`
