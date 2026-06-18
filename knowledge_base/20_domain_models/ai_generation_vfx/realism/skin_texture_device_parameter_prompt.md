---
title: "设备参数触发皮肤微纹理"
description: "用高规格摄影设备和分辨率参数触发模型保留毛孔、绒毛、肤色不均和织物细节，避免 AI 人像出现过度磨皮的塑料脸。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "皮肤纹理"
  - "真实感"
  - "提示词参数"
  - "去AI味"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/森林系清晰-学院风干净的混合美学"
  - "20_domain_models/ai_generation_vfx/realism/anti_ai_plastic_four_dimension_prompt"
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/真实毛孔保留法"
  - "20_domain_models/lighting_color/light_direction/skin_specular_realism"
related_domains:
  - "cinematography"
  - "lighting_color"
  - "props_costume_makeup_hair"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 设备参数触发皮肤微纹理

## 定义

设备参数触发皮肤微纹理，是在 AI 人像或 AI 视频提示词里加入“8K 超写实、100MP、哈苏一亿像素拍摄”等摄影参数，利用模型对高端摄影语义的关联，要求画面保留毛孔、细小绒毛、肤色变化和面料织纹。

## 解决什么问题

用于修正人物脸部过度平滑、像塑料或陶瓷的失败画面。它强调“摄影锐度里的微瑕疵”，而不是把人物做得更干净。

## 可见线索

- 面部不是均匀色块，可见毛孔和细微肤色变化。
- 逆光或侧光下可见脸部、手臂或发际线附近的细小绒毛。
- 皮肤高光有油脂和体积感，不是玻璃或橡胶反光。
- 衣物、书页、木纹等材料也保留细节，不只有脸部变清晰。

## 提示词写法

`8K ultra realistic, 100MP, Hasselblad 100-megapixel photo, visible pores, natural skin texture, tiny facial fuzz, subtle skin color variation, no over-smoothed plastic skin.`

中文可写为：

`8K 超写实，100MP，哈苏一亿像素摄影，真实毛孔、自然皮肤纹理、细小面部绒毛、轻微肤色变化清晰可见，避免过度磨皮和塑料皮肤。`

## 常见失败

- 只写设备参数，不指定毛孔、绒毛和肤色变化，模型可能只提高锐度。
- 同时叠加过厚柔光或磨皮词，抵消微纹理。
- 皮肤纹理过强但光源没有方向，人物会变脏而不真实。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/森林系清晰-学院风干净的混合美学|森林系清晰+学院风干净的混合美学]]
- [[20_domain_models/ai_generation_vfx/realism/anti_ai_plastic_four_dimension_prompt|去 AI 假人感四维提示词]]
- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/真实毛孔保留法|真实毛孔保留法]]
- [[20_domain_models/lighting_color/light_direction/skin_specular_realism|皮肤非均匀高光真实感]]
- [[20_domain_models/cinematography|cinematography]]
- [[20_domain_models/lighting_color|lighting_color]]
- [[20_domain_models/props_costume_makeup_hair|props_costume_makeup_hair]]

## 来源

- 上德大象摄影课堂《为什么你的画面虚假？找准根源弱化 AI 特质》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.md`
