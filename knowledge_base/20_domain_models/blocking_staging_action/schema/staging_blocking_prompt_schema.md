---
title: "场面调度 Schema：人物走位、重心、接触关系、空间阻挡"
description: "把场面调度拆成位置、动线、重心、接触关系和遮挡关系，避免 AI 视频只剩人物摆拍。"
domain: "blocking_staging_action"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "场面调度"
  - "走位"
  - "动作设计"
source_refs:
  - "../../../10_verified_sources/records/2026-05-20_xiaohongshu_69dccf15_69dccf15000000002200c6b2.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/delivery_evaluation_learning/schema/delivery_evaluation_prompt_schema"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/production_design/schema/production_design_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/scene_space/schema/scene_space_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 场面调度 Schema：人物走位、重心、接触关系、空间阻挡

## 用途

场面调度 Schema 用来把“人物在画面里做什么”变成可生成的空间动作，而不是只写情绪或动作名。

## 必填字段

- `initial_position`：人物起始站位、坐姿、朝向、与环境物的距离。
- `movement_path`：移动方向、速度、停顿点、绕行或靠近对象。
- `body_weight`：重心落点、身体倾斜、肩颈紧张度、脚步稳定性。
- `interaction_contact`：触碰、拉扯、避让、递交、撞击、扶靠。
- `blocking_obstacle`：桌椅、门框、人群、前景物对动作的限制。
- `power_relation`：谁占据画面中心，谁被压迫到边缘，谁控制距离。

## 生成前检查

- 动作是否有起点、路径和结果。
- 人物是否真的受空间阻挡影响。
- 镜头运动是否会破坏动作可读性。

## 关联知识

- [[20_domain_models/delivery_evaluation_learning/schema/delivery_evaluation_prompt_schema|交付评估 Schema：目标、缺陷、根因、修复、版本追踪]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/production_design/schema/production_design_prompt_schema|美术置景 Schema：材质、陈设、生活痕迹、视觉符号]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]]
