---
title: "逻辑结构化 Prompt 模块链"
description: "把复杂 AI 视频 prompt 组织成主体动作、平行场景、触发事件和环境反应的逻辑链，减少堆砌描述。"
domain: "ai_generation_vfx"
subdomain: "prompt_structure"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "结构化prompt"
  - "逻辑链"
  - "AI视频"
  - "提示词工程"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_anchor"
  - "20_domain_models/blocking_staging_action/action/core_action_priority"
  - "20_domain_models/blocking_staging_action/action/subject_object_priority_staging"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/lighting_color/continuity/emotion_directed_lighting_focus"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 逻辑结构化 Prompt 模块链

## 定义

逻辑结构化 Prompt 模块链，是把复杂 AI 视频提示词拆成有主次和因果关系的模块，而不是堆砌一长串形容词。

## 结构

```text
主体动作模块 + 平行场景模块 + 触发事件模块 + 环境反应模块
```

## 解决什么问题

解决 AI 只抓到局部关键词，却不知道元素之间关系的问题。结构化后，模型更容易识别主体、动作、客体和反应的优先级。

## 提示词写法

```text
穿着风衣的女人沿着街道向左走；
行人撑伞走向花店；
黄色出租车驶过斑马线，行人侧身避让；
电影质感，动作自然流畅。
```

## 常见失败

- 提示词过长，但没有主次关系。
- 把主体动作埋在环境和风格描述中。
- 每个模块都写成同等重要，导致模型注意力分散。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_anchor|绝对主体锚定法]]
- [[20_domain_models/blocking_staging_action/action/core_action_priority|核心动作优先法]]
- [[20_domain_models/blocking_staging_action/action/subject_object_priority_staging|主体-客体优先级调度]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/lighting_color/continuity/emotion_directed_lighting_focus|情绪导向的光影主体聚焦]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
