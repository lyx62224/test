---
title: "视频生成约束词分类：稳定、风格、主体、镜头、音频"
description: "约束词应按问题类型组织，分别控制画面稳定性、风格一致性、主体一致性、镜头稳定性和音频干净度。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "约束词"
  - "negative prompt"
  - "稳定性"
  - "质量控制"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition"
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_source_governance"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 视频生成约束词分类：稳定、风格、主体、镜头、音频

## 定义

约束词不是固定尾巴，而是按风险分类的控制项。不同问题需要不同约束，不能把所有 negative 词无差别堆在一起。

## 分类

- 画面稳定性：避免 flicker、warping、distortion。
- 风格一致性：避免 style drift、cartoonish、plastic。
- 主体一致性：避免 duplicated person、twin、identity drift。
- 镜头稳定性：避免 shaky camera、unwanted zoom、random cuts。
- 音频干净度：避免 noise、unwanted subtitles、logo、watermark。

## 注意

约束词之间不能矛盾。比如既要求强烈运动模糊，又要求每帧绝对清晰，模型会难以执行。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy|Prompt 语料库组织：模型、场景、标签三维索引]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
