---
title: "场景一致性工作流选择矩阵"
description: "在俯视图九宫格、720 全景、Seedance 全能参考、360 环绕和 GPT-image 变视角之间选择合适的场景一致性路线。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "场景一致性"
  - "九宫格"
  - "全景"
  - "Seedance"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md"
  - "../../../../web/raw/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/主场景锚定-衍生扩展范式"
  - "20_domain_models/editing_continuity/storyboard/director_visual_proposal_board"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/spatial_consistency/720-全景生成法"
  - "20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift"
  - "20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis"
  - "20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair"
  - "20_domain_models/scene_space/spatial_consistency/九宫格分镜生成法"
  - "20_domain_models/scene_space/spatial_consistency/四方位视角扩展法"
  - "20_domain_models/scene_space/spatial_consistency/大场景结构锚定法"
  - "20_domain_models/scene_space/spatial_consistency/小场景全景图切片法"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 场景一致性工作流选择矩阵

## 定义

场景一致性工作流选择矩阵，是根据任务目标选择不同的空间稳定路线，避免所有场景都只用一种参考图方法。

## 五种路线

| 路线 | 适合场景 | 产出 |
| --- | --- | --- |
| 俯视图 + 九宫格 | 室内空间、角色走位、对话调度 | 空间结构图 + 多机位参考 |
| 720 全景图 | 需要从同一空间截取多个背景 | 全景背景 + 局部截图 |
| 人物设定图 + 场景九宫格 + 全能参考 | 多镜头连续叙事 | 角色和场景共同约束的视频片段 |
| 360 环绕截图 | 需要固定位置环绕观察空间 | 环绕视频或连续背景截图 |
| GPT-image 变视角 / 分镜表 | 已有初始图，需要快速改机位或生成分镜 | 新视角图 / 分镜表 |

## 选择规则

- 如果空间结构复杂，先生成俯视图。
- 如果需要大量背景角度，优先全景路线。
- 如果目标是直接出连续视频，使用人物设定图 + 场景九宫格 + 全能参考。
- 如果需要严格保持摄影机主体位置，用 360 环绕。
- 如果只需从一张图改角度，使用变视角指令。

## 常见失败

- 没有先锁定空间结构，就直接让模型多镜头生成。
- 全景图和人物参考没有角色分工，导致模型混用风格。
- 360 环绕时没有规定匀速、无动态模糊和回到初始位置。
- 变视角时改变了人物位置和动作，导致场景不再一致。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/主场景锚定-衍生扩展范式|主场景锚定-衍生扩展范式]]
- [[20_domain_models/editing_continuity/storyboard/director_visual_proposal_board|导演视觉方案板]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/spatial_consistency/720-全景生成法|720°全景生成法]]
- [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]]
- [[20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis|多角度场景参考聚合]]
- [[20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency|感知场景一致性]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]]
- [[20_domain_models/scene_space/spatial_consistency/九宫格分镜生成法|九宫格分镜生成法]]
- [[20_domain_models/scene_space/spatial_consistency/四方位视角扩展法|四方位视角扩展法]]
- [[20_domain_models/scene_space/spatial_consistency/大场景结构锚定法|大场景结构锚定法]]
- [[20_domain_models/scene_space/spatial_consistency/小场景全景图切片法|小场景全景图切片法]]

## 来源

- 本地文件《AIGC教学》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md`
