---
title: "工具增强不是唯一真实感来源"
description: "SRPO、LoRA、细节增强模型只能补纹理，真实感仍要由光、镜头、动作、空间和物理反馈共同成立。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "工具边界"
  - "真实感"
  - "LoRA"
  - "ComfyUI"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067418749.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067418749.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067426231.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067426231.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067422181.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067422181.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement"
  - "20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora"
  - "20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
  - "20_domain_models/lighting_color/light_direction/skin_specular_realism"
created_at: "2026-05-22"
updated_at: "2026-05-22"
---

# 工具增强不是唯一真实感来源

## 定义

SRPO、真实皮肤 LoRA、Flux2-Klein 这类工具可以增强皮肤、头发、五官和细节，但它们不是完整真实感的来源。真实感还需要镜头、光源、动作、空间和物理反馈同时成立。

## 适用场景

- 已经有一张图，但皮肤、头发、五官细节偏假。
- 需要图生图修复或细节增强。
- 人物有塑料感，但构图和光线已经基本成立。

## 使用顺序

1. 先检查镜头、光线、空间和动作是否成立。
2. 再用工具补皮肤、头发、五官微细节。
3. 最后检查是否过度锐化、过度瑕疵或局部崩坏。

## 常见失败

- 把工具增强当作唯一真实感来源。
- 原图光线和空间不成立，只增强纹理，仍然假。
- 细节增强后毛孔、瑕疵过重，人物变脏或病态。

## 关联知识

- [[20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement|Flux2-Klein 细节增强写实流程]]
- [[20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora|真实皮肤微细节 LoRA]]
- [[20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow|SRPO 人物真实感增强工作流]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]
- [[20_domain_models/lighting_color/light_direction/skin_specular_realism|皮肤非均匀高光真实感]]

## 来源

- 有趣的80后程序员《SRPO 提升人物真实感》
- LiblibAI《真实皮肤质感无塑料感 2.0》
- DeepFace《Flux2-Klein Enhanced Details》
