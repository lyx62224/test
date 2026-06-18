---
title: "单画布参考资产复用"
description: "把本场人物图、场景图和音色参数集中在同一工作画布里复用，用一次上传全局调用减少版本混乱。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "参考图"
  - "节点式工作流"
  - "资产复用"
  - "AI短剧"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock"
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/control/reference_tag_asset_binding"
  - "20_domain_models/ai_generation_vfx/control/visual_asset_reference_pack_schema"
  - "20_domain_models/ai_generation_vfx/control/积分成本压缩策略"
  - "20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 单画布参考资产复用

## 定义

单画布参考资产复用，是把同一场戏需要的人物设定图、场景图、道具图、音色参数和提示词节点集中在一个工作画布或项目空间里，后续生成都通过编号或节点复用。

## 解决什么问题

多软件、多页面、多次上传容易让角色图版本、场景图版本和提示词版本混乱。单画布复用能让团队始终引用同一批资产，降低人物变脸、场景漂移和音色跳变。

## 操作步骤

- 为本场戏建立独立画布或节点工程。
- 一次性导入角色图、场景图、关键道具和声音参数。
- 给资产编号，例如角色 A、角色 B、宫殿全景、刑场侧景。
- 在每条生成提示词里引用编号，而不是重新描述一遍。
- 同场景合并生成时，只调用本场资产，不混入其它场景素材。

## 示例

```text
参考资产：角色A=受伤女子，角色B=押解士兵，场景S1=宫殿刑场中景。生成时始终调用 A+B+S1，角色A固定在画面左侧，角色B固定在右后方，场景S1的柱子和台阶位置不变。
```

## 常见失败

- 资产没有编号，提示词中“这个人物”“上一张图”指代不清。
- 同一角色多张参考图风格差异太大，没有主参考。
- 每段生成重新上传素材，导致版本不可追踪。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock|人物三视图与细节锁定]]
- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/control/reference_tag_asset_binding|引用标签绑定素材角色]]
- [[20_domain_models/ai_generation_vfx/control/visual_asset_reference_pack_schema|视觉资产设定包 Schema]]
- [[20_domain_models/ai_generation_vfx/control/积分成本压缩策略|积分成本压缩策略]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff|生成边界的成本与稳定性权衡]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/spatial_consistency/static_dialogue_scene_merge_boundary|静态对话场景合并生成边界]]

## 来源

- 小红书《同一场景人物位置不跑位技巧！还省积分》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.md`
