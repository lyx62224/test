---
title: "提示词工程：电影术语嵌入（Cinematic Prompt Engineering）"
description: "在AI视频生成提示词中直接嵌入专业电影术语（如'伦勃朗光''黑色电影''noir风格'），利用模型对电影史视觉范式的学习成果，快速锁定特定美学风格，降低描述成本。"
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
  - "提示词工程：电影术语嵌入（Cinematic Prompt Engineering）"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/关键帧与动态提示词分离-keyframe-motion-prompt-separation"
  - "20_domain_models/ai_generation_vfx/control/否定式提示词结构"
  - "20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示"
  - "20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷"
  - "20_domain_models/ai_generation_vfx/control/静帧锚定-动态描述的双层结构"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 提示词工程：电影术语嵌入（Cinematic Prompt Engineering）

## 定义

在AI视频生成提示词中直接嵌入专业电影术语（如'伦勃朗光''黑色电影''noir风格'），利用模型对电影史视觉范式的学习成果，快速锁定特定美学风格，降低描述成本。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 术语与画面风格的精确对应、跨作品风格迁移的一致性、专业词汇对生成结果的定向控制

## 示例

- 0:00:00提示词明确标注'伦勃朗光''noir风格''百叶窗光影'
- 0:00:20提示词包含'赛博朋克''银翼杀手式霓虹''攻壳机动队'等风格锚点

## 提示词写法

`在AI视频生成提示词中直接嵌入专业电影术语（如'伦勃朗光''黑色电影''noir风格'），利用模型对电影史视觉范式的学习成果，快速锁定特定美学风格，降低描述成本。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/关键帧与动态提示词分离-keyframe-motion-prompt-separation|关键帧与动态提示词分离（Keyframe-Motion Prompt Separation）]]
- [[20_domain_models/ai_generation_vfx/control/否定式提示词结构|否定式提示词结构]]
- [[20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示|对比式分屏/叠化演示]]
- [[20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷|负向提示词规避典型缺陷]]
- [[20_domain_models/ai_generation_vfx/control/静帧锚定-动态描述的双层结构|静帧锚定+动态描述的双层结构]]

## 来源

- unknown《用AI复刻电影光影，真的太有戏剧性了！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.md`
