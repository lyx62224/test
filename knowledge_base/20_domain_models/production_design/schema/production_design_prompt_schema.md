---
title: "美术置景 Schema：材质、陈设、生活痕迹、视觉符号"
description: "用美术置景字段控制场景可信度，让环境透露人物、时代和故事状态。"
domain: "production_design"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "美术"
  - "置景"
  - "环境质感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-20_xiaohongshu_69857569_69857569000000001a020909.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/production_design/material/non_plastic_stylized_material"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema"
  - "20_domain_models/world_context/schema/world_context_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 美术置景 Schema：材质、陈设、生活痕迹、视觉符号

## 用途

美术置景 Schema 把“好看的背景”转成可审计的场景资产，重点是环境如何透露人物关系、时代、阶层和故事压力。

## 必填字段

- `material_palette`：主材质、次材质、表面磨损、反光或吸光特性。
- `set_dressing`：家具、陈设、墙面、地面、门窗、可移动物。
- `lived_in_marks`：灰尘、污渍、折痕、使用痕迹、维修痕迹。
- `symbolic_objects`：能表达权力、记忆、职业、危险或欲望的视觉符号。
- `order_level`：整洁、凌乱、临时搭建、废弃、过度维护。
- `production_boundary`：哪些元素必须统一，哪些可以随机变化。

## 生成前检查

- 场景是否能体现人物身份和故事阶段。
- 材质是否互相冲突。
- 置景是否过度干净，缺少生活痕迹。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/production_design/material/non_plastic_stylized_material|非塑料化风格材质]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema|故事戏剧 Schema：目标、冲突、信息释放、情绪转折]]
- [[20_domain_models/world_context/schema/world_context_prompt_schema|世界语境 Schema：时代、社会规则、职业阶层、文化细节]]
