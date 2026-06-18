---
title: "短视频 Prompt 交付包装"
description: "把竖屏比例、前3秒钩子、节奏、平台语境和行动目标写进 AI 视频 prompt，避免只生成好看但不好发布的素材。"
domain: "delivery_evaluation_learning"
subdomain: "platform"
type: "technique"
status: "draft"
confidence: "medium"
tags:
  - "短视频"
  - "平台交付"
  - "竖屏"
  - "prompt包装"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_movieflow_knowledge_wiki_selected.verified.md"
  - "../../../../web/raw/2026-05-27_movieflow_knowledge_selected_notes.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula"
  - "20_domain_models/ai_generation_vfx/control/reference_tag_asset_binding"
  - "20_domain_models/cinematography/camera_movement/camera_movement_motion_budget"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/sound_music/prompting/audio_timeline_sync_prompting"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 短视频 Prompt 交付包装

## 定义

短视频 Prompt 交付包装，是在生成前就把平台发布约束写进 prompt：竖屏、时长、前 3 秒钩子、节奏密度、文本空间、循环点和行动目标。

## 解决什么问题

解决 AI 视频只追求画面质感，却不适合 TikTok、Reels、Shorts 或小红书发布的问题。短视频不是单纯的电影镜头，它还需要手机观看、快速理解和可转化的结构。

## 包装要素

| 要素 | 写法 | 目的 |
| --- | --- | --- |
| 画幅 | `9:16 vertical`，主体位于安全区 | 适配手机端和字幕区域 |
| 时长 | `6-12 seconds` 或按镜头拆秒 | 控制完播率和模型任务复杂度 |
| 开头 | `0-2s visual hook` | 先给冲突、结果或异常动作 |
| 节奏 | 2-4 个明确 beat | 避免一镜到底无信息变化 |
| 文本空间 | 上方或下方留出 clean negative space | 方便后期加标题和 CTA |
| 循环 | 结尾可回到开头或形成动作闭环 | 提升重复播放 |
| 目标 | 展示、教学、种草、转化或品牌感 | 决定镜头和信息优先级 |

## 提示词写法

```text
9:16 vertical short-form video, 8 seconds total.
0-2s: visual hook, close-up of the surprising final result first.
2-5s: quick process reveal, three fast readable actions, no chaotic camera movement.
5-8s: clean product hero shot with space at the top for title text, warm studio lighting, ending frame loops visually back to the opening detail.
Delivery goal: product seed content for mobile feed, high clarity, fast comprehension.
```

## 常见失败

- 只写“电影感短视频”，没有明确竖屏、安全区和时长。
- 开头先铺垫环境，前 3 秒没有钩子。
- 镜头、字幕、动作、音效同时过载，手机端看不清。
- 没有给后期标题或平台字幕留空间。
- 生成素材很好看，但没有交付目标，无法判断要不要重做。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]]
- [[20_domain_models/ai_generation_vfx/control/reference_tag_asset_binding|引用标签绑定素材角色]]
- [[20_domain_models/cinematography/camera_movement/camera_movement_motion_budget|AI视频运镜运动量预算]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/sound_music/prompting/audio_timeline_sync_prompting|声画时间轴同步提示]]

## 来源

- MovieFlow Knowledge Wiki 精选导入
- raw source: `web/raw/2026-05-27_movieflow_knowledge_selected_notes.md`
