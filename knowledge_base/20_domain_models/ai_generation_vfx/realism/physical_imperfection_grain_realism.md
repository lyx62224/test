---
title: "物理瑕疵颗粒真实感"
description: "用胶片颗粒、自然漏光、色散、轻微失焦等可控影像瑕疵打破 AI 默认的光滑塑料感。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "真实感"
  - "胶片颗粒"
  - "反塑料感"
  - "影像瑕疵"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.verified.md"
  - "../../../../web/raw/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/director_mindset_prompt_architecture"
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/skin_texture_micro_imperfection_prompting"
  - "20_domain_models/cinematography/lens_texture/optical_imperfection_layer"
related_domains:
  - "cinematography"
  - "lighting_color"
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# 物理瑕疵颗粒真实感

## 定义

物理瑕疵颗粒真实感，是在 AI 视频提示词中主动加入胶片颗粒、自然漏光、色散、轻微失焦等摄影缺陷，让画面从过度干净的数字质感回到真实镜头记录。

## 解决什么问题

解决 AI 视频人物像蜡像、画面像磨皮广告、细节太完美反而暴露算法味的问题。真实世界不是完全光滑的，可控瑕疵能中和 AI 的塑料感。

## 提示词写法

`subtle film grain, natural light leaks, slight chromatic aberration, imperfect focus, organic texture, not over-smoothed, cinematic physical roughness`

中文可写为：

`轻微胶片颗粒，自然漏光，轻微色散，少量对焦不准，真实物理粗糙感，避免塑料般光滑。`

## 常见失败

- 颗粒过强，画面变脏或低清晰。
- 只加颗粒，不处理人物皮肤、环境光和运动反馈。
- 仍然同时使用 flawless、perfect、ultra smooth 等完美化词。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/director_mindset_prompt_architecture|导演思维提示词架构]]
- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/skin_texture_micro_imperfection_prompting|皮肤纹理微瑕疵真实感]]
- [[20_domain_models/cinematography/lens_texture/optical_imperfection_layer|光学缺陷层]]
- [[20_domain_models/cinematography|cinematography]]
- [[20_domain_models/lighting_color|lighting_color]]

## 来源

- 设计师言炎《AIGC教程｜这3招给AI注入灵魂，真实到可怕》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.verified.md`
- raw source: `web/raw/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.md`
