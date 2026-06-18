---
title: "皮肤纹理微瑕疵真实感"
description: "用毛孔、绒毛、细小肤色差和摄影级解析力保留皮肤微纹理，抵消 AI 默认磨皮和塑料脸。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "皮肤纹理"
  - "微瑕疵"
  - "真人感"
  - "去AI感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/photographic_mechanism_prompt_translation"
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/physiological_noise_texture"
  - "20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume"
  - "20_domain_models/ai_generation_vfx/realism/skin_texture_device_parameter_prompt"
  - "20_domain_models/lighting_color/light_direction/translucent_natural_light_prompting"
  - "20_domain_models/style_genre_reference/visual_consistency/mixed_aesthetic_style_unification"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 皮肤纹理微瑕疵真实感

## 定义

皮肤纹理微瑕疵真实感，是在提示词中主动保留皮肤的毛孔、细小绒毛、轻微肤色差、局部油光和真实解析力，让人物不被模型默认美化成塑料假脸。

## 解决什么问题

AI 人像容易过度磨皮：脸部太光、太均匀、没有生理纹理。微纹理不是脏点，而是真人皮肤存在于镜头前的证据。

## 提示词要点

- 正向写真实纹理：visible pores、tiny facial vellus hair、subtle uneven skin tone、natural skin texture。
- 用摄影解析力触发材质：8K ultra realistic、100MP、medium format portrait、high resolution skin detail。
- 控制美化词：少用 flawless、perfect smooth skin、porcelain skin。
- 保留光线互动：毛孔和细绒毛需要被侧光或柔和边缘光照出来。

## 示例

```text
写实人像，100MP 中画幅摄影质感，脸颊可见自然毛孔、细小绒毛和轻微肤色差，皮肤有柔和侧光下的真实纹理，不是磨皮塑料质感。
```

## 常见失败

- 只堆 8K、100MP，没有写具体皮肤细节。
- 瑕疵过多，人物变脏或病态。
- 柔光滤镜太厚，把刚建立的纹理又抹掉。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/photographic_mechanism_prompt_translation|摄影机制提示词转译]]
- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]]
- [[20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume|皮肤油光镜面反射体积感]]
- [[20_domain_models/ai_generation_vfx/realism/skin_texture_device_parameter_prompt|设备参数触发皮肤微纹理]]
- [[20_domain_models/lighting_color/light_direction/translucent_natural_light_prompting|通透自然光与发丝边缘高光]]
- [[20_domain_models/style_genre_reference/visual_consistency/mixed_aesthetic_style_unification|混合美学统一去数码感]]

## 来源

- 上德大象摄影课堂《为什么你的画面虚假？找准根源弱化 AI 特质》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.md`
