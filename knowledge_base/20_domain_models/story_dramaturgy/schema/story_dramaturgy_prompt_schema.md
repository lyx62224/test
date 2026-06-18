---
title: "故事戏剧 Schema：目标、冲突、信息释放、情绪转折"
description: "先定义每个生成单元的戏剧功能，再让镜头、动作、光影和声音服务同一个叙事目标。"
domain: "story_dramaturgy"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "叙事"
  - "故事"
  - "情绪推进"
source_refs:
  - "../../../10_verified_sources/records/2026-05-20_xiaohongshu_69857569_69857569000000001a020909.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69218639_cinematic-storyboard-7-methods.verified.md"
related_cards:
  - "20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema"
  - "20_domain_models/scene_space/schema/scene_space_prompt_schema"
  - "20_domain_models/style_genre_reference/schema/style_genre_reference_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 故事戏剧 Schema：目标、冲突、信息释放、情绪转折

## 用途

故事戏剧 Schema 让每个短视频片段先有叙事任务，再进入画面描述。没有戏剧功能的镜头容易变成漂亮但无意义的画面。

## 必填字段

- `story_goal`：这一镜头让观众知道什么、感到什么、期待什么。
- `character_want`：角色当下想得到、逃避、隐藏或确认什么。
- `conflict_pressure`：阻止角色达成目标的人、环境、时间或内心矛盾。
- `information_release`：新线索、反转、危险、身份或关系变化。
- `emotional_turn`：情绪从什么状态转向什么状态。
- `next_hook`：镜头结尾留下的行动、悬念或剪辑接口。

## 生成前检查

- 这段是否只有氛围，没有事件。
- 镜头、动作、声音是否服务同一个情绪转折。
- 结尾是否给下一镜头留下可剪接的钩子。

## 关联知识

- [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]]
- [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]]
- [[20_domain_models/style_genre_reference/schema/style_genre_reference_schema|风格类型参考 Schema：类型片规则、导演参考、材质边界]]
