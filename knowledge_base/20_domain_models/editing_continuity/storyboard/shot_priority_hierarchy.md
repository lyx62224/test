---
title: "镜头必要性分级"
description: "把分镜按核心镜头、支撑镜头、辅助镜头、风格镜头分层，先保证故事完整，再增加冲突、信息和作者风格。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "分镜"
  - "镜头分级"
  - "镜头组"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_unknown__ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/cinematography/shot_size/multi_shot_coverage"
  - "20_domain_models/editing_continuity/cut_points/axis_crossing_neutral_transition"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow"
  - "20_domain_models/sound_music/prompting/sound_design_narrative_context"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 镜头必要性分级

## 定义

镜头必要性分级，是在生成或剪辑 AI 视频前，先判断每个镜头在叙事中的责任：核心镜头交代故事主干，支撑镜头增加冲突和细节，辅助镜头补空间与状态，风格镜头服务审美和导演感。

## 解决什么问题

解决 AI 视频只有零散好看画面、没有镜头主次的问题。没有镜头分级时，模型容易把同等权重给到所有镜头，结果是信息不完整、节奏散、风格镜头抢戏。

## 分级方法

- 核心镜头：没有它故事就断裂，例如进入、发现、行动、离场、结果。
- 支撑镜头：没有也能看懂，但会少冲突、策略、反转或人物关系。
- 辅助镜头：交代地点、环境、角色状态、道具关系和空间方向。
- 风格镜头：服务视觉冲击、类型片气质、导演个人风格或开场钩子。

## 提示词写法

```text
Storyboard priority:
1. Core shot: the protagonist enters the locked room and notices the broken safe.
2. Support shot: close reaction from the partner, hiding panic.
3. Auxiliary shot: wide establishing shot showing the room layout and exit.
4. Style shot: slow push toward a cracked mirror reflection, noir lighting.
Keep core shots clear and readable; style shots must not replace story beats.
```

## 常见失败

- 先堆风格镜头，核心事件没有被交代清楚。
- 每个镜头都写得同样重要，模型不知道哪些信息不能丢。
- 辅助镜头缺失，观众不知道角色位置、空间关系或行动路线。

## 关联知识

- [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]]
- [[20_domain_models/editing_continuity/cut_points/axis_crossing_neutral_transition|跨轴中性镜头过渡]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow|三步分镜生成工作流]]
- [[20_domain_models/sound_music/prompting/sound_design_narrative_context|声音设计改变叙事语境]]

## 来源

- 小红书《视频没电影感？3大“分镜思维”，告别AI味》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_unknown__ai-realistic-camera-language.md`
