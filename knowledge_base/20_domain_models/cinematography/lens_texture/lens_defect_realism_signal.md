---
title: "镜头缺陷真实感信号"
description: "用色散紫边、局部失焦、暗角和焦外光斑等真实镜头缺陷，降低 AI 画面过度完美的塑料感。"
domain: "cinematography"
subdomain: "lens_texture"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "镜头质感"
  - "光学缺陷"
  - "去AI感"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a157bee_alive-character-feel.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a157bee_alive-character-feel.md"
related_cards:
  - "20_domain_models/character_performance/performance/idle_micro_action_alive_feel"
  - "20_domain_models/cinematography/composition/depth_of_field_spatial_embedding"
  - "20_domain_models/cinematography/lens_texture/optical_imperfection_layer"
  - "20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism"
  - "20_domain_models/props_costume_makeup_hair/costume/dynamic_costume_breathing_texture"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 镜头缺陷真实感信号

## 定义

镜头缺陷真实感信号，是主动保留或添加真实摄影中常见的光学缺陷：色散紫边、局部失焦、暗角、焦外光斑、边缘轻微畸变等。

## 解决什么问题

AI 画面常过度锐利、过度干净、没有镜头介质感。真实镜头的缺陷会被观众识别为“拍摄痕迹”，从而降低塑料感。

## 可见线索

- 高反差边缘有轻微紫边或绿边。
- 画面四角有自然亮度衰减。
- 焦平面外的光点有柔和焦外形状。
- 局部区域有轻微失焦，不是全画面均匀锐利。

## 提示词写法

`画面保留轻微镜头色散，高反差边缘有细小紫绿色边，四角有自然暗角。`

`背景夜景灯光形成柔和焦外光斑，主体清晰但边缘不过度锐化。`

`复古照片质感，边缘轻微紫边畸变和局部失焦。`

## 常见失败

- 缺陷过重，变成滤镜效果。
- 全画面统一模糊，而不是符合焦平面的局部失焦。
- 只加颗粒，不处理镜头边缘和焦外关系。

## 关联知识

- [[20_domain_models/character_performance/performance/idle_micro_action_alive_feel|待机微动作制造活人感]]
- [[20_domain_models/cinematography/composition/depth_of_field_spatial_embedding|景深虚化空间嵌入]]
- [[20_domain_models/cinematography/lens_texture/optical_imperfection_layer|光学缺陷层]]
- [[20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism|广角边缘畸变真实感]]
- [[20_domain_models/props_costume_makeup_hair/costume/dynamic_costume_breathing_texture|服装动态呼吸感]]

## 来源

- 与光同行EDU《你的AI人物总是没有活人感？》
