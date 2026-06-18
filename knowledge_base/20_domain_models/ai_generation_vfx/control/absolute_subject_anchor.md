---
title: "绝对主体锚定法"
description: "复杂 AI 视频场景中先确定唯一绝对主体，其他元素降级为客体或环境，避免模型注意力分散。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "主体锚定"
  - "注意力控制"
  - "AI视频"
  - "prompt工程"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/角色锚定法"
  - "20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain"
  - "20_domain_models/blocking_staging_action/action/subject_object_priority_staging"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 绝对主体锚定法

## 定义

绝对主体锚定法，是在复杂 AI 视频 prompt 中先声明唯一核心主体，让模型把注意力、动作推演和画面资源集中到这个主体上。其他人物、车辆、建筑、天气和道具都作为客体或环境服务主体。

## 解决什么问题

解决复杂场景中多个元素抢注意力，导致主体变形、动作跑偏、背景反客为主的问题。

## 操作步骤

- 第一句先写主体身份和核心动作。
- 其他元素只写与主体的关系，不写成同等重要的主语。
- 背景元素降低动作幅度，例如静止、缓慢、虚化、低饱和。
- 必须多元素时，用逻辑链组织：主体动作 -> 平行元素 -> 触发事件 -> 环境反应。

## 提示词写法

```text
穿米色风衣的女人是画面唯一主体，她沿着纽约街角向左匀速行走；街边建筑保持静止，行人缓慢移动并作为背景；黄色出租车驶过斑马线，行人轻微侧身避让，所有客体动作都服务主体行走。
```

## 常见失败

- 每个元素都写得很具体，模型不知道谁最重要。
- 主体、配角、车辆、天气同时承担核心动作。
- 开头先写环境和氛围，主体动作埋在长描述中。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/角色锚定法|角色锚定法]]
- [[20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain|逻辑结构化 Prompt 模块链]]
- [[20_domain_models/blocking_staging_action/action/subject_object_priority_staging|主体-客体优先级调度]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
