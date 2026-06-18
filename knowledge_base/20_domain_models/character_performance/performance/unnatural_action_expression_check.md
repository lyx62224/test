---
title: "动作与表情不自然检查"
description: "检查人物表情、姿势、重心和动作逻辑是否像真人，而不是只看画面是否清晰漂亮。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "表演"
  - "动作"
  - "表情"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md"
related_cards:
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
  - "20_domain_models/production_design/texture/repetitive_texture_pattern_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 动作与表情不自然检查

## 表演定义

动作与表情不自然，是指人物结构看似完整，但表情、姿势、重心、惯性和动作意图不像真实的人。

## 表达的心理状态

真实表演通常有视线、呼吸、重心、肩颈、手部等细微线索，而不是只有一个漂亮静态姿势。

## 可见身体线索

- 眼神：是否有明确注视点。
- 面部：表情是否和情境一致。
- 肩颈：是否有紧张、放松或受力状态。
- 手部：是否有动作意图。
- 重心：站姿和动作是否符合身体平衡。

## 常见失败

- 表情像机器微笑。
- 姿势漂亮但没有动作来源。
- 身体结构完整但没有重心和惯性。

## 处理建议

需要人物真实感时，优先把情绪拆成可见微动作，而不是只写 natural expression。

## 关联知识

- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]
- [[20_domain_models/production_design/texture/repetitive_texture_pattern_check|重复纹理与不自然秩序检查]]

## 来源

- 草内是芮《AI感到底什么是感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md`
