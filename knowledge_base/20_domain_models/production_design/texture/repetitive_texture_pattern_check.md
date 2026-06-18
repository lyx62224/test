---
title: "重复纹理与不自然秩序检查"
description: "检查背景纹理、群体对象和自然物是否过度重复、过度整齐，导致第一眼真、放大假。"
domain: "production_design"
subdomain: "texture"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "纹理"
  - "真实感"
  - "重复图案"
  - "自然随机性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md"
related_cards:
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 重复纹理与不自然秩序检查

## 定义

重复纹理与不自然秩序，是指 AI 生成大量看似复杂但彼此相似的细节，例如叶片、毛发、石头、羊群或背景纹样过度一致。

## 解决什么问题

定位“第一眼丰富，放大后假”的背景和环境细节问题。

## 检查方法

- 看同类物体是否长得过于一致。
- 看纹理排列是否过于整齐。
- 看自然对象是否缺少真实随机差异。

## 常见失败

- 群体对象复制感强。
- 背景纹理像无意义花纹。
- 真实世界应该有磨损、差异和随机性的位置过于干净。

## 关联知识

- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]

## 来源

- 草内是芮《AI感到底什么是感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md`
