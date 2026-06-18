---
title: "声画时间轴同步提示"
description: "把对白、动作音效、环境声和音乐写到时间轴上，并明确它们与画面动作的同步关系。"
domain: "sound_music"
subdomain: "prompting"
type: "technique"
status: "draft"
confidence: "medium"
tags:
  - "声画同步"
  - "音频提示"
  - "时间轴"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_movieflow_knowledge_wiki_selected.verified.md"
  - "../../../../web/raw/2026-05-27_movieflow_knowledge_selected_notes.md"
related_cards:
  - "20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting"
  - "20_domain_models/delivery_evaluation_learning/platform/short_form_prompt_delivery_packaging"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/sound_music/prompting/native_audio_prompt_layers"
  - "20_domain_models/sound_music/schema/sound_music_prompt_schema"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 声画时间轴同步提示

## 定义

声画时间轴同步提示，是把声音拆成可定位的时间事件：什么时候出现、持续多久、来自哪里、和哪个画面动作同步、情绪强度如何变化。

## 解决什么问题

解决声音只写成“紧张音乐”“有环境音”导致的声画脱节。AI 视频如果支持原生音频或口型生成，就需要把声音当成独立执行层，而不是画面描述的尾巴。

## 操作步骤

- 先列画面时间轴：镜头、动作、表情、转场或关键物理接触点。
- 再列声音层：对白、动作音效、环境声、音乐、静默。
- 给关键声音加时间范围，例如 `[0-2s]`、`[2.5s hit]`、`[5-8s fade out]`。
- 明确同步关系：脚步对应落脚，玻璃落地对应碰撞，台词对应口型和表情。
- 对非同步声音也写清楚意图，例如先声后画、声画错位或静默压迫。

## 提示词写法

```text
Audio timeline:
- 0-2s: low room tone and distant rain, background only.
- 2.1s: cup touches wooden table, short dry tap, synced with the visible contact.
- 3-5s: character says "I saw it too" in a low voice, mouth movement and eye tension synchronized.
- 5-7s: music drops out, only breathing remains, increasing pressure before the reveal.
```

## 常见失败

- 只写“加悬疑音乐”，没有说明音乐进入、退出和强度变化。
- 动作音效没有绑定具体画面动作，导致声音像后贴素材。
- 多个音频层同等音量，遮住对白或关键音效。
- 声音和剪辑节奏冲突，例如视觉已经停顿，音乐仍在快速推进。

## 关联知识

- [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]]
- [[20_domain_models/delivery_evaluation_learning/platform/short_form_prompt_delivery_packaging|短视频 Prompt 交付包装]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/sound_music/prompting/native_audio_prompt_layers|原生音频提示：环境音、定向音效、对白、完整音景分层]]
- [[20_domain_models/sound_music/schema/sound_music_prompt_schema|声音音乐 Schema：环境声、定向音效、对白、音乐、声画关系]]

## 来源

- MovieFlow Knowledge Wiki 精选导入
- raw source: `web/raw/2026-05-27_movieflow_knowledge_selected_notes.md`
