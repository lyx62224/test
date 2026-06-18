---
title: "负面提示词（Negative Prompt）运用"
description: "明确排除不想要的元素，减少后期修正成本"
domain: ai_generation_vfx
subdomain: control
type: technique
status: verified
confidence: high
tags:
  - "AI视频"
  - "技巧"
  - "技术工具"
  - "负面提示词（Negative Prompt）运用"
source_refs:
  - "../../../10_verified_sources/records/2026-06-02_xiaohongshu_6a1d4444_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-06-02_xiaohongshu_6a1d4444_ai-emotional-tension-techniques.md"
related_cards: []
created_at: "2026-06-02"
updated_at: "2026-06-02"
---

# 负面提示词（Negative Prompt）运用

## 定义

明确排除不想要的元素，减少后期修正成本

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 与正面提示词对称使用
- 常见缺陷关键词集合
- 质量门槛设定

## 示例

- 排除：畸形手指、多余肢体、低分辨率、水印文字
- 排除：过曝、色散、JPEG压缩 artifacts

## 提示词写法

`明确排除不想要的元素，减少后期修正成本`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 来源

- unknown《整理了很久的AI漫剧提示词，终于被我缩短到通俗易懂了，快来收藏！ #AI漫剧#AI漫剧教程#AI短剧#AI短剧制造#AI提示词#AI绘画提示词#漫剧制造 #漫剧 #ai创作 #ai绘画》
- verified source: `knowledge_base/10_verified_sources/records/2026-06-02_xiaohongshu_6a1d4444_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-06-02_xiaohongshu_6a1d4444_ai-emotional-tension-techniques.md`
