---
title: "调度四要素匹配情绪"
description: "用主体位置、朝向、运动方向和摄像机运镜共同服务情绪表达，避免 AI 视频只让人物机械移动。"
domain: "blocking_staging_action"
subdomain: "staging"
type: "concept"
status: "needs_review"
confidence: "low"
tags:
  - "场面调度"
  - "人物调度"
  - "运动方向"
  - "情绪表达"
source_refs:
  - "../../10_verified_sources/records/2026-05-27_xiaohongshu_unknown_9Fuof1TcFAE_director-staging-three-techniques.verified.md"
  - "../../../web/raw/2026-05-27_xiaohongshu_unknown_9Fuof1TcFAE_director-staging-three-techniques.md"
related_cards:
  - "20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy"
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix"
  - "20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation"
  - "20_domain_models/cinematography/camera_movement/spatial_relationship_camera_movement_rule"
related_domains:
  - "cinematography"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 调度四要素匹配情绪

## 定义

调度四要素匹配情绪，是把主体位置、朝向、运动方向和摄像机运镜看成一个整体，让画面运动服务当前情绪，而不是只让角色随机走动。

## 解决什么问题

解决 AI 视频里人物在动、镜头也在动，但运动没有情绪目的的问题。调度要让观众感到靠近、疏离、压迫、逃离、对抗或犹豫。

## 操作要点

- 主体位置：先定人物在画面中的权力位置和距离。
- 朝向：用面对、背对、侧对表达关系状态。
- 运动方向：用靠近、远离、横移、进入遮挡表达情绪变化。
- 摄像机运镜：跟随、推进、后退、环绕都要和人物运动形成同一情绪意图。

## 提示词写法

`blocking and camera movement are designed together: the subject starts at frame left, turns away from the other character, walks slowly toward the dark doorway, camera tracks laterally at the same speed, creating restrained separation`

## 常见误区

- 只写“电影感调度”，没有位置、朝向、方向和运镜。
- 人物运动和镜头运动互相抵消，情绪变模糊。
- 调度太复杂，8 秒短视频里执行不稳定。

## 关联知识

- [[20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy|核心动作与辅助动作层级]]
- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]]
- [[20_domain_models/cinematography/camera_movement/spatial_relationship_camera_movement_rule|空间关系决定运镜方向]]
- [[20_domain_models/cinematography|cinematography]]

## 来源

- 小红书《做AI视频必备！大导演常用的3大调度技巧...》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_unknown_9Fuof1TcFAE_director-staging-three-techniques.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_unknown_9Fuof1TcFAE_director-staging-three-techniques.md`
