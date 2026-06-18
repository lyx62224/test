---
title: "调色盘比例控制"
description: "用 HEX 色号和占比约束画面主色、辅色和点缀色，让 AI 生图从色彩盲盒转向可控配色。"
domain: "lighting_color"
subdomain: "color"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "色彩控制"
  - "调色盘"
  - "HEX"
  - "配色比例"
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
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
  - "20_domain_models/lighting_color/light_direction/side_light_inner_conflict"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 调色盘比例控制

## 定义

调色盘比例控制，是在生成前指定若干颜色及其大致占比，让画面遵循主色、辅色、点缀色的比例关系。

## 解决什么问题

解决“暖橙色调”“莫兰迪色”等自然语言色彩指令不稳定，品牌视觉、海报和系列图容易跑色的问题。

## 操作步骤

- 列出 4-6 个 HEX 色号。
- 为每个色号指定用途和占比，例如建筑阴影 30%、灯光高光 25%、点缀霓虹 5%。
- 明确不要出现配色方案之外的大面积色块。
- 对玻璃、河面、金属等反光材质额外说明只能反射调色盘内色彩。

## 常见失败

- 只给颜色不写比例，模型平均使用所有颜色。
- 点缀色面积过大，抢走主色。
- 材质反光把画面带出调色盘。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/face_bone_skin_prompt_control|骨相与皮相分层控制人脸]]
- [[20_domain_models/ai_generation_vfx/control/local_edit_boundary_control|局部编辑边界控制]]
- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]
- [[20_domain_models/lighting_color/light_direction/side_light_inner_conflict|侧光表现内心冲突]]

## 来源

- 甲子光年《比画质更重要的，是控制力：看懂阿里 Wan2.7-Image》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067451955.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067451955.md`
