---
title: "人物三视图与细节锁定"
description: "用人物三视图、下半身细节图和服饰解析锁定角色五官、发型、服装、比例和配饰，降低多镜头角色漂移。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "角色一致性"
  - "人物三视图"
  - "参考图"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/editing_continuity/storyboard/segmented_shot_continuity_generation"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 人物三视图与细节锁定

## 定义

人物三视图与细节锁定，是在多镜头生成前准备角色正面、侧面、背面参考，以及服饰、发饰、鞋履、裙摆、腰带、配饰等细节图，让模型在换机位时仍识别为同一个人。

## 解决什么问题

解决 AI 视频多段生成时角色五官、发型、服装细节、全身比例漂移的问题。

## 必备素材

- 人物三视图：正面、侧面、背面。
- 人物信息：姓名、年龄、身份、性格、设定。
- 服饰解析：领口刺绣、衣袖纹样、发簪、鞋、腰间系带、流苏、裙摆层次。
- 全身比例参考：头身比、肩宽、衣摆长度、鞋履露出程度。

## 提示词写法

```text
角色参考图包含正面、侧面、背面和下半身细节图。
生成所有镜头时保持林婉清的五官、发型、素雅汉服、领口刺绣、衣袖纹样、发簪、腰间系带、流苏配饰、裙摆层次和全身比例一致。
```

## 常见失败

- 只有正面图，侧面和背面镜头会重造服装。
- 只写“同一个角色”，没有列出要锁定的视觉细节。
- 每段视频单独生成，角色参考没有持续传递。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/editing_continuity/storyboard/segmented_shot_continuity_generation|分段镜头连续生成]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]

## 来源

- 小红书《沉浸式｜场景一致性》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.md`
