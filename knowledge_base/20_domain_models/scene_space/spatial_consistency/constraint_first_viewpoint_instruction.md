---
title: "约束优先变视角指令"
description: "用“保持锁定元素不变，改变可变元素”的句式，把不可变约束前置，降低变视角生成时的空间漂移。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "约束优先"
  - "变视角"
  - "提示词结构"
  - "空间一致性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain"
  - "20_domain_models/editing_continuity/storyboard/storyboard_reference_handoff"
  - "20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift"
  - "20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 约束优先变视角指令

## 定义

约束优先变视角指令，是把“必须不变”的元素写在指令开头，再写“允许改变”的镜头参数。

## 结构

```text
保持 {锁定元素} 不变，改变 {可变元素}。
```

## 可锁定元素

- 人物身份、服装、动作、表情和站位。
- 道具位置、门窗方向、家具数量和相对位置。
- 光源方向、色彩基调、时间状态。

## 可变元素

- 镜头角度：正面、背面、侧面、三分之二侧面。
- 机位高度：低角度、平视、高角度、俯视。
- 景别：全景、中景、近景。
- 画面范围：局部区域、整个房间、门口到窗边。

## 提示词写法

```text
保持男生坐在第三排靠窗课桌前写字的动作和位置不变，
保持窗户在画面左侧、黑板在房间前方、桌椅排列不变，
把镜头改为背后高角度俯拍，展示整个教室空间。
```

## 常见失败

- 把“改变镜头”写在前面，模型优先重构画面。
- 锁定项过少，只锁人物不锁空间。
- 可变项过多，一次要求换角度、换光影、换动作、换风格。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain|逻辑结构化 Prompt 模块链]]
- [[20_domain_models/editing_continuity/storyboard/storyboard_reference_handoff|故事板参考接力视频生成]]
- [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]]
- [[20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis|多角度场景参考聚合]]

## 来源

- 飞行AIGC《保持场景一致性！100%成功的方案！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md`
