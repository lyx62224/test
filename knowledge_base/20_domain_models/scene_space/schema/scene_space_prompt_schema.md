---
title: "场景空间 Schema：前中后景、动线、遮挡、空间压力"
description: "把场景写成可导航的空间结构：层次、入口、动线、遮挡、压迫方向和环境反馈。"
domain: "scene_space"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "场景空间"
  - "空间层次"
  - "动线"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69218639_cinematic-storyboard-7-methods.verified.md"
  - "../../../10_verified_sources/records/2026-05-20_xiaohongshu_69dccf15_69dccf15000000002200c6b2.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/cinematography/composition/foreground_occlusion_dirty_frame"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema"
  - "20_domain_models/style_genre_reference/schema/style_genre_reference_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 场景空间 Schema：前中后景、动线、遮挡、空间压力

## 用途

场景空间 Schema 让 AI 明白画面不是平面背景，而是有深度、有阻挡、有可行动线的空间。

## 必填字段

- `foreground_layer`：前景物、遮挡比例、是否掠过镜头。
- `subject_layer`：主体位置、可见轮廓、与前景/背景的距离。
- `background_layer`：背景信息、尺度、光源、出口和危险来源。
- `entry_exit`：人物从哪里进入、离开或被困住。
- `spatial_path`：主体行动路线和镜头观察路线。
- `pressure_vector`：空间从哪个方向压迫人物，例如低天花板、窄巷、人群逼近。
- `environment_feedback`：风、雨、尘、烟、反光、脚步声等空间反馈。

## 生成前检查

- 是否明确前景、主体、背景三层。
- 遮挡是否服务叙事，而不是随机装饰。
- 空间是否能解释人物动作和镜头选择。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/cinematography/composition/foreground_occlusion_dirty_frame|前景构图 / 脏构图]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema|故事戏剧 Schema：目标、冲突、信息释放、情绪转折]]
- [[20_domain_models/style_genre_reference/schema/style_genre_reference_schema|风格类型参考 Schema：类型片规则、导演参考、材质边界]]
