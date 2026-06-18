---
title: "摄影镜头 Schema：景别、机位、焦段、构图、运镜目的"
description: "把镜头语言拆成可组合字段，并要求每个镜头参数服务明确的叙事或情绪目的。"
domain: "cinematography"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "摄影"
  - "镜头语言"
  - "运镜"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69218639_cinematic-storyboard-7-methods.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix"
  - "20_domain_models/cinematography/shot_size/shot_size_psychological_distance"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/scene_space/schema/scene_space_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 摄影镜头 Schema：景别、机位、焦段、构图、运镜目的

## 用途

摄影镜头 Schema 用来避免把“电影感”写成空话。每个镜头字段都必须回答它如何改变观众的距离、注意力、权力感或空间理解。

## 必填字段

- `shot_size`：远景、全景、中景、近景、特写及其心理距离。
- `camera_position`：高低机位、正侧背、主观/旁观、隐藏视角。
- `focal_length`：广角压迫、标准自然、长焦压缩、边缘畸变。
- `composition_rule`：中心、三分、对称、对角线、框中框、前景遮挡。
- `camera_movement`：推、拉、横移、跟拍、环绕、固定、手持。
- `movement_purpose`：揭示空间、压缩情绪、保持关系、转移注意力或制造不安。

## 生成前检查

- 一个镜头是否只有一个主导运镜。
- 焦段是否服务景别和空间关系。
- 构图是否明确观众应该看哪里。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/cinematography/shot_size/shot_size_psychological_distance|用景别控制心理距离]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]]
