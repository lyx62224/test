---
title: "Flux2-Klein 细节增强写实流程"
description: "用图生图细节增强 LoRA 把手绘、3D 渲染或基础 AI 图转向更真实的摄影质感。"
domain: "ai_generation_vfx"
subdomain: "tools"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Flux"
  - "LoRA"
  - "图生图"
  - "写实增强"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067422181.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067422181.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source"
  - "20_domain_models/ai_generation_vfx/tools/agent_video_director_skill"
  - "20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora"
  - "20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# Flux2-Klein 细节增强写实流程

## 定义

Flux2-Klein 细节增强流程，是在基础图像上使用写实细节 LoRA，重点增强皮肤、材质、毛发和小物件细节。

## 解决什么问题

解决基础模型生成的人像皮肤太光滑、材质像橡胶、细节不够真实的问题。

## 使用方式

- 更适合图生图，而不是纯文生图。
- 触发词可使用 `realistic`。
- 常见写法是 `Turn [目标] into a realistic photograph`。

## 适用边界

适合二次元/手绘/3D 渲染转写实、人像写真、产品图、室内场景精修；不应替代前期构图、光源和动作设计。

## 常见失败

- 只增强局部细节，整体光影仍然不真实。
- 过度依赖 realistic 触发词，缺少具体材质描述。
- 图生图一致性没有控制，角色身份漂移。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source|工具增强不是唯一真实感来源]]
- [[20_domain_models/ai_generation_vfx/tools/agent_video_director_skill|Agent 视频导演 Skill]]
- [[20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora|真实皮肤微细节 LoRA]]
- [[20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow|SRPO 人物真实感增强工作流]]

## 来源

- DeepFace《Flux2-Klein Enhanced Details》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067422181.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067422181.md`
