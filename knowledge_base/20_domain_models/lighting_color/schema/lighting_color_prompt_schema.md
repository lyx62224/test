---
title: "光影色彩 Schema：光源、方向、光质、光比、色温、叙事功能"
description: "把光影从“电影感”拆成可生成字段，并明确它如何改变空间、人物和情绪。"
domain: "lighting_color"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Schema"
  - "光影"
  - "色彩"
  - "打光"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_6a0b12ea_ai-video-lighting.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69ca4355_advanced-ai-lighting.verified.md"
related_cards:
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
  - "20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism"
  - "20_domain_models/lighting_color/light_direction/side_light_inner_conflict"
  - "20_domain_models/lighting_color/light_direction/underlighting_horror_abnormality"
  - "20_domain_models/lighting_color/light_direction/volumetric_tyndall_scale"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 光影色彩 Schema：光源、方向、光质、光比、色温、叙事功能

## 用途

光影色彩 Schema 用来把“高级光影、电影感调色”改成具体的光源、方向、质量和情绪功能。

## 必填字段

- `source_type`：自然光、实用光、霓虹、火光、屏幕光、舞台光。
- `source_position`：前侧、逆光、顶光、低角度、门缝、窗外或画外。
- `light_quality`：硬光、软光、漫反射、体积光、切割光。
- `contrast_ratio`：高反差、低反差、局部曝光、阴影吞没比例。
- `color_temperature`：冷暖关系、混合色温、主色和辅色。
- `shadow_behavior`：阴影方向、边缘硬度、遮挡形状和人物脸部覆盖。
- `narrative_function`：揭示、隐藏、压迫、诱惑、孤立、权威或危险。

## 生成前检查

- 光源是否能在场景中成立。
- 色彩是否服务情绪，而不是随机套滤镜。
- 跨镜头光向和色温是否连续。

## 关联知识

- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]
- [[20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism|方向硬光压掉 AI 柔光感]]
- [[20_domain_models/lighting_color/light_direction/side_light_inner_conflict|侧光表现内心冲突]]
- [[20_domain_models/lighting_color/light_direction/underlighting_horror_abnormality|底光制造反常恐怖感]]
- [[20_domain_models/lighting_color/light_direction/volumetric_tyndall_scale|丁达尔光强化空间尺度]]
