---
title: "皮肤次表面散射真实感"
description: "把皮肤写成半透明的生物组织，通过耳垂、鼻尖、血色和微血管让光进入皮肤，而不是停在表面。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "真实感"
  - "皮肤"
  - "次表面散射"
  - "人像"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776064879847.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776064879847.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067352301.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067352301.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/physiological_noise_texture"
  - "20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume"
  - "20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 皮肤次表面散射真实感

## 定义

皮肤次表面散射真实感，是用半透明组织对光线的传导来打破塑料或石膏式漫反射。真实皮肤不是纯表面材质，光会进入皮下再返回。

## 解决什么问题

解决 AI 人像皮肤像涂层、蜡像、充气娃娃或陶瓷面具的问题。

## 提示词写法

- 写逆光下耳垂透红。
- 写鼻尖、耳缘、手指边缘的半透明血色。
- 写皮下微血管、轻微红润、真实肤色变化。
- 减少“牛奶肌”“白皙无瑕”等会推向实色涂层的词。

## 常见失败

- 只写 skin texture，没有说明光如何穿过皮肤。
- 把皮肤写得过度红透，变成病态。
- 光源方向不明确，次表面散射没有发生条件。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]]
- [[20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume|皮肤油光镜面反射体积感]]
- [[20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法|颗粒灰度质感法]]

## 来源

- 掘金《重构 AI 人像真实感的 3 个底层变量》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776064879847.verified.md`
- raw source: `web/raw/2026-04-13_web_1776064879847.md`
