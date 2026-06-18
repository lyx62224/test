---
title: "AI 对话镜头 180 度轴线规则"
description: "在双人对话和过肩反打中固定角色左右位置，避免镜头跨轴导致人物互换、空间关系混乱。"
domain: "editing_continuity"
subdomain: "cut_points"
type: "principle"
status: "verified"
confidence: "medium"
tags:
  - "轴线"
  - "对话"
  - "过肩反打"
  - "空间连续性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a15747d_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a15747d_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/back_follow_side_face_reveal"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/cinematography/shot_size/medium_shot_social_narrative"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/cut_points/thirty_degree_cut_rule_ai_video"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# AI 对话镜头 180 度轴线规则

## 定义

180 度轴线规则，是在双人对话中固定两名角色的左右位置和视线方向，让镜头切换时观众始终知道谁在左、谁在右、谁看向谁。

## 解决什么问题

AI 视频生成对空间连续性不稳定，如果提示词写“镜头从左侧绕到右侧”，模型容易让两个人突然互换位置，观众会觉得空间跳乱。

## 操作要点

- 在提示词里固定角色 A 和角色 B 的左右位置。
- 对话开始可以用双人中景建立空间。
- 深入交流时再切过肩反打或主观视角。
- 不要在同一组对话里让镜头跨过人物连线的另一侧。

## 提示词写法

`双人中景，角色A始终位于画面左侧，角色B始终位于画面右侧，两人面对面交谈；后续过肩反打仍保持左右关系不变，不跨越180度轴线。`

## 常见误区

- 只写“过肩反打”，没有锁定左右位置。
- 镜头绕到另一侧，人物空间关系突然反转。
- 每个镜头重新描述站位，导致 AI 重新安排人物。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/back_follow_side_face_reveal|背面跟拍侧脸揭示]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/cinematography/shot_size/medium_shot_social_narrative|中景建立叙事和社交关系]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/cut_points/thirty_degree_cut_rule_ai_video|AI 视频 30 度切换法则]]

## 来源

- 会AI的猫《ai视频画面怎么才能出片？》
