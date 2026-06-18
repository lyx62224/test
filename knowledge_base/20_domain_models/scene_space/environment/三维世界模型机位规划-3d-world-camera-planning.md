---
title: "三维世界模型机位规划（3D World Camera Planning）"
description: "把单张照片构建成可移动的三维空间，在统一世界中移动相机、调整焦段和视角，再输出分镜参考图。"
domain: scene_space
subdomain: environment
type: workflow
status: verified
confidence: high
tags:
  - "场景一致性"
  - "世界模型"
  - "机位规划"
  - "分镜"
source_refs:
  - "../../../10_verified_sources/records/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.verified.md"
  - "../../../../web/raw/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.md"
related_cards: []
created_at: "2026-06-01"
updated_at: "2026-06-01"
---

# 三维世界模型机位规划（3D World Camera Planning）

## 定义

三维世界模型机位规划是把参考图转换成可移动的空间，在同一世界中调整相机位置、朝向、焦段和高度，再按分镜输出参考图。

## 解决什么问题

解决同一场景多机位扩展时缺少统一空间坐标的问题，适合需要大量镜头的 AI 视频生成。

## 操作流程

1. 输入场景照片和世界要求。
2. 生成 3D world 或可漫游空间。
3. 在空间中移动相机，选择前后左右上下的机位。
4. 调整焦段和取景框。
5. 拍摄关键帧并同步到画布。
6. 对不满意的局部区域框选修复。

## 提示词写法

`基于这张场景参考图构建一个可移动的三维空间，保持空间结构、主家具、门窗、墙面材质和光线方向一致。允许相机在空间中前后左右上下移动，输出适合故事板使用的多个机位参考图，并保持同一空间坐标。`

## 常见失败

- 只把世界模型当作出图工具，没有记录机位坐标和焦段。
- 拍摄后不做局部修复，留下模型边缘或透视问题。
- 没有把机位输出绑定到故事板镜头，后续生成仍然漂移。

## 来源

- unknown《AI视频空间一致性有问题？三个方法一次讲清》
- verified source: `knowledge_base/10_verified_sources/records/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.verified.md`
- raw source: `web/raw/2026-06-01_xiaohongshu_69eecf18_spatial-fourth-wall-reconstruction.md`
