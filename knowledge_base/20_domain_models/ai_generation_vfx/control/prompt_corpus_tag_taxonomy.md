---
title: "Prompt 语料库组织：模型、场景、标签三维索引"
description: "将 301 条单模型 prompt 与 110 条跨模型矩阵按模型、场景分类和标签组织，避免 prompt 堆成不可检索文本堆。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "prompt语料库"
  - "标签体系"
  - "检索"
  - "场景分类"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition"
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_source_governance"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# Prompt 语料库组织：模型、场景、标签三维索引

## 定义

Prompt 语料库组织是把提示词拆成可检索资产：按模型归档，按场景分类，按标签横向筛选。

## 方法

- 单模型最佳实践按 model 存放，并用统一 id 前缀。
- 每条 prompt 至少打 3 个 tag，支持模型 + 分类 + 标签多选。
- 跨模型矩阵单独保存，服务模型转换和横向比较。

## 价值

- 接新需求时先定位场景，再看对应模型写法。
- 团队成员能复用同一套语料，而不是各自私藏 prompt。
- Web 工具可以直接消费 JSON 数据生成浏览器和矩阵页面。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
