---
title: "情绪过程化微表情提示"
description: "不要直接写开心或难过，而是描述低头、抬眼、眼神聚焦、嘴角缓慢上扬等情绪流转过程。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "微表情"
  - "情绪过程"
  - "表演调度"
  - "导演讲戏"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.verified.md"
  - "../../../../web/raw/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.md"
related_cards:
  - "20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy"
  - "20_domain_models/character_performance/performance/ai_character_micro_expression_aigc教程_"
  - "20_domain_models/character_performance/performance/incidental_micro_actions"
  - "20_domain_models/character_performance/performance/subtle_emotion_body_part_binding"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
related_domains:
  - "blocking_staging_action"
  - "editing_continuity"
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# 情绪过程化微表情提示

## 定义

情绪过程化微表情提示，是把“她在笑”“她很难过”这类结果词，改写成情绪发生的时间过程：低头沉思、慢慢抬头、眼神聚焦、眼里闪过犹豫、嘴角还没完全展开。

## 解决什么问题

解决 AI 角色像木头人、情绪假大空的问题。模型更容易执行可见动作链，而不是抽象情绪标签。

## 提示词写法

```text
她不是直接微笑，而是先低头沉思，随后缓慢抬起头，眼神逐渐聚焦镜头，眼里闪过一丝犹豫，嘴角一点点上扬但没有完全笑开。
```

## 常见失败

- 只写“开心、悲伤、感动”，没有眼神、嘴角、头部节奏。
- 一个镜头内塞太多表情变化，8 秒内执行不稳。
- 情绪过程和镜头运动无关，观众看不到变化重点。

## 关联知识

- [[20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy|核心动作与辅助动作层级]]
- [[20_domain_models/character_performance/performance/ai_character_micro_expression_aigc教程_|AI人物微表情提示词：--]]
- [[20_domain_models/character_performance/performance/incidental_micro_actions|人物冗余微动作建立真人感]]
- [[20_domain_models/character_performance/performance/subtle_emotion_body_part_binding|细腻情绪身体部位绑定]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/blocking_staging_action|blocking_staging_action]]
- [[20_domain_models/editing_continuity|editing_continuity]]

## 来源

- 设计师言炎《AIGC教程｜这3招给AI注入灵魂，真实到可怕》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.verified.md`
- raw source: `web/raw/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.md`
