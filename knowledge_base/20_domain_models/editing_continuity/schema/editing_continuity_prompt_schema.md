---
title: "剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁"
description: "把 AI 视频拆成可剪辑的镜头链，用锚点、切点、轴线和状态锁降低片段断裂感。"
domain: "editing_continuity"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "剪辑"
  - "连续性"
  - "分镜"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69218639_cinematic-storyboard-7-methods.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/cinematography/schema/cinematography_prompt_schema"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
  - "20_domain_models/scene_space/schema/scene_space_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁

## 用途

剪辑连续性 Schema 用来把多个 AI 生成片段组织成可剪的镜头链，而不是互相独立的漂亮片段。

## 必填字段

- `visual_anchor`：角色、服装、道具、场景、色彩和光线的统一锚点。
- `action_cut_point`：切镜发生在动作开始、动作中段、接触瞬间还是动作结束。
- `screen_direction`：人物移动方向、视线方向、镜头方向是否连续。
- `state_lock`：天气、时间、伤痕、服装状态、手持道具是否保持。
- `shot_relation`：前一镜头和后一镜头的景别、角度、信息差。
- `transition_logic`：硬切、动作匹配、视线匹配、声音先行或故意不连戏。

## 生成前检查

- 每个镜头是否有进入和退出状态。
- 切点是否落在观众能理解的动作节点上。
- 连续性锁是否明确重复到后续 prompt。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/cinematography/schema/cinematography_prompt_schema|摄影镜头 Schema：景别、机位、焦段、构图、运镜目的]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]
- [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]]
