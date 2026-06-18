---
title: "分段时间节奏控制"
description: "把 AI 视频按秒拆成动作阶段，明确主体每个时间段的位置、动作和镜头关系，减少随机发挥。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "时间轴"
  - "分段动作"
  - "节奏控制"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_anchor"
  - "20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain"
  - "20_domain_models/blocking_staging_action/action/core_action_priority"
  - "20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 分段时间节奏控制

## 定义

分段时间节奏控制，是把一个 AI 视频镜头按秒拆成多个阶段，明确每一段主体位置、核心动作、辅助动作和镜头关系。

## 解决什么问题

解决 AI 在 5-10 秒视频中随机改变动作、突然换方向、节奏混乱或提前结束的问题。

## 操作步骤

- 先确定总时长。
- 按 2-3 个时间段拆分动作。
- 每段只写一个状态变化。
- 保持核心动作方向连续。
- 镜头跟随关系写进对应时间段。

## 提示词写法

```text
10秒视频时间轴：
1-3秒：主体从画面右侧入画，向左匀速行走，手部自然摆动。
4-6秒：主体走到画面中心，轻拂发丝，头部微微侧转。
7-10秒：主体继续向左走向画面左侧，镜头同速跟随，保持主体稳定可见。
```

## 常见失败

- 只写“自然流畅运动”，没有时间节点。
- 每段动作变化太多。
- 前后时间段方向冲突。
- 镜头运动没有和主体位置变化同步。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_anchor|绝对主体锚定法]]
- [[20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain|逻辑结构化 Prompt 模块链]]
- [[20_domain_models/blocking_staging_action/action/core_action_priority|核心动作优先法]]
- [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]

## 来源

- 张mark《AI视频不听话？用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_scientific_ai_video_generation.verified.md`
