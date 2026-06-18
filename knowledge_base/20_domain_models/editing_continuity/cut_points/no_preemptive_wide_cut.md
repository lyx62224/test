---
title: "防预判切镜原则"
description: "不要在动作发生前为了容纳动作提前切到大景别；让动作先发生，再由动作制造切镜或变景别的理由。"
domain: "editing_continuity"
subdomain: "cut_points"
type: "principle"
status: "verified"
confidence: "medium"
tags:
  - "分镜"
  - "剪辑"
  - "信息释放"
  - "景别"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a0de747_hitchcock_no_audience_preknowledge_storyboard.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a0de747_hitchcock_no_audience_preknowledge_storyboard.md"
related_cards:
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/cut_points/action_motivated_reframe"
  - "20_domain_models/editing_continuity/cut_points/thirty_degree_cut_rule_ai_video"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/story_dramaturgy/reveal/delayed_ordinary_information_reveal"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 防预判切镜原则

## 定义

防预判切镜原则，是不要因为接下来的动作需要更多画面空间，就在动作开始前提前切到大景别。切镜本身会向观众泄露“马上要发生更大动作”的信息。

## 解决什么问题

解决 AI 分镜自动从特写跳到全景，导致观众提前知道人物要站起、转身、开门或移动的问题。提前预告会削弱动作本身的戏剧性，也会让剪辑显得机械。

## 错误顺序

```text
小景别对话 -> 先切到全景 -> 人物才起身
```

## 推荐顺序

```text
小景别对话 -> 人物在小景别里先开始起身 -> 切到全景完成起身动作
```

## AI 分镜写法

```text
不要在角色动作前提前切到全景。
先保持近景，让角色肩膀和身体开始上移，观众感知到起身动作后，再切到中全景完成起身。
```

## 常见失败

- 为了让模型看见全身，动作前先切全景。
- 切镜理由只服务空间容纳，不服务信息释放。
- 把“动作接动作”当公式套用，没有判断是否会提前泄露信息。

## 关联知识

- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/cut_points/action_motivated_reframe|动作触发式切镜与变景别]]
- [[20_domain_models/editing_continuity/cut_points/thirty_degree_cut_rule_ai_video|AI 视频 30 度切换法则]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/story_dramaturgy/reveal/delayed_ordinary_information_reveal|普通信息延迟揭示]]

## 来源

- 李弱可《别让观众预判！希区柯克的分镜原则》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a0de747_hitchcock_no_audience_preknowledge_storyboard.verified.md`
