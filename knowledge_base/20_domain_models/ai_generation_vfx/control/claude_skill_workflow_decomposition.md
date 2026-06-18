---
title: "Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开"
description: "将 AI 视频项目中的模型选型、跨模型翻译、单模型生成、剧情分镜和问题诊断拆成独立 Claude Skill。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Claude Skill"
  - "工作流"
  - "AI视频"
  - "工具化"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_source_governance"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开

## 定义

Claude Skill 工作流拆分是把大而全的视频生成助手拆成职责清晰的小技能：model-selector 做选型，prompt-translator 做跨模型迁移，单模型 prompter 负责公式化生成，storyboard 负责多镜头，debugger 负责问题诊断。

## 分工

- model-selector：根据需求推荐 1-3 个模型。
- prompt-translator：用跨模型矩阵做格式转换。
- seedance-prompter / kling-prompter / happyhorse-prompter：输出模型专属 prompt。
- seedance-storyboard：复杂剧情拆 3-5 个镜头。
- seedance-debugger：按 12 类问题定位根因并修复。

## 价值

降低单个助手的提示词负担，让每个技能只维护一套清晰规则和输出契约。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy|Prompt 语料库组织：模型、场景、标签三维索引]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
