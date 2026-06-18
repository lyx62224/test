---
title: "图生视频（Image-to-Video）分镜控制"
description: "先通过文生图生成关键分镜画面（分音头/分镜头），再基于静态图片生成动态视频片段，实现'让角色该做什么就做什么'的精确动作控制，而非完全依赖文本提示的随机生成"
domain: ai_generation_vfx
subdomain: control
type: technique
status: verified
confidence: high
tags:
  - "AI视频"
  - "技巧"
  - "技术工具"
  - "图生视频（Image-to-Video）分镜控制"
source_refs:
  - "../../../10_verified_sources/records/2026-06-15_xiaohongshu_6a19dde6_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-06-15_xiaohongshu_6a19dde6_ai-emotional-tension-techniques.md"
related_cards: []
created_at: "2026-06-15"
updated_at: "2026-06-15"
---

# 图生视频（Image-to-Video）分镜控制

## 定义

先通过文生图生成关键分镜画面（分音头/分镜头），再基于静态图片生成动态视频片段，实现'让角色该做什么就做什么'的精确动作控制，而非完全依赖文本提示的随机生成

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 静态图片到动态视频的生成节点
- 角色姿态的锁定与微动控制
- 场景元素的局部动画化（如水面、车窗外景）
- 生成参数中的运动幅度限制

## 示例

- 0:01:50'小贴士：把资料做好分区'的参考图管理界面
- 0:02:00'你跑出来的分镜头图片'对应的界面说明

## 提示词写法

`先通过文生图生成关键分镜画面（分音头/分镜头），再基于静态图片生成动态视频片段，实现'让角色该做什么就做什么'的精确动作控制，而非完全依赖文本提示的随机生成`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 来源

- unknown《AI能做这么逼真的汽车广告？2分钟教会你！》
- verified source: `knowledge_base/10_verified_sources/records/2026-06-15_xiaohongshu_6a19dde6_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-06-15_xiaohongshu_6a19dde6_ai-emotional-tension-techniques.md`
