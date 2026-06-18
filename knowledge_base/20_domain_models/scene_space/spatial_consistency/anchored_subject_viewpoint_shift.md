---
title: "锚定主体变视角法"
description: "用一张基准图锁定人物动作、位置和空间关系，只改变镜头角度，生成场景一致的多角度图。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "场景一致性"
  - "空间推理"
  - "多视角"
  - "参考图"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/editing_continuity/storyboard/storyboard_reference_handoff"
  - "20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction"
  - "20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 锚定主体变视角法

## 定义

锚定主体变视角法，是先用基准图固定主体身份、动作、位置和空间关系，再只改变摄像机角度、机位高度或景别，生成同一场景的其他视角。

## 解决什么问题

解决 AI 生成多角度图时人物位置漂移、桌椅门窗重排、空间关系变成另一个房间的问题。

## 操作步骤

- 上传一张主体和场景关系清楚的基准图。
- 把不可变内容写在指令最前面：人物动作、人物位置、场景布局、主要道具。
- 只允许一个可变项：镜头角度、机位高度、景别或画面范围。
- 检查新图中主体和场景元素是否仍符合原图空间关系。

## 提示词写法

```text
保持人物动作和位置不变，保持教室桌椅、窗户、黑板的相对位置不变，
把镜头移动到人物背后，高角度俯看整个房间全景。
```

## 常见失败

- 只写“换个角度”，没有声明哪些元素必须保持不变。
- 同时改变机位、人物动作、光影和场景布局，导致模型重建空间。
- 基准图本身空间关系不清楚，模型无法推理背面或俯视结构。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/editing_continuity/storyboard/storyboard_reference_handoff|故事板参考接力视频生成]]
- [[20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction|约束优先变视角指令]]
- [[20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis|多角度场景参考聚合]]

## 来源

- 飞行AIGC《保持场景一致性！100%成功的方案！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md`
