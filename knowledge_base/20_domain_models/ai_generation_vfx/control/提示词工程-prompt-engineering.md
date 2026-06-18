---
title: "提示词工程（Prompt Engineering）"
description: "通过结构化、专业化的提示词描述，向AI精确传达视觉意图。需包含主体描述、环境设定、光照条件、镜头参数、风格参考、动态指令等多维度信息，以约束生成结果的随机性。"
domain: ai_generation_vfx
subdomain: control
type: technique
status: verified
confidence: high
tags:
  - "提示词"
  - "AI生成"
  - "约束"
  - "AI生成技术要点"
  - "提示词工程（Prompt Engineering）"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_xiaohongshu_6926687f_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-29_xiaohongshu_6926687f_ai-emotional-tension-techniques.md"
related_cards: []
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# 提示词工程（Prompt Engineering）

## 定义

通过结构化、专业化的提示词描述，向AI精确传达视觉意图。需包含主体描述、环境设定、光照条件、镜头参数、风格参考、动态指令等多维度信息，以约束生成结果的随机性。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 生成结果与提示词高度吻合
- 风格一致性跨帧保持
- 细节丰富度达到可用标准

## 示例

- 提示词应包含：'Rembrandt lighting, chiaroscuro, cinematic, film grain, shallow depth of field'等关键词
- 动态描述：'slowly raising book, light sweeping across face'

## 提示词写法

`通过结构化、专业化的提示词描述，向AI精确传达视觉意图。需包含主体描述、环境设定、光照条件、镜头参数、风格参考、动态指令等多维度信息，以约束生成结果的随机性。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 来源

- unknown《让AI有电影感的小技巧（一）附提示词》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-29_xiaohongshu_6926687f_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-29_xiaohongshu_6926687f_ai-emotional-tension-techniques.md`
