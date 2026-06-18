---
title: "故事板参考接力视频生成"
description: "先用静态图像/画布工具生成空间一致的故事板，再把故事板作为参考输入视频模型，降低视频模型的一次性理解压力。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "故事板"
  - "视频生成"
  - "参考图"
  - "一致性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse"
  - "20_domain_models/ai_generation_vfx/control/visual_asset_reference_pack_schema"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift"
  - "20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction"
  - "20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 故事板参考接力视频生成

## 定义

故事板参考接力视频生成，是先把角色、场景、机位和镜头说明做成静态故事板，再把故事板作为参考素材交给视频生成模型执行动态化。

## 解决什么问题

解决直接让视频模型根据长 prompt 同时理解角色、空间、分镜、运镜和风格时容易漂移的问题。

## 工作流

1. 先准备角色设计图和场景多角度参考。
2. 生成包含景别、机位、主体动作、运镜说明的故事板。
3. 审核故事板的空间一致性和镜头顺序。
4. 把故事板作为视频模型参考图，提示模型按分镜表生成视频。

## 提示词写法

```text
请根据上传的分镜表流程生成视频，保持角色、场景布局和镜头顺序一致。
写实真实风格，每个镜头按分镜中的景别、机位、主体动作和运镜说明执行。
```

## 常见失败

- 故事板没有标注机位和景别，视频模型仍需猜测镜头关系。
- 故事板空间本身不一致，视频阶段无法修正。
- 把故事板当风格参考使用，没有明确它是镜头顺序和空间约束。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse|单画布参考资产复用]]
- [[20_domain_models/ai_generation_vfx/control/visual_asset_reference_pack_schema|视觉资产设定包 Schema]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]]
- [[20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction|约束优先变视角指令]]
- [[20_domain_models/scene_space/spatial_consistency/multi_angle_scene_reference_synthesis|多角度场景参考聚合]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]]

## 来源

- 飞行AIGC《保持场景一致性！100%成功的方案！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md`
