---
title: "道具服装妆发 Schema：身份、状态、连续性、动作功能"
description: "把道具、服装、妆发写成角色身份和镜头动作的约束，而不是只写外观形容词。"
domain: "props_costume_makeup_hair"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "道具"
  - "服装"
  - "妆发"
source_refs:
  - "../../../10_verified_sources/records/2026-05-20_xiaohongshu_69857569_69857569000000001a020909.verified.md"
  - "../../../10_verified_sources/records/2026-05-26_x_lanshu-awesome-ai-video-kit.verified.md"
related_cards:
  - "20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema"
  - "20_domain_models/production_design/schema/production_design_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/props/道具叙事"
  - "20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema"
  - "20_domain_models/world_context/schema/world_context_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 道具服装妆发 Schema：身份、状态、连续性、动作功能

## 用途

道具服装妆发 Schema 用来锁定人物身份、职业、状态和跨镜头连续性，同时让物件能参与动作。

## 必填字段

- `identity_marker`：职业、阶层、时代、组织归属或个人品味。
- `state_marker`：干净、潮湿、破损、沾灰、血迹、汗渍、褶皱。
- `continuity_lock`：跨镜头必须保持的颜色、款式、发型、饰品、道具位置。
- `action_function`：道具被拿起、递出、藏起、摔落、挡住或触发事件。
- `material_behavior`：布料、金属、皮革、玻璃、纸张在光线和动作中的反馈。
- `forbidden_variation`：不能变形、换色、消失、换手或多出复制品的部分。

## 生成前检查

- 服装状态是否随剧情变化。
- 道具是否有动作功能，而不是只作为装饰。
- 发型、饰品、服装是否跨镜头漂移。

## 关联知识

- [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]]
- [[20_domain_models/production_design/schema/production_design_prompt_schema|美术置景 Schema：材质、陈设、生活痕迹、视觉符号]]
- [[20_domain_models/props_costume_makeup_hair/props/道具叙事|道具叙事]]
- [[20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema|故事戏剧 Schema：目标、冲突、信息释放、情绪转折]]
- [[20_domain_models/world_context/schema/world_context_prompt_schema|世界语境 Schema：时代、社会规则、职业阶层、文化细节]]
