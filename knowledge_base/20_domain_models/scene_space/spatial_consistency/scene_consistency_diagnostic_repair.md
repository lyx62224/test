---
title: "场景一致性检查修复"
description: "用空间锚点、人物关系、状态锁、轴线、道具和光源逐项诊断多镜头视频漂移，并给出可回填到 prompt 的修复指令。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "checklist"
status: "verified"
confidence: "high"
tags:
  - "场景一致性"
  - "检查"
  - "修复"
  - "状态锁"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md"
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a165f5c_scene_consistency_workflow.verified.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse"
  - "20_domain_models/ai_generation_vfx/control/主场景锚定-衍生扩展范式"
  - "20_domain_models/character_performance/relationship/character_relationship_state_machine"
  - "20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff"
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/lighting_color/continuity/光影一致性控制"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/spatial_consistency/720-全景生成法"
  - "20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift"
  - "20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix"
  - "20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary"
  - "20_domain_models/scene_space/spatial_consistency/九宫格分镜生成法"
  - "20_domain_models/scene_space/spatial_consistency/四方位视角扩展法"
  - "20_domain_models/scene_space/spatial_consistency/大场景结构锚定法"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 场景一致性检查修复

## 定义

场景一致性检查修复，是在生成前或生成后，把多镜头画面按空间、人物关系、调度、道具、光源和状态锁逐项检查，并把发现的问题转成下一轮 prompt 的修复约束。

## 检查维度

| 维度 | 检查问题 | 修复方向 |
| --- | --- | --- |
| 空间锚点 | 门窗、桌椅、地标、前中后景是否变位 | 重复场景圣经和 3 个以上固定锚点 |
| 人物关系 | 谁看谁、谁靠近谁、谁掌控局面是否延续 | 回填人物关系状态机 |
| 调度轴线 | 左右位置、进出画方向、视线方向是否跨轴 | 固定 180 度轴线或加入中性过渡镜头 |
| 镜头状态 | 上一镜头结束状态是否成为下一镜头起始状态 | 回填起始状态、结束状态、继承项 |
| 道具连续 | 手持物、服装、伤痕、发型是否漂移 | 绑定道具归属和身体部位 |
| 光源方向 | 主光、窗光、阴影方向是否翻转 | 写明光源来自画面哪一侧和高度 |
| 变化预算 | 是否同时改了机位、位置、动作、光线 | 每镜头只保留 1-2 个强变化 |

## 修复指令结构

```text
发现问题：{continuity_issue}
问题类型：{space / relationship / blocking / state / prop / light / axis}
必须恢复：{locked_elements}
允许调整：{allowed_adjustment}
下一轮 prompt 增补：
保持 {locked_elements} 不变，只修复 {continuity_issue}。
不要改变 {forbidden_changes}。
```

## 生成前检查

- 是否有场景圣经或场景九宫格作为空间母版。
- 是否为每个角色写清站位、朝向、视线和道具。
- 是否为每个镜头写了起始状态和结束状态。
- 是否说明了本镜头唯一核心变化。
- 是否说明了下一镜头要继承什么。

## 生成后检查

- 人物左右有没有互换。
- 门窗、桌椅、地标有没有换位置。
- 手持道具有没有消失、换手或变形。
- 主光方向和阴影方向有没有翻转。
- 上一镜头动作是否接到下一镜头。
- 切镜是否有动作、视线或声音动机。
- 是否出现无解释的景别、空间或情绪跳变。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse|单画布参考资产复用]]
- [[20_domain_models/ai_generation_vfx/control/主场景锚定-衍生扩展范式|主场景锚定-衍生扩展范式]]
- [[20_domain_models/character_performance/relationship/character_relationship_state_machine|人物关系状态机]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff|生成边界的成本与稳定性权衡]]
- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/lighting_color/continuity/光影一致性控制|光影一致性控制]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/spatial_consistency/720-全景生成法|720°全景生成法]]
- [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]]
- [[20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency|感知场景一致性]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix|场景一致性工作流选择矩阵]]
- [[20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary|静态对话场景合并生成边界]]
- [[20_domain_models/scene_space/spatial_consistency/九宫格分镜生成法|九宫格分镜生成法]]
- [[20_domain_models/scene_space/spatial_consistency/四方位视角扩展法|四方位视角扩展法]]
- [[20_domain_models/scene_space/spatial_consistency/大场景结构锚定法|大场景结构锚定法]]
