---
title: "跨模型 Prompt 矩阵：用同一场景对齐不同模型写法"
description: "用 10 个固定场景 × 11 个模型构建 110 条对照 prompt，为模型选型、翻译和 A/B 测试提供基准。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "跨模型矩阵"
  - "prompt翻译"
  - "A/B测试"
  - "模型选型"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_source_governance"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 跨模型 Prompt 矩阵：用同一场景对齐不同模型写法

## 定义

跨模型 Prompt 矩阵是把同一个核心场景在多个模型上分别按官方公式重写，形成横向对照表。它不是 prompt 大全，而是模型差异的校准基准。

## 结构

- 10 个场景：产品广告、双人对话、物理动作、图生视频、多人会议、恐怖悬疑、自然延时、抽象艺术、武侠、萌宠。
- 11 个商业模型：每个场景每个模型一条专属 prompt。
- 每条保留 core anchor：主体、场景、动作、情绪不变，只变模型公式。

## 用途

- 看清同一需求在不同模型上的写法差异。
- 作为 prompt-translator 的 few-shot 查表基准。
- 未来补 effect_video_url 后，可升级为视频效果对照矩阵。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy|Prompt 语料库组织：模型、场景、标签三维索引]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
