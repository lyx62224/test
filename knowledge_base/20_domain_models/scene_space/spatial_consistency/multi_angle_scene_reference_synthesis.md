---
title: "多角度场景参考聚合"
description: "把角色设计、场景正反侧俯视图和等轴测空间图一起作为参考，让模型推理同一个空间的多镜头故事板。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "多角度参考"
  - "空间一致性"
  - "故事板"
  - "场景设计"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.md"
related_cards:
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/storyboard_reference_handoff"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
  - "20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift"
  - "20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 多角度场景参考聚合

## 定义

多角度场景参考聚合，是把同一场景的正面、背面、侧面、俯视或等轴测图，与角色设计和剧情要求一起输入模型，让模型基于多视角参考生成一致的故事板。

## 解决什么问题

解决单张参考图只能约束一个角度，镜头一切换就变房间、变道具位置或变空间尺度的问题。

## 参考素材配置

- 角色设计图：负责身份、服装、发型和体型。
- 场景正面图：负责主要视觉面和风格。
- 场景背面/侧面图：负责隐藏区域和空间闭合。
- 俯视图或等轴测图：负责门、窗、家具、角色动线和相对位置。
- 剧情文本：负责镜头目的和动作变化。

## 提示词写法

```text
参考图A是角色设计，参考图B-E是同一教室的正面、背面、侧面和俯视空间图。
请基于这些参考生成 6 格故事板，保持教室布局、桌椅数量、窗户方向和角色位置逻辑一致。
每格标注景别、机位、主体动作和运镜建议。
```

## 常见失败

- 多张参考图来自不同空间，模型无法合并成一个稳定场景。
- 没有说明每张参考图的角色，导致模型混用角色、场景和风格。
- 只要求“保持一致”，没有列出必须一致的空间锚点。

## 关联知识

- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/storyboard_reference_handoff|故事板参考接力视频生成]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]
- [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]]
- [[20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction|约束优先变视角指令]]

## 来源

- 飞行AIGC《保持场景一致性！100%成功的方案！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md`
