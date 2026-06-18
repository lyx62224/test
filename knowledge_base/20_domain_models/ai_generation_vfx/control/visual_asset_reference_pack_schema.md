---
title: "视觉资产设定包 Schema"
description: "把剧本中的角色、场景、道具按出场顺序拆成参考图提示词，统一外观、材质、风格、三视图和禁用项。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "schema"
status: "verified"
confidence: "high"
tags:
  - "资产设定"
  - "参考图"
  - "三视图"
  - "一致性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md"
  - "../../../../web/raw/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock"
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse"
  - "20_domain_models/production_design/schema/production_design_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 视觉资产设定包 Schema

## 定义

视觉资产设定包，是在正式生成视频前，先从剧本里抽取角色、场景和道具，并分别生成参考图提示词，让后续分镜能持续引用同一套资产。

## 解决什么问题

解决 AI 视频直接从剧情生成时角色漂移、场景风格不统一、道具前后不一致、材质和画风混杂的问题。

## 资产类型

| 类型 | 核心字段 | 关键约束 |
| --- | --- | --- |
| 角色 | 年龄性别、体型、发型、五官、肤质、服装、配饰、鞋子 | 正面/侧面/背面一致，避免同角色变脸变衣服 |
| 场景 | 地点、时间、天气、建筑、植被、地标、道具、光影、色调 | 前中后景分层、透视正确、色彩体系统一 |
| 道具 | 类型、造型、材质、尺寸、纹理、装饰、磨损、发光 | 三视图造型、材质、比例和装饰一致 |

## 风格分支

- 2D 国漫：墨线轮廓、赛璐璐平涂、低饱和色彩、动画正片截图感。
- 3D 国漫：三渲二、PBR 材质、卡通渲染与真实材质结合。
- 仿真人：电影实拍质感、真实物理光影、皮肤和材质细节。

## Prompt 结构

```text
资产类型 -> 基本设定 -> 具体细节 -> 风格与渲染 -> 构图/展示方式 -> 输出质量 -> 禁止事项
```

## 常见失败

- 只有风格词，没有具体可锁定的外观字段。
- 三视图之间服装、配饰或比例不一致。
- 角色、场景、道具使用不同画风，后续合成时互相冲突。
- 禁止事项过空泛，没有排除具体模型常见错误。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock|人物三视图与细节锁定]]
- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse|单画布参考资产复用]]
- [[20_domain_models/production_design/schema/production_design_prompt_schema|美术置景 Schema：材质、陈设、生活痕迹、视觉符号]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix|场景一致性工作流选择矩阵]]

## 来源

- 本地文件《AIGC教学》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md`
