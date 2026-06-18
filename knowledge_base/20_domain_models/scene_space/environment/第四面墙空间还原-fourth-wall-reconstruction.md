---
title: "第四面墙空间还原（Fourth Wall Reconstruction）"
description: "从单张参考图补全镜头外的左侧、右侧、后方和第四面墙信息，让多镜头生成拥有可追踪的空间关系。"
domain: scene_space
subdomain: environment
type: workflow
status: verified
confidence: high
tags:
  - "场景一致性"
  - "空间锚点"
  - "第四面墙"
  - "多视角"
source_refs:
  - "../../../10_verified_sources/records/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.verified.md"
  - "../../../../web/raw/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.md"
related_cards: []
created_at: "2026-06-01"
updated_at: "2026-06-01"
---

# 第四面墙空间还原（Fourth Wall Reconstruction）

## 定义

第四面墙空间还原是指基于一张原始场景图，补全镜头没有拍到的左、右、后方空间，使后续正反打、侧拍和转场镜头不只依赖单张图的美观，而是依赖统一空间逻辑。

## 解决什么问题

解决多镜头中门、窗、家具、墙面和主体位置漂移的问题。

## 操作流程

1. 输入原始场景图。
2. 明确房间类型、时代、空间大小、墙面材质、主家具位置。
3. 补充镜头外两侧和后方有什么。
4. 生成正左侧、正后方、正右侧视角。
5. 对每张图检查门窗和家具位置是否符合空间地图。

## 提示词写法

`基于这张室内参考图，还原同一空间的正左侧、正后方、正右侧视角。保持房间类型、墙面材质、地面材质、主家具、门窗位置和光线方向一致；补全镜头未拍到的第四面墙，不要为了单张图美观改变空间布局。`

## 常见失败

- 每个视角单独追求构图美观，导致门窗位置漂移。
- 没有提前定义镜头外区域，AI 自行补完空间。
- 只生成多张图，不做空间地图校验。

## 来源

- unknown《AI视频空间一致性有问题？三个方法一次讲清》
- verified source: `knowledge_base/10_verified_sources/records/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.verified.md`
- raw source: `web/raw/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.md`
