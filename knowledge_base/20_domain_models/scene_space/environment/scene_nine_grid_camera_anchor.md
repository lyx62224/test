---
title: "场景九宫格机位锚定"
description: "先把同一房间生成 3x3 多视角参考图，固定空间结构、家具布局和可选机位，再进入多镜头视频生成。"
domain: "scene_space"
subdomain: "environment"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "场景一致性"
  - "九宫格"
  - "多机位"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock"
  - "20_domain_models/cinematography/composition/unified_spatial_logic_realism"
  - "20_domain_models/editing_continuity/storyboard/segmented_shot_continuity_generation"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/scene_space/environment/object_presence_interference_control"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 场景九宫格机位锚定

## 定义

场景九宫格机位锚定，是在生成多镜头视频前，先基于一张场景图生成同一房间的 3x3 多角度参考图，把门窗、家具、道具、光源和空间尺度固定下来。

## 解决什么问题

解决每个镜头独立生成后，人物位置不对、家具重排、光影乱跳、机位关系混乱的问题。

## 操作步骤

- 从一张基准场景图开始，例如古代书房、现代卧室、废弃机甲空间。
- 先让模型生成房间俯视图或结构图，明确空间布局和家具位置。
- 再生成 3x3 九宫格视角：正面、侧面、背面、斜角、近景、远景等。
- 从九宫格里挑选镜头用途：全景展示空间、中景承接动作、对话角度、插入镜头。
- 后续每个视频片段都引用对应场景机位图，而不是重新想象房间。

## 提示词写法

```text
基于这张古代书房参考图，保持房间结构、门窗方向、书桌位置、屏风和灯具不变，
生成 3x3 九宫格多视角场景参考图：正面、背面、左侧、右侧、俯视、斜侧、全景、中景、细节机位。
每张图都必须属于同一个房间。
```

## 常见失败

- 只要求“保持场景一致”，没有先固定空间结构。
- 九宫格里的每张图像像不同房间，无法作为视频机位参考。
- 生成视频时没有指定使用哪一张机位图，模型又重新生成空间。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock|人物三视图与细节锁定]]
- [[20_domain_models/cinematography/composition/unified_spatial_logic_realism|统一空间逻辑制造真实感]]
- [[20_domain_models/editing_continuity/storyboard/segmented_shot_continuity_generation|分段镜头连续生成]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/scene_space/environment/object_presence_interference_control|客体存在感与干扰控制]]

## 来源

- 小红书《沉浸式｜场景一致性》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.md`
