---
title: "模型专属公式：不要把不同视频模型揉成通用模板"
description: "Sora、Veo、Kling、Seedance、Wan 等模型各有官方结构，跨模型复用时应转换公式，而不是直接粘贴同一 prompt。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "模型公式"
  - "跨模型"
  - "prompt工程"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../../web/raw/lanshu-awesome-ai-video-kit/2026-05-26_lanshu-awesome-ai-video-kit.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition"
  - "20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix"
  - "20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy"
  - "20_domain_models/ai_generation_vfx/control/prompt_source_governance"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 模型专属公式：不要把不同视频模型揉成通用模板

## 定义

模型专属公式是指每个视频模型按自己的输入偏好组织 prompt：Sora 用分层 Shot List，Veo 用 8 元素并显式 Dialogue/Audio，Kling 用 Scene/Characters/Action/Camera/Audio & Style，Seedance 用 8 要素工程指令，Wan 用 Entity/Scene/Motion/Sound。

## 方法

- 先判断目标模型，再选择该模型的官方结构。
- 跨模型迁移时保留语义内容，重写字段标签、段落结构、措辞密度和音频标记。
- 不用一个“高级电影感模板”套所有模型。

## 适用场景

- 同一广告脚本要分别跑 Sora、Kling、Veo。
- 旧模型停服或效果下降，需要迁移 prompt。
- 企业项目需要稳定复现而不是靠单次灵感。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy|Prompt 语料库组织：模型、场景、标签三维索引]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
