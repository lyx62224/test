---
title: "AI 视频模型选型决策树"
description: "按编辑、数字人、音频、中文、物理、本地部署、时长等需求维度选择 1-3 个合适视频模型。"
domain: "ai_generation_vfx"
subdomain: "model_selection"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "模型选型"
  - "AI视频模型"
  - "决策树"
  - "企业项目"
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

# AI 视频模型选型决策树

## 定义

AI 视频模型选型决策树用需求约束先分流，再推荐模型。关键维度包括是否编辑已有视频、是否需要数字人对口型、是否需要多人对话和原生音频、中文能力、物理仿真、本地部署、时长和预算。

## 典型分流

- 编辑已有视频：优先 Runway Aleph。
- 数字人 / 对口型：优先 Wan。
- 多人对话 + 原生音频：优先 Veo。
- 中文剧情 / 中式美学：优先 Kling 或即梦。
- 极致物理动作：优先 Hailuo 或 Sora。
- 本地部署 / LoRA：优先 Hunyuan、LTX、Mochi、CogVideoX。

## 使用方式

先问 3-4 个决定性问题，不要一次问完整表。输出最佳模型、备选模型、对应 skill、方法论和平台限制。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]]
- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
