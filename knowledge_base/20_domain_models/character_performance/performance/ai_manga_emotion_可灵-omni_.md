---
title: "AI漫剧情绪提示词：--"
description: "AI模型会优先抓取视觉化最强、动作最明确的提示词，并可能为此牺牲其他元素。当多个强动作并存时，模型会过度强化某一动作（如双手合十），导致身体扭曲、头部变形等问题。解决方法是识别并删除或弱化高干扰动作，降低动作之间的竞争冲突。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "表演"
  - "情绪提示词"
  - "AI漫剧"
  - "可灵 Omni"
  - "视频 3.0 Omni | 1080p"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.md"
related_cards:
  - "20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_1080p"
  - "20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_具体示例"
  - "20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_可灵-omni"
  - "20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_图片-主体先缓缓抬头望向前方背景中的巨大佛像-目光停留片刻-随后主体动作极其克制地将双手缓缓抬至胸前-在双手合十之后-人物慢慢俯身参拜"
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# AI漫剧情绪提示词：--

## 表演定义

-- 是 AI 角色表演中的一种可灵 Omni类情绪提示词，用来把“视频 3.0 Omni | 1080p”转成可见的面部、眼神和身体线索。

## 表达的心理状态

可灵 Omni：视频 3.0 Omni | 1080p。

## 可见身体线索

AI模型会优先抓取视觉化最强、动作最明确的提示词，并可能为此牺牲其他元素。当多个强动作并存时，模型会过度强化某一动作（如双手合十），导致身体扭曲、头部变形等问题。解决方法是识别并删除或弱化高干扰动作，降低动作之间的竞争冲突。

## 提示词写法

`AI模型会优先抓取视觉化最强、动作最明确的提示词，并可能为此牺牲其他元素。当多个强动作并存时，模型会过度强化某一动作（如双手合十），导致身体扭曲、头部变形等问题。解决方法是识别并删除或弱化高干扰动作，降低动作之间的竞争冲突。`

## 常见失败

- 只写“--”这个情绪词，没有拆成眼神、嘴角、眉头、身体状态。
- 表情强度和剧情状态不匹配。
- 面部有情绪，但身体、肩颈、手部没有同步反应。

## 关联知识

- [[20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_1080p|AI漫剧情绪提示词：1080p]]
- [[20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_具体示例|AI漫剧情绪提示词：**具体示例**：]]
- [[20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_可灵-omni|AI漫剧情绪提示词：可灵 Omni]]
- [[20_domain_models/character_performance/performance/ai_manga_emotion_可灵-omni_图片-主体先缓缓抬头望向前方背景中的巨大佛像-目光停留片刻-随后主体动作极其克制地将双手缓缓抬至胸前-在双手合十之后-人物慢慢俯身参拜|AI漫剧情绪提示词：@图片 主体先缓缓抬头望向前方背景中的巨大佛像，目光停留片刻，随后主体动作极其克制地将双手缓缓抬至胸前，在双手合十之后，人物慢慢俯身参拜。]]
- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]

## 来源

- unknown《新手必看！一个能快速修正提示词的写作思路》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_69d37637_ai-manga-emotion-prompts.md`
