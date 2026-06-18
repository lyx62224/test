---
title: "交付评估 Schema：目标、缺陷、根因、修复、版本追踪"
description: "把 AI 视频交付评估拆成可复盘字段，定位问题来自 prompt、素材、模型、参数还是后期。"
domain: "delivery_evaluation_learning"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "Schema"
  - "交付评估"
  - "质量检查"
  - "修复闭环"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 交付评估 Schema：目标、缺陷、根因、修复、版本追踪

## 用途

交付评估 Schema 用来把“感觉不对”改成可定位、可修复、可追踪的质量判断。

## 必填字段

- `delivery_target`：平台、比例、时长、清晰度、是否商用、是否需要音频。
- `acceptance_criteria`：主体一致、动作成立、光影统一、叙事清楚、无明显结构错误。
- `defect_type`：漂移、变形、穿帮、过度干净、假细节、音画不合、风格跳变。
- `root_cause`：prompt 缺字段、素材角色不清、模型版本变化、参数不合适或后期断裂。
- `repair_action`：重写字段、换模型、换参考、拆镜头、后期遮盖或放弃。
- `version_trace`：模型版本、端点、生成日期、素材和 prompt 版本。
- `learning_note`：这次失败应该沉淀成哪个检查项。

## 生成前检查

- 是否有明确交付标准，而不是只看单帧好不好看。
- 缺陷是否定位到根因。
- 修复动作是否能进入下一轮生成或后期流程。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring|模型版本端点监控：用 GitHub Action 发现官方文档变化]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
