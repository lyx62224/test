---
title: "多参考主体一致性"
description: "用参考图、机位分工和一致性约束生成同一产品或角色的多视角系列图。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "多图生成"
  - "主体一致性"
  - "参考图"
  - "商业工作流"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067451955.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067451955.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067471837.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067471837.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776070580125.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776070580125.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/face_bone_skin_prompt_control"
  - "20_domain_models/ai_generation_vfx/control/local_edit_boundary_control"
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
  - "20_domain_models/lighting_color/color/palette_ratio_control"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 多参考主体一致性

## 定义

多参考主体一致性，是在生成组图、分镜、电商图或广告套图时，要求同一产品或角色在不同机位和场景中保持造型、材质、颜色和比例不变。

## 解决什么问题

解决系列图里每张产品都像不同型号、角色脸漂移、服装和材质不连续的问题。

## 操作步骤

- 先提供或确定主体参考图。
- 明确哪些属性必须锁定：形状、颜色、材质、比例、标志位置。
- 只允许变化机位、景别、场景和动作。
- 对每张图指定用途，例如正面、侧面、俯视、手持、场景陈列。

## 常见失败

- 只写“同一产品”，没有列出锁定属性。
- 每张图改变了材质或比例，商业不可用。
- 场景变化过大，主体身份被风格吞掉。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/face_bone_skin_prompt_control|骨相与皮相分层控制人脸]]
- [[20_domain_models/ai_generation_vfx/control/local_edit_boundary_control|局部编辑边界控制]]
- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]
- [[20_domain_models/lighting_color/color/palette_ratio_control|调色盘比例控制]]

## 来源

- 甲子光年《比画质更重要的，是控制力：看懂阿里 Wan2.7-Image》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067451955.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067451955.md`
