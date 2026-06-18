---
title: "世界语境 Schema：时代、社会规则、职业阶层、文化细节"
description: "生成 AI 视频前先定义世界语境，避免人物、服装、场景和行为逻辑互相冲突。"
domain: "world_context"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "世界观"
  - "语境"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-20_xiaohongshu_69857569_69857569000000001a020909.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/schema/generation_control_prompt_schema"
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/production_design/schema/production_design_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 世界语境 Schema：时代、社会规则、职业阶层、文化细节

## 用途

世界语境不是背景介绍，而是约束角色行为、服装道具、建筑材料、语言风格和镜头气质的上层规则。

## 必填字段

- `time_period`：时代、年份区间、昼夜和季节。
- `location_culture`：地域、文化习俗、语言文字、禁忌和符号。
- `social_rules`：权力关系、职业秩序、阶层差异、公共行为边界。
- `technology_level`：交通、通信、照明、武器、媒体设备。
- `daily_life_texture`：生活痕迹、消费水平、磨损程度、环境维护状态。
- `visual_taboo`：不该出现的现代物、错误文字、错误服装、错误材质。

## 生成前检查

- 人物行为是否符合时代和社会规则。
- 场景、道具、服装是否属于同一文化和技术水平。
- 画面里有没有穿帮物，例如现代塑料、错误招牌、跨时代灯具。

## 关联知识

- [[20_domain_models/ai_generation_vfx/schema/generation_control_prompt_schema|AI 生成控制 Schema：模型、素材角色、约束、失败诊断]]
- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/production_design/schema/production_design_prompt_schema|美术置景 Schema：材质、陈设、生活痕迹、视觉符号]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema|故事戏剧 Schema：目标、冲突、信息释放、情绪转折]]
