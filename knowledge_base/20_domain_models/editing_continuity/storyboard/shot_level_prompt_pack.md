---
title: "镜头级提示词包"
description: "把一个 AI 视频需求拆成单镜头可执行单元，每个单元包含镜头目的、主体动作、运镜、变化和素材约束。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "分镜"
  - "提示词"
  - "镜头设计"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md"
  - "../../../../web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/tools/agent_video_director_skill"
  - "20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix"
  - "20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 镜头级提示词包

## 定义

镜头级提示词包，是把视频生成需求拆成一个个单镜头执行单元。每个单元都要能独立说明：这个镜头要完成什么叙事或展示任务，主体如何变化，镜头如何运动，参考素材如何约束结果。

## 解决什么问题

解决“一大段剧情 prompt 直接生成”导致的动作散、主体漂、镜头无目的、节奏不可控。AI 视频模型更适合执行短时间、目标明确、变化有限的镜头任务。

## 适用场景

- 8 秒以内短镜头生成。
- 从脚本、文案或图片扩展为 AI 视频短片。
- 需要给 Seedance / 即梦 / 可灵等模型批量生成分镜片段。
- 同一角色或产品跨多个镜头保持连续。

## 操作要点

- 每个镜头只保留一个核心变化：登场、靠近、转身、发现、揭示、离开、情绪变化。
- 先写镜头目的，再写画面内容。例如先说明“为了揭示孤立感”，再写拉远或空间露出。
- 给出明确时间结构：开始状态、中段动作、结束状态。
- 运镜不超过一个主动作，必要时只加轻微辅助变化。
- 引用素材要绑定到镜头职责，避免跨镜头随意复用。

## 提示词骨架

```text
镜头目的：
参考素材：
开始画面：
主体动作：
镜头运动：
光影与环境：
结束状态：
限制：
```

## 常见误区

- 一个镜头里塞多个故事 beat。
- 主体动作、镜头运动和场景变化同时过多。
- 只写风格词，不写开始和结束状态。
- 分镜之间缺少角色、服装、道具和空间连续性约束。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/tools/agent_video_director_skill|Agent 视频导演 Skill]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]]
- [[20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow|三步分镜生成工作流]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]

## 来源

- verified source: `knowledge_base/10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md`
- raw source: `web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md`
