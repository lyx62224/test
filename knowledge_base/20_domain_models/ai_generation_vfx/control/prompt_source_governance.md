---
title: "Prompt 来源治理：每条样本必须可追溯"
description: "将每条 AI 视频 prompt 绑定 source 字段，记录官方文档、论文、博客或实测来源，避免来源不明的提示词污染知识库。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "prompt工程"
  - "来源治理"
  - "知识库质量"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition"
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# Prompt 来源治理：每条样本必须可追溯

## 定义

Prompt 来源治理是把每条提示词当成可审计资产管理：必须记录来源、模型、适用场景和必要参数，而不是只保存“看起来高级”的文本。

## 方法

- 每条 prompt 必带 source 字段，指向官方文档、论文、仓库手册或测评博客。
- 区分来源权威度：官方 PDF / Cookbook / DeepMind / 开源仓库手册优先；测评博客作为次级参考。
- 新增 prompt 先过来源、版本、模型公式三项检查，再进入库。

## 解决什么问题

- 避免来源不明导致不可复现。
- 避免 2024 年旧写法混进 2026 年模型工作流。
- 避免把不同模型的公式混成一个模糊模板。

## 常见失败

- 只保存 prompt，不保存模型版本和来源。
- 引用博客样例时不区分它是实测经验还是官方写法。
- 用“万能 prompt”覆盖所有模型。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy|Prompt 语料库组织：模型、场景、标签三维索引]]
