---
title: "AI图像生成+后期修正混合流程"
description: "不直接输出AI生成图为最终画面，而是将其作为素材库，在确定视角后进行透视调整、光影调整，再人工融入人物或元素，形成'AI生成+人工精修'的混合工作流。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "AI视频"
  - "技巧"
  - "技术工具与工作流"
  - "AI图像生成+后期修正混合流程"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_xiaohongshu_69d783cb_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-29_xiaohongshu_69d783cb_ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse"
  - "20_domain_models/ai_generation_vfx/control/节点式合成工作流"
  - "20_domain_models/lighting_color/continuity/光影一致性控制"
  - "20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency"
  - "20_domain_models/scene_space/spatial_consistency/小场景全景图切片法"
related_domains:
  - "lighting_color"
  - "scene_space"
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# AI图像生成+后期修正混合流程

## 定义

不直接输出AI生成图为最终画面，而是将其作为素材库，在确定视角后进行透视调整、光影调整，再人工融入人物或元素，形成'AI生成+人工精修'的混合工作流。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 图像编辑软件的缩放与发布按钮
- 图层叠加与蒙版操作
- 文字指令提示框
- 精细化的像素级调整界面

## 示例

- '帮我把图二的人自然的融进图一的演讲台上'的界面指令（0:00:50）
- 200%缩放下的精细合成界面

## 提示词写法

`不直接输出AI生成图为最终画面，而是将其作为素材库，在确定视角后进行透视调整、光影调整，再人工融入人物或元素，形成'AI生成+人工精修'的混合工作流。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse|单画布参考资产复用]]
- [[20_domain_models/ai_generation_vfx/control/节点式合成工作流|节点式合成工作流]]
- [[20_domain_models/lighting_color/continuity/光影一致性控制|光影一致性控制]]
- [[20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency|感知场景一致性]]
- [[20_domain_models/scene_space/spatial_consistency/小场景全景图切片法|小场景全景图切片法]]
- [[20_domain_models/lighting_color|lighting_color]]
- [[20_domain_models/scene_space|scene_space]]

## 来源

- 刺猬星球super-i《独家！一招教你 精准保持 AI场景一致性》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-29_xiaohongshu_69d783cb_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-29_xiaohongshu_69d783cb_ai-emotional-tension-techniques.md`
