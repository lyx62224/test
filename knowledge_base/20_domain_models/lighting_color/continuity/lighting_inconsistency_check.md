---
title: "光影不统一检查"
description: "检查主光方向、阴影、光色和主体背景是否处在同一个光环境中。"
domain: "lighting_color"
subdomain: "continuity"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "光影"
  - "光源方向"
  - "阴影"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md"
related_cards:
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check"
  - "20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism"
  - "20_domain_models/production_design/texture/repetitive_texture_pattern_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 光影不统一检查

## 定义

光影不统一是指同一画面中光源方向、色温、阴影或主体与背景的受光关系互相冲突。

## 情绪作用

统一光影会让画面可信；冲突光影会让观众感到主体像被贴上去，或场景不在同一个物理空间。

## 检查方法

- 主光从哪来。
- 阴影往哪走。
- 主体和背景色温是否一致。
- 是否存在多个互相冲突的光源。
- 光影是否过于完美，反而不像真实摄影。

## 常见失败

- 人物脸上的光和背景光源方向相反。
- 阴影没有落点。
- 主体像棚拍，背景像自然光。

## 关联知识

- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]]
- [[20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism|方向硬光压掉 AI 柔光感]]
- [[20_domain_models/production_design/texture/repetitive_texture_pattern_check|重复纹理与不自然秩序检查]]

## 来源

- 草内是芮《AI感到底什么是感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md`
