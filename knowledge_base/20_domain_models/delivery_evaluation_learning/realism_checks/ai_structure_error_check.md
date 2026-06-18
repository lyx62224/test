---
title: "AI 局部结构错误检查"
description: "检查手指、眼睛、肢体数量和局部器官形状，定位最容易暴露 AI 感的结构问题。"
domain: "delivery_evaluation_learning"
subdomain: "realism_checks"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "质量检查"
  - "AI感"
  - "结构错误"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md"
related_cards:
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
  - "20_domain_models/production_design/texture/repetitive_texture_pattern_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# AI 局部结构错误检查

## 定义

局部结构错误是 AI 生成中手、眼、肢体、器官等局部形状或数量不符合真实世界结构的情况。

## 检查方法

- 放大检查手指数量和关节逻辑。
- 检查眼睛、牙齿、耳朵、手部等复杂部位。
- 检查肢体是否有多余、缺失或连接不合理。

## 常见失败

- 远看很真，局部一放大就露馅。
- 身体结构完整但关节动作不可能。
- 画面主体越重要，局部结构错误越不能容忍。

## 处理建议

商业项目中，关键人物脸、手和复杂肢体可以优先使用实拍或参考图控制，不要完全赌模型。

## 关联知识

- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]
- [[20_domain_models/production_design/texture/repetitive_texture_pattern_check|重复纹理与不自然秩序检查]]

## 来源

- 草内是芮《AI感到底什么是感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1YMDWYpEUv_ai-gan-realism-analysis.md`
