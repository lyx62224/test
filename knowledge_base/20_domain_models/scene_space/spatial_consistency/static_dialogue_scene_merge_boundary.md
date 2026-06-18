---
title: "静态对话场景合并生成边界"
description: "同一空间内角色只对话互动、没有大幅走位时，把 15-25 秒内剧情合并成一次生成，以减少人物位置漂移。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "场景一致性"
  - "人物站位"
  - "合并生成"
  - "AI短剧"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse"
  - "20_domain_models/character_performance/relationship/character_relationship_state_machine"
  - "20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff"
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/editing_continuity/storyboard/segmented_shot_continuity_generation"
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 静态对话场景合并生成边界

## 定义

静态对话场景合并生成，是把同一场景、同一批人物、走位基本不变的多段对话合并到一次视频生成里，减少跨生成边界造成的人物位置漂移。

## 解决什么问题

AI 短剧分段生成时，上一镜头人物在左侧跪地，下一镜头可能突然变成右侧站立；背景群演、道具和人物朝向也容易跳变。合并生成用同一个生成上下文锁定空间关系。

## 合并条件

- 同一场景：空间、光线、道具和背景没有切换。
- 同一组人物：角色数量不变，新增或离场角色较少。
- 对话互动为主：动作是看、说、转头、小幅手势、情绪反应。
- 无大幅度走位：没有冲出房间、追逐、跨区域移动、转场到新地点。
- 总时长优先控制在 15-25 秒内。

## 不应合并

- 一个角色从室内跑到室外。
- 镜头需要从全景切到完全不同空间。
- 动作包含摔倒、追逐、打斗、押解穿越走廊等大幅调度。
- 多段剧情合起来超过模型稳定时长，导致语义和画面都过载。

## 提示词写法

```text
同一宫殿内连续对话，三名角色站位保持不变：受伤女子始终在画面左侧跪坐，士兵站在她身后右侧，文官位于画面中景中央。15秒连续片段，只有表情、视线和小幅手势变化，无大幅走位，无场景切换。
```

## 常见失败

- 只按台词长度合并，没有检查角色是否发生空间移动。
- 把多个场景硬塞进一次生成，反而导致空间混乱。
- 合并后没有显式写角色站位，模型仍会随机重排人物。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse|单画布参考资产复用]]
- [[20_domain_models/character_performance/relationship/character_relationship_state_machine|人物关系状态机]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff|生成边界的成本与稳定性权衡]]
- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/editing_continuity/storyboard/segmented_shot_continuity_generation|分段镜头连续生成]]
- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix|场景一致性工作流选择矩阵]]

## 来源

- 小红书《同一场景人物位置不跑位技巧！还省积分》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.md`
