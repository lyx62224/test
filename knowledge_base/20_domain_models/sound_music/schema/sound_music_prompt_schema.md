---
title: "声音音乐 Schema：环境声、定向音效、对白、音乐、声画关系"
description: "把声音写成可分层的生成约束，明确哪些声音来自环境、动作、角色和情绪。"
domain: "sound_music"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "声音"
  - "音效"
  - "声画关系"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../10_verified_sources/records/2026-04-09_web_1775736147003.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/delivery_evaluation_learning/schema/delivery_evaluation_prompt_schema"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/sound_music/prompting/native_audio_prompt_layers"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 声音音乐 Schema：环境声、定向音效、对白、音乐、声画关系

## 用途

声音音乐 Schema 用于支持原生音频模型或后期配音设计，避免声音只写成“紧张音乐”这种抽象词。

## 必填字段

- `ambient_bed`：风、雨、街噪、室内电流、远处人声等环境底噪。
- `diegetic_fx`：画面内动作产生的声音，例如脚步、布料摩擦、门轴、玻璃。
- `directional_cue`：声音来自画面左侧、背后、远处、门外或近处。
- `dialogue_layer`：对白、喘息、停顿、口型同步和语言风格。
- `music_intent`：音乐是否存在，服务悬念、压迫、温暖、反讽或节奏推进。
- `sound_picture_relation`：声画同步、声画错位、先声后画、静默压迫。

## 生成前检查

- 音效是否能对应画面内可见动作。
- 音乐是否抢走对白或环境信息。
- 声音方向是否帮助观众理解空间。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/delivery_evaluation_learning/schema/delivery_evaluation_prompt_schema|交付评估 Schema：目标、缺陷、根因、修复、版本追踪]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/sound_music/prompting/native_audio_prompt_layers|原生音频提示：环境音、定向音效、对白、完整音景分层]]
