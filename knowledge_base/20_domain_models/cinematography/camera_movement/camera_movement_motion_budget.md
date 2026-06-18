---
title: "AI视频运镜运动量预算"
description: "每个短镜头只保留一个主运镜，并根据主体动作复杂度控制镜头运动量，避免 AI 视频运动意图混乱。"
domain: "cinematography"
subdomain: "camera_movement"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "运镜"
  - "运动量"
  - "AI视频"
  - "可读性"
source_refs:
  - "../../../10_verified_sources/records/2026-04-09_youtube_1775722369153.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule"
  - "20_domain_models/cinematography/camera_movement/ai_video_camera_movement_failure_checklist"
  - "20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix"
  - "20_domain_models/cinematography/shot_size/multi_shot_coverage"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# AI视频运镜运动量预算

## 定义

运镜运动量预算是指一个生成单元内只安排一个主镜头运动，并让运镜复杂度低于主体动作复杂度。

## 核心规则

| 主体动作强度 | 推荐运镜 | 原因 |
| --- | --- | --- |
| 低动作：坐着、沉默、注视、思考 | 慢推、轻微焦点变化、固定微动 | 镜头可以承担心理推进 |
| 中动作：起身、转头、递物、走到门口 | 固定、轻微横移、短距离跟随 | 保持动作方向和空间关系清楚 |
| 高动作：奔跑、打斗、摔倒、强风雨中冲入 | 稳定中景/全景、手持轻抖 | 让观众先读懂动作，再感受临场 |
| 多人对话或调度 | 固定镜头、轴线稳定、必要时切镜 | 先保人物关系，不让运镜抢信息 |

## 提示词写法

`单一主运镜: 镜头只做缓慢推近，不叠加摇镜、环绕或变焦。`

`主体动作较强，镜头保持固定中景，只保留轻微手持呼吸感。`

`镜头横向轻微跟随人物两步，运动幅度克制，保持门口和桌面位置关系清楚。`

## 常见失败

- 以为运镜越多越电影，结果主体动作和镜头运动互相抢。
- 在短视频生成里写长距离复杂运镜，模型容易变形或乱切空间。
- 把“手持感”写成剧烈抖动，导致人物脸、手和道具崩坏。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule|动作强度决定镜头稳定度]]
- [[20_domain_models/cinematography/camera_movement/ai_video_camera_movement_failure_checklist|AI视频运镜失败检查表]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]

## 来源

- AI追光《电影级运镜方式解析》
- 大师的AI小灶《AI 视频从塑料感到电影感的秘密--分镜设计》
