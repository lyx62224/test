---
title: "皮肤非均匀高光真实感"
description: "让皮肤高光受油脂、毛孔、骨骼和光源方向影响，避免脸部像均匀塑料面。"
domain: "lighting_color"
subdomain: "light_direction"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "皮肤高光"
  - "真实感"
  - "光源"
  - "塑料感"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067426231.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067426231.md"
  - "../../../10_verified_sources/records/2026-04-09_xiaohongshu_1775722348778.verified.md"
  - "../../../../web/raw/2026-04-09_xiaohongshu_1775722348778.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source"
  - "20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume"
  - "20_domain_models/ai_generation_vfx/realism/subsurface_skin_light"
  - "20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
created_at: "2026-05-22"
updated_at: "2026-05-22"
---

# 皮肤非均匀高光真实感

## 定义

真实皮肤的高光不是均匀一片，而会受到 T 区油脂、毛孔凹凸、骨骼转折和光源方向影响。

## 解决什么问题

解决 AI 人脸像塑料、蜡像或磨皮过度的平滑表面。

## 方法

- 写清光源方向，例如侧光、窗光、便利店冷绿光。
- 写 T 区、鼻梁、颧骨等局部高光，而不是全脸发亮。
- 保留毛孔、轻微油光、红血丝和皮下色彩变化。

## 提示词写法

`visible pores, subtle T-zone oil shine, uneven skin tone, soft layered specular highlights on nose bridge and cheekbones`

## 常见失败

- 把油光写得过重，变成汗湿或脏脸。
- 高光没有对应光源方向。
- 远景强行写皮肤微细节，提示词浪费。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source|工具增强不是唯一真实感来源]]
- [[20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume|皮肤油光镜面反射体积感]]
- [[20_domain_models/ai_generation_vfx/realism/subsurface_skin_light|皮肤次表面散射真实感]]
- [[20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora|真实皮肤微细节 LoRA]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]

## 来源

- LiblibAI《真实皮肤质感无塑料感 2.0》
- 赛博AI关注《AI人物太假？三大提示词，让你AI视频更真实》
