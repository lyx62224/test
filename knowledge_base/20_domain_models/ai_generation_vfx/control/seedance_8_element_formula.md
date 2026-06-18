---
title: "Seedance 8 要素工程化提示词"
description: "用精准主体、动作细节、场景环境、光影色调、镜头运镜、视觉风格、画质、约束条件组织 Seedance 类视频 prompt。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Seedance"
  - "8要素"
  - "prompt公式"
  - "视频生成"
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

# Seedance 8 要素工程化提示词

## 公式

精准主体 + 动作细节 + 场景环境 + 光影色调 + 镜头运镜 + 视觉风格 + 画质 + 约束条件。

## 方法

- 主体写稳定识别特征，不只写抽象身份。
- 动作写具体身体部位、速度、强度和终点。
- 镜头只指定一种主要运动，避免推拉摇移同时堆叠。
- 约束条件至少包含 no watermark / no logo / 稳定主体等。

## 适用场景

单镜头复杂叙事、多主体、产品广告、电影感短片。剧情复杂时升级为分镜时序。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
