---
title: "假细节密度检查"
description: "识别 AI 画面中“细节很多但不成立”的假丰富问题，避免把过密纹理误认为真实。"
domain: "delivery_evaluation_learning"
subdomain: "realism_checks"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "质量检查"
  - "假细节"
  - "真实感"
  - "AI感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
  - "20_domain_models/production_design/texture/repetitive_texture_pattern_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 假细节密度检查

## 定义

假细节密度是指画面看起来细节很多、纹理很密，但这些细节没有真实物理来源，放大后不能单独成立。

## 解决什么问题

解决“很精致但还是假”的 AI 图像和关键帧问题。

## 检查方法

- 细节是否能解释为真实物体或材质。
- 纹理是否只是模型补出来的噪声。
- 细节密度是否服务主体，而不是均匀铺满全画面。

## 常见失败

- 误以为越复杂越真实。
- 背景全是无意义噪声细节。
- 局部纹理无法对应具体材质或结构。

## 处理建议

真实感不是细节越多越好，而是细节要有来源、差异和物理逻辑。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]
- [[20_domain_models/production_design/texture/repetitive_texture_pattern_check|重复纹理与不自然秩序检查]]

## 来源

- 草内是芮《AI感到底什么是感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md`
