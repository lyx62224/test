---
title: "AI 生成控制 Schema：模型、素材角色、约束、失败诊断"
description: "把 AI 视频生成任务拆成模型选择、素材角色、提示词结构、约束词和失败诊断闭环。"
domain: "ai_generation_vfx"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Schema"
  - "AI视频"
  - "生成控制"
  - "Prompt工程"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/prompt_source_governance"
  - "20_domain_models/ai_generation_vfx/model_selection/ai_video_model_selection_decision_tree"
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/world_context/schema/world_context_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# AI 生成控制 Schema：模型、素材角色、约束、失败诊断

## 用途

AI 生成控制 Schema 用于把一次视频生成任务从“写一段 prompt”升级为可复盘的工程单元。

## 必填字段

- `target_model`：模型、版本、平台限制、是否支持音频/首尾帧/参考图。
- `source_assets`：人物参考、场景参考、首帧、尾帧、动作参考、音频参考。
- `asset_roles`：每个素材负责身份、姿态、风格、运动、节奏还是构图。
- `prompt_formula`：目标模型对应的字段结构，而不是通用长段落。
- `positive_constraints`：主体、动作、场景、光影、镜头、音频、质感。
- `negative_constraints`：字幕、水印、漂移、重复主体、错手、风格跳变、音画不合。
- `failure_diagnosis`：失败类型、可能根因、下一轮修复动作。

## 生成前检查

- 模型公式是否匹配目标模型。
- 每个素材是否有明确职责。
- 失败后是否能追溯到 prompt、素材、模型版本或参数。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]]
- [[20_domain_models/ai_generation_vfx/model_selection/ai_video_model_selection_decision_tree|AI 视频模型选型决策树]]
- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/world_context/schema/world_context_prompt_schema|世界语境 Schema：时代、社会规则、职业阶层、文化细节]]
