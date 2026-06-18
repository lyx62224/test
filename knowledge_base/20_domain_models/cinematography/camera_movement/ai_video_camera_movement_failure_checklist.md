---
title: "AI视频运镜失败检查表"
description: "检查运镜是否缺少目的、运动过载、空间锚点丢失、动作不可读或与情绪方向冲突。"
domain: "cinematography"
subdomain: "camera_movement"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "运镜"
  - "质检"
  - "AI视频"
  - "失败检查"
source_refs:
  - "../../../10_verified_sources/records/2026-04-09_youtube_1775722369153.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV182CNBBEgJ_ai-video-plastic-to-cinematic-storyboard.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule"
  - "20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix"
  - "20_domain_models/cinematography/camera_movement/camera_movement_motion_budget"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# AI视频运镜失败检查表

## 定义

AI 视频运镜失败检查表用于交付前判断镜头运动是否真的服务叙事，而不是让画面变乱、变假或像随机动画。

## 检查项

| 检查问题 | 失败表现 | 修正方向 |
| --- | --- | --- |
| 镜头为什么动？ | 只写“电影感运镜” | 补上情绪、空间或信息目的 |
| 一个镜头有几个主运动？ | 推、拉、环绕、摇镜同时出现 | 保留一个主运镜 |
| 主体动作是否可读？ | 手、脚、道具、门口位置看不清 | 降低镜头运动量，改固定或轻微跟随 |
| 空间锚点还在吗？ | 门、桌、窗、人物关系漂移 | 重复门框、桌面、道具、视线方向 |
| 运镜和情绪一致吗？ | 压抑场面用了轻快大幅环绕 | 改固定、慢推、窄幅移动 |
| AI 是否容易变形？ | 快速旋转、复杂变焦、长距离穿越 | 拆分镜头或降低运动幅度 |
| 画面是否太干净？ | 稳定但像静态样片 | 加入焦点呼吸、光源变化、轻微手持或环境干扰 |

## 提示词修正句

`镜头运动克制，只保留一个主运镜。`

`固定镜头，加入轻微焦点呼吸和环境光变化，不做额外推拉。`

`主体动作优先清楚可读，摄像机只轻微跟随，不叠加环绕或变焦。`

## 常见失败

- 把失败都归因于模型，不检查提示词里的运动冲突。
- 为了避免乱动而完全静止，但没有微动作、焦点或光源变化。
- 多镜头之间不保留动作节点，导致剪辑跳变。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule|动作强度决定镜头稳定度]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_motion_budget|AI视频运镜运动量预算]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]

## 来源

- AI追光《电影级运镜方式解析》
- 大师的AI小灶《AI 视频从塑料感到电影感的秘密--分镜设计》
- Xuan酱《5大技巧，让你的AI视频更真实！》
