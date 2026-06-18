---
title: "人物关系状态机"
description: "把多人物场景中的关系、视线、距离、控制权和情绪变化写成可继承的镜头状态，避免角色关系在多镜头生成中漂移。"
domain: "character_performance"
subdomain: "relationship"
type: "schema"
status: "verified"
confidence: "high"
tags:
  - "人物关系"
  - "状态机"
  - "场景一致性"
  - "多人物"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md"
related_cards:
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/scene_space/schema/scene_space_prompt_schema"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix"
  - "20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 人物关系状态机

## 定义

人物关系状态机，是把一个场景里角色之间的关系写成连续状态，而不是只写“谁和谁在场”。每个镜头都要记录人物之间的距离、视线、朝向、主动/被动关系、手持物和情绪权力变化。

## 解决什么问题

解决多镜头 AI 视频中人物关系漂移：上一镜头 A 在逼近 B，下一镜头却变成两人并肩站立；上一镜头 B 背对 A，下一镜头突然正面对话；上一镜头 A 掌控局面，下一镜头控制权无解释地消失。

## 状态字段

| 字段 | 说明 |
| --- | --- |
| active_subject | 当前推动场面的角色。 |
| passive_subject | 当前被观察、被逼近、被追问或被影响的角色。 |
| gaze_relation | 谁看谁、谁回避视线、谁背对谁。 |
| distance_relation | 两人距离：远距、对峙距离、贴近、分离。 |
| orientation | 人物朝向：面对、侧对、背对、同向、交叉。 |
| power_state | 谁掌控局面、谁退让、谁隐瞒、谁压迫。 |
| prop_binding | 每个角色当前持有或接触的关键道具。 |
| emotional_delta | 本镜头关系变化：靠近、回避、发现、威胁、和解、断裂。 |

## 状态转移规则

- 关系变化必须有动作、视线、声音或空间移动作为触发。
- 角色位置变化要继承上一镜头结束状态，不能在下一镜头无解释跳位。
- 主动权变化要可见：前进一步、沉默、转身、低头、抢夺道具、退后半步。
- 多人物场景每个镜头只允许一个主要关系发生变化，其余关系保持锁定。

## Prompt 骨架

```text
关系状态：
主体 A 当前在 {position_a}，朝向 {orientation_a}，视线 {gaze_a}。
主体 B 当前在 {position_b}，朝向 {orientation_b}，视线 {gaze_b}。
当前关系：{relationship_state}。
本镜头只改变：{relationship_delta}。
必须保持：人物身份、相对距离、手持道具、空间方向。
禁止：无原因交换左右位置、无原因改变谁看谁、无原因改变控制权。
```

## 常见失败

- 只写“二人对话”，没有写谁主导、谁回避、谁靠近。
- 情绪变化写成心理词，没有落到视线、距离和身体方向。
- 角色关系和空间位置分开写，导致人物在同一场景里跳位。
- 同一镜头里同时改变关系、站位、道具和机位。

## 关联知识

- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix|场景一致性工作流选择矩阵]]
- [[20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary|静态对话场景合并生成边界]]
