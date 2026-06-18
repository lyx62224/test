---
title: "关键帧与动态提示词分离（Keyframe-Motion Prompt Separation）"
description: "将静态画面构图（关键帧描述）与运镜动态（后续运动描述）分离开来，先生成高质量静态图像，再通过视频生成工具添加可控运动，实现'静中求动'的精细控制。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "提示词"
  - "AI生成"
  - "约束"
  - "AI生成技术工具"
  - "关键帧与动态提示词分离（Keyframe-Motion Prompt Separation）"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/否定式提示词结构"
  - "20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示"
  - "20_domain_models/ai_generation_vfx/control/提示词工程-电影术语嵌入-cinematic-prompt-engineering"
  - "20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷"
  - "20_domain_models/ai_generation_vfx/control/静帧锚定-动态描述的双层结构"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 关键帧与动态提示词分离（Keyframe-Motion Prompt Separation）

## 定义

将静态画面构图（关键帧描述）与运镜动态（后续运动描述）分离开来，先生成高质量静态图像，再通过视频生成工具添加可控运动，实现'静中求动'的精细控制。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 画面主体清晰度优先、运动幅度克制不破坏构图、动态作为增量信息而非核心信息

## 示例

- 0:00:00标注'固定机位'作为初始状态，后续才预设弧形环绕
- 0:00:20当前画面为静态低角度构图，提示词另行列出摇臂运动轨迹

## 提示词写法

`将静态画面构图（关键帧描述）与运镜动态（后续运动描述）分离开来，先生成高质量静态图像，再通过视频生成工具添加可控运动，实现'静中求动'的精细控制。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/否定式提示词结构|否定式提示词结构]]
- [[20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示|对比式分屏/叠化演示]]
- [[20_domain_models/ai_generation_vfx/control/提示词工程-电影术语嵌入-cinematic-prompt-engineering|提示词工程：电影术语嵌入（Cinematic Prompt Engineering）]]
- [[20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷|负向提示词规避典型缺陷]]
- [[20_domain_models/ai_generation_vfx/control/静帧锚定-动态描述的双层结构|静帧锚定+动态描述的双层结构]]

## 来源

- unknown《用AI复刻电影光影，真的太有戏剧性了！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.md`
