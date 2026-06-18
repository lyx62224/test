---
title: "情绪导向的光影主体聚焦"
description: "光影和色彩必须服务主体情绪，通过主体暖光、背景弱化和冷暖对比避免环境光抢走注意力。"
domain: "lighting_color"
subdomain: "continuity"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "光影情绪"
  - "主体聚焦"
  - "冷暖对比"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/blocking_staging_action/action/core_action_priority"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/lighting_color/color/palette_ratio_control"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
  - "20_domain_models/lighting_color/light_direction/side_light_inner_conflict"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 情绪导向的光影主体聚焦

## 定义

情绪导向的光影主体聚焦，是根据主体情绪设定光源、色温、背景亮度和冷暖关系，让光影服务主体表达，而不是平均美化整个画面。

## 解决什么问题

解决背景光影太强、色彩太杂、主体被环境淹没的问题。

## 操作步骤

- 先确定主体情绪，例如孤独、落寞、紧张、温暖。
- 主体身上保留最明确的情绪光源。
- 背景光影弱化，避免抢主体。
- 用冷暖对比强化情绪关系。

## 提示词写法

```text
孤独落寞情绪：暖黄色街灯从主体侧方打光，在地面形成细长影子；整体环境为低饱和冷蓝调，背景光影弱化，只有主体身上的暖光形成情绪焦点。
```

## 常见失败

- 背景霓虹或光斑太强，主体不再是视觉中心。
- 光影只是装饰，没有对应主体情绪。
- 冷暖关系混乱，没有明确主色和辅助色。

## 关联知识

- [[20_domain_models/blocking_staging_action/action/core_action_priority|核心动作优先法]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/lighting_color/color/palette_ratio_control|调色盘比例控制]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]
- [[20_domain_models/lighting_color/light_direction/side_light_inner_conflict|侧光表现内心冲突]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
