---
title: "分段镜头连续生成"
description: "把剧情拆成短镜头，每段明确时间、景别、人物动作和镜头运动，比一条长提示词更稳定、更容易连续拼接。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "多镜头"
  - "连续性"
  - "分段生成"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy"
  - "20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 分段镜头连续生成

## 定义

分段镜头连续生成，是把一段剧情拆成多个数秒镜头，每段都明确时间、景别、人物动作和镜头运动，并持续引用场景九宫格和人物设定图。

## 解决什么问题

解决一条长提示词同时生成整段视频时，动作、空间、角色和镜头逻辑失控的问题。

## 操作步骤

- 先确定场景九宫格和人物设定图。
- 把剧情拆成 3-6 个短镜头，不要一条 prompt 写完所有动作。
- 每段写清楚：时间长度、景别、机位、人物动作、镜头运动、参考图。
- 按镜头顺序生成，再做连续拼接。

## 示例拆分

```text
镜头 1，3 秒，远景：男孩从门口进入，交代整体环境，参考九宫格 A1 全景机位。
镜头 2，4 秒，中景：男孩走向书桌，交代动作和空间关系，参考九宫格 B2 侧面机位。
镜头 3，3 秒，近景：男孩停下脚步，被桌上物件吸引。
镜头 4，2 秒，特写：手部触碰物件，放大情绪和信息。
所有镜头保持同一房间布局、同一角色五官服饰和同一光影方向。
```

## 常见失败

- 直接写一条长 prompt，模型把多个动作压成混乱画面。
- 每段视频独立生成，没有共享场景和角色参考。
- 镜头没有明确景别和动作职责，拼接时缺少连续性。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock|人物三视图与细节锁定]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy|镜头必要性分级]]
- [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]

## 来源

- 小红书《沉浸式｜场景一致性》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_6a0e62b7_ai-realistic-camera-language.md`
