---
title: "真实皮肤微细节 LoRA"
description: "通过毛孔、绒毛、色斑、红血丝、油光和皮下色彩变化，降低 AI 人像塑料感。"
domain: "ai_generation_vfx"
subdomain: "tools"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "LoRA"
  - "皮肤质感"
  - "人物真实感"
  - "Qwen"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067426231.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067426231.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement"
  - "20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow"
  - "20_domain_models/lighting_color/light_direction/skin_specular_realism"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 真实皮肤微细节 LoRA

## 定义

真实皮肤微细节 LoRA 是专门强化皮肤生理细节的模型/参数组合，让人像从光滑假皮转向原相机质感。

## 可增强的细节

- 毛孔、细小皱纹、脸部绒毛。
- 痣、色斑、红血丝、黑眼圈。
- 鼻梁、颧骨的层次高光和轻微油光。
- 脸颊、鼻头、关节处的皮下微红。

## 推荐参数线索

来源建议使用 Qwen-Image-Lightning-8steps-V2.0，Strength 约 0.75，Sampler: er_sde，Scheduler: beta57。具体参数应按模型版本和平台复核。

## 适用边界

适合写实人像、近景、特写、人物关键帧；对远景人物、卡通角色或高度精修广告图应谨慎使用。

## 常见失败

- 毛孔和瑕疵过重，变成脏皮肤。
- 只处理皮肤，眼睛、头发、服装仍然像塑料。
- 高光没有跟随皮肤纹理和脸部结构。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source|工具增强不是唯一真实感来源]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement|Flux2-Klein 细节增强写实流程]]
- [[20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow|SRPO 人物真实感增强工作流]]
- [[20_domain_models/lighting_color/light_direction/skin_specular_realism|皮肤非均匀高光真实感]]

## 来源

- LiblibAI《真实皮肤质感无塑料感 2.0》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067426231.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067426231.md`
