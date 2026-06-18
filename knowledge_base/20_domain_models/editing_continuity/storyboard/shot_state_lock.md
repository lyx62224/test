---
title: "镜头状态锁"
description: "为每个镜头记录起始状态、结束状态、继承项、允许变化项和禁止变化项，让多镜头 AI 视频保持人物、道具、空间和动作连续。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "schema"
status: "verified"
confidence: "high"
tags:
  - "状态锁"
  - "分镜"
  - "连续性"
  - "场景一致性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md"
related_cards:
  - "20_domain_models/character_performance/relationship/character_relationship_state_machine"
  - "20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair"
  - "20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 镜头状态锁

## 定义

镜头状态锁，是给每个镜头建立“开始状态 -> 结束状态 -> 下一镜头继承项”的连续性字段。它不是描述画面好看，而是规定哪些元素必须接上，哪些元素可以变化，哪些元素不能变。

## 解决什么问题

解决 AI 视频多镜头生成时的断裂：人物突然换位置、道具消失、手持物换手、光源方向变化、上一镜头动作没有接到下一镜头。

## 必填字段

| 字段 | 说明 |
| --- | --- |
| start_state | 本镜头第一秒必须承接的状态。 |
| end_state | 本镜头最后一秒要交给下一镜头的状态。 |
| inherited_locks | 下一镜头必须继承的人物、位置、道具、光源、服装、情绪。 |
| allowed_changes | 本镜头允许变化的景别、表情、动作阶段、机位。 |
| forbidden_changes | 本镜头禁止改变的空间结构、人物左右、道具归属、光源方向。 |
| cut_handoff | 与下一镜头衔接的动作切点、视线切点或声音切点。 |

## 状态锁写法

```text
镜头 {shot_id}：
起始状态：{角色位置、朝向、手持物、光源、场景锚点}
镜头动作：{本镜头唯一核心变化}
结束状态：{下一镜头必须承接的最终状态}
继承项：{identity / costume / prop / position / gaze / light / scene_anchor}
允许变化：{shot_size / camera_height / facial_micro_action}
禁止变化：{layout_change / left_right_swap / prop_disappear / light_flip}
衔接点：{action_cut_point}
```

## 使用规则

- 每个镜头至少锁定 3 个可见连续性元素。
- 下一镜头的起始状态必须复述上一镜头的结束状态。
- 镜头变化预算有限：同一镜头最多强变化 1-2 项。
- 如果要改变人物位置，必须写清移动路线和结束位置。
- 如果要改变机位，必须保持轴线、左右位置和空间锚点。

## 常见失败

- 只写“接上一镜头”，但不写具体接什么。
- 结束状态没有沉淀，导致下一镜头重新生成。
- 允许变化项过多，人物位置、机位、光源、情绪同时变。
- 禁止项只写“保持一致”，没有列出门窗、桌椅、道具、光源。

## 关联知识

- [[20_domain_models/character_performance/relationship/character_relationship_state_machine|人物关系状态机]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff|生成边界的成本与稳定性权衡]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]]
- [[20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary|静态对话场景合并生成边界]]
