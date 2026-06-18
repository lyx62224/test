---
title: "全景图空间漫游（Panoramic Space Roaming）"
description: "先生成 720 度全景图，再通过全景漫游工具选择不同视角，用同一空间资产输出多机位参考图。"
domain: scene_space
subdomain: environment
type: workflow
status: verified
confidence: high
tags:
  - "场景一致性"
  - "720全景"
  - "空间漫游"
  - "参考图"
source_refs:
  - "../../../10_verified_sources/records/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.verified.md"
  - "../../../../web/raw/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.md"
related_cards: []
created_at: "2026-06-01"
updated_at: "2026-06-01"
---

# 全景图空间漫游（Panoramic Space Roaming）

## 定义

全景图空间漫游是把单张场景参考扩展成 720 度全景，再通过全景查看器或漫游工具截取多个统一空间下的视角。

## 解决什么问题

解决 AI 单独生成不同机位时空间不连续的问题，让多镜头都来自同一环境资产。

## 操作流程

1. 基于原始照片生成 720 度全景图。
2. 保存全景图并导入全景漫游工具。
3. 在漫游工具中旋转视角，选择正面、侧面、背面、斜角等机位。
4. 截取参考图后再进行清晰度、透视和局部穿帮修复。

## 提示词写法

`将这张室内参考图扩展为 720 度全景图，保持原始空间的门窗、墙面、地面、家具、光线方向和材质逻辑一致，补全镜头后方的第四面墙，用于后续从同一空间中截取多个机位参考图。`

## 常见失败

- 全景图分辨率不足，局部细节模糊。
- 透视弯曲导致桌椅、门框变形。
- 直接把全景截帧当最终图，不做 AI 修复和一致性检查。

## 来源

- unknown《AI视频空间一致性有问题？三个方法一次讲清》
- verified source: `knowledge_base/10_verified_sources/records/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.verified.md`
- raw source: `web/raw/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.md`
