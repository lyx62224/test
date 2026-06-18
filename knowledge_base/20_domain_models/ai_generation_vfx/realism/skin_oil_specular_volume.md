---
title: "皮肤油光镜面反射体积感"
description: "用 T 区油光和锐利高光重建脸部体积，让人像从扁平柔光变成真实受光表面。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "真实感"
  - "皮肤油光"
  - "镜面反射"
  - "体积感"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776064879847.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776064879847.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067352301.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067352301.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/physiological_noise_texture"
  - "20_domain_models/ai_generation_vfx/realism/subsurface_skin_light"
  - "20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法"
  - "20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 皮肤油光镜面反射体积感

## 定义

皮肤油光镜面反射体积感，是用额头、鼻梁、颧骨等高点的局部油脂反光，制造高光和阴影的动态范围。

## 解决什么问题

解决整体提亮代替光影塑造，导致人脸平、灰、像磨皮贴图的问题。

## 提示词写法

- 写 T 字区轻微油光，而不是全脸哑光。
- 写鼻梁、额头、颧骨上的锐利小高光。
- 写高光和阴影之间的明确转折。
- 控制“粘腻感”只作为真实表面反应，不要变成油腻。

## 常见失败

- 高光铺满全脸，变成塑料反光。
- 只提高亮度，没有阴影对比。
- 油光与场景光源方向不一致。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]]
- [[20_domain_models/ai_generation_vfx/realism/subsurface_skin_light|皮肤次表面散射真实感]]
- [[20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法|颗粒灰度质感法]]
- [[20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism|方向硬光压掉 AI 柔光感]]

## 来源

- 掘金《重构 AI 人像真实感的 3 个底层变量》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776064879847.verified.md`
- raw source: `web/raw/2026-04-13_web_1776064879847.md`
