---
title: "SRPO 人物真实感增强工作流"
description: "用 SRPO 类模型和 ComfyUI 工作流增强 AI 人像的皮肤、头发和五官细节。"
domain: "ai_generation_vfx"
subdomain: "tools"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "SRPO"
  - "ComfyUI"
  - "人物真实感"
  - "工具工作流"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067418749.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067418749.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/tools/agent_video_director_skill"
  - "20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement"
  - "20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# SRPO 人物真实感增强工作流

## 定义

SRPO 人物真实感增强工作流，是把已有或新生成的人像送入专门增强细节的模型/节点流程，改善皮肤、头发和五官的真实质感。

## 解决什么问题

适合处理普通 AI 人像放大后发糊、皮肤像塑料娃娃、头发和五官细节不够的问题。

## 使用方式

- 文生图：从零搭建标准生成流程。
- 图生图：把已有图片作为输入，修复和增强真实感。
- 在 ComfyUI / RunningHub 类工作流里运行，重点观察前后对比。

## 适用边界

它偏工具增强，不等于通用电影语言。适合人物肖像和关键帧精修；不适合替代分镜、表演、光影和空间设计。

## 常见失败

- 把工具增强当成唯一真实感来源。
- 只增强脸，忽略身体、服装和背景的真实一致性。
- 细节增强过度，产生假细节密度。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source|工具增强不是唯一真实感来源]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/tools/agent_video_director_skill|Agent 视频导演 Skill]]
- [[20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement|Flux2-Klein 细节增强写实流程]]
- [[20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora|真实皮肤微细节 LoRA]]

## 来源

- 有趣的80后程序员《SRPO 提升人物真实感》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067418749.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067418749.md`
