---
title: "普通信息延迟揭示"
description: "即使是人物关系、动作意图这类普通信息，如果提前知道没有价值，也应延后释放以保留戏剧能量。"
domain: "story_dramaturgy"
subdomain: "reveal"
type: "principle"
status: "verified"
confidence: "medium"
tags:
  - "信息释放"
  - "悬念"
  - "反转"
  - "分镜"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a0de747_hitchcock_no_audience_preknowledge_storyboard.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a0de747_hitchcock_no_audience_preknowledge_storyboard.md"
related_cards:
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/cut_points/action_motivated_reframe"
  - "20_domain_models/editing_continuity/cut_points/no_preemptive_wide_cut"
  - "20_domain_models/story_dramaturgy/genre/horror_atmosphere_payoff"
  - "20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 普通信息延迟揭示

## 定义

普通信息延迟揭示，是把人物关系、身份背景、动作意图、空间来人等看似日常的信息延后到有戏剧价值的时刻释放。

## 解决什么问题

解决剧本或分镜一开始就把所有背景交代清楚，导致后续镜头缺少发现感和震动感的问题。

## 判断规则

- 如果观众提前知道这个信息不会带来正面效果，就不要提前泄露。
- 如果信息能在某个时刻改变观众对场景的理解，就延后释放。
- 如果延迟释放会破坏理解或造成误读，就提前交代。

## Prompt 写法

```text
不要提前交代来人身份。
先让角色听到门外声音，保持心理特写。
切到全景时才揭示进入房间的人是谁，让观众和角色同步获得信息。
```

## 常见失败

- 把所有人物关系写在开头说明里，镜头中没有发现过程。
- 把延迟揭示误用成故意隐瞒，导致观众看不懂动作动机。
- 为了反转而反转，信息释放不服务当前场景情绪。

## 关联知识

- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/cut_points/action_motivated_reframe|动作触发式切镜与变景别]]
- [[20_domain_models/editing_continuity/cut_points/no_preemptive_wide_cut|防预判切镜原则]]
- [[20_domain_models/story_dramaturgy/genre/horror_atmosphere_payoff|恐怖氛围先行与惊吓回报]]
- [[20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema|故事戏剧 Schema：目标、冲突、信息释放、情绪转折]]

## 来源

- 李弱可《别让观众预判！希区柯克的分镜原则》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a0de747_hitchcock_no_audience_preknowledge_storyboard.verified.md`
