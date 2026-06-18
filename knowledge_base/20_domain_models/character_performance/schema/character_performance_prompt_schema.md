---
title: "人物表演 Schema：情绪、眼神、身体、重心、动作链"
description: "把人物表演拆成可见身体线索，让 AI 视频避免只写抽象情绪词。"
domain: "character_performance"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Schema"
  - "人物表演"
  - "微表情"
  - "身体语言"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_xiaohongshu_6a111d7d_ai-emotional-tension-techniques.verified.md"
  - "../../../10_verified_sources/records/2026-05-22_xiaohongshu_6a0ed99e_ai-character-micro-expression-prompts.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/character_performance/performance/emotion_externalization_prompting"
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 人物表演 Schema：情绪、眼神、身体、重心、动作链

## 用途

人物表演 Schema 用来把“悲伤、愤怒、紧张、害怕”改写成可见、可生成、可检查的身体和动作线索。

## 必填字段

- `emotion_state`：当前情绪和转变方向。
- `eye_behavior`：视线方向、眨眼频率、瞳孔/眼眶状态、回避或凝视。
- `face_muscle`：眉、嘴角、下颌、鼻翼、面部僵硬或松弛。
- `neck_shoulder`：肩颈收紧、塌陷、后仰、前倾、僵住。
- `hand_intent`：抓握、松开、遮挡、颤抖、整理、无意识小动作。
- `weight_shift`：身体重心、脚步稳定性、退缩或逼近。
- `action_chain`：表情、身体和手部动作的先后顺序。

## 生成前检查

- 是否只写了情绪词，没有身体证据。
- 眼神、手、肩颈和重心是否指向同一种心理状态。
- 动作链是否有前后变化，而不是单帧姿势。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/character_performance/performance/emotion_externalization_prompting|情绪外化：把心理状态写成可见身体线索]]
- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
