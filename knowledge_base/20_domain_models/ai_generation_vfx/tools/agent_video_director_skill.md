---
title: "Agent 视频导演 Skill"
description: "把 Agent Skill 当作视频导演工作流使用，让模型先完成素材分析、镜头设计和提示词组装，再进入生成。"
domain: "ai_generation_vfx"
subdomain: "tools"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Agent Skill"
  - "视频生成"
  - "Seedance"
  - "工作流"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md"
  - "../../../../web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/control/seedance_8_element_formula"
  - "20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora"
  - "20_domain_models/delivery_evaluation_learning/monitoring/video_generation_api_execution_boundary"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# Agent 视频导演 Skill

## 定义

Agent 视频导演 Skill 是把 AI 视频生成前的创意判断、素材解读、镜头设计、提示词组装和执行检查写成固定流程，让 Agent 不只是输出提示词，而是先承担一部分导演和分镜师的工作。

## 解决什么问题

解决普通 prompt 包只能给词、不能判断镜头意图的问题。视频生成失败经常不是词不够华丽，而是没有明确主体动作、镜头运动、素材约束、时间变化和交付目标。

## 适用场景

- 用 Seedance、即梦、可灵、Runway、Veo 等模型做短片、广告、角色片段。
- 用户只有一张图、一个主题或几段参考素材，需要转成可执行视频提示词。
- 同一套素材要连续生成多条镜头，需要保持角色、产品或风格稳定。
- Agent 能调用 API 或脚本，需要在提交任务前做边界检查。

## 操作要点

- 先判断输入素材类型：文本、首帧、尾帧、角色参考、视频运动参考、音频节奏参考。
- 再明确镜头目标：展示、登场、情绪收束、动作连续、空间揭示、风格复刻。
- 把 prompt 拆成镜头级结构：主体、动作、场景、镜头、光影、节奏、参考约束。
- 输出前检查是否存在互相冲突的指令，例如复杂动作叠复杂运镜、首尾帧方向不一致、参考素材角色混淆。
- 只有在素材角色和提示词稳定后，才进入 API 或模型提交。

## 常见误区

- 把 Skill 当成提示词合集，只复制词库，不执行分析流程。
- 一上来就调用生成接口，没有确认素材是否可上传、模型参数是否匹配。
- 只写电影感、大片感、运镜丰富，没有说明镜头为什么动。
- 把多个镜头塞进一个 5-8 秒视频，导致模型无法稳定执行。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/control/seedance_8_element_formula|Seedance 8 要素工程化提示词]]
- [[20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora|真实皮肤微细节 LoRA]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/video_generation_api_execution_boundary|视频生成 API 执行边界]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]

## 来源

- verified source: `knowledge_base/10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md`
- raw source: `web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md`
