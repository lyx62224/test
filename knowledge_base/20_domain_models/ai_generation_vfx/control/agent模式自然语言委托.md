---
title: "Agent模式自然语言委托"
description: "无需手动编写复杂提示词，直接使用口语化描述向AI委托任务，由AI自动拆解并生成包含时间轴、表情细节、运镜参数的专业级提示词。核心原理是利用AI的推理能力将模糊创意意图转化为结构化技术指令。"
domain: ai_generation_vfx
subdomain: control
type: technique
status: verified
confidence: high
tags:
  - "提示词"
  - "AI生成"
  - "约束"
  - "AI提示词工程技巧"
  - "Agent模式自然语言委托"
source_refs:
  - "../../../10_verified_sources/records/2026-06-15_xiaohongshu_6a256c10_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-06-15_xiaohongshu_6a256c10_ai-emotional-tension-techniques.md"
related_cards: []
created_at: "2026-06-15"
updated_at: "2026-06-15"
---

# Agent模式自然语言委托

## 定义

无需手动编写复杂提示词，直接使用口语化描述向AI委托任务，由AI自动拆解并生成包含时间轴、表情细节、运镜参数的专业级提示词。核心原理是利用AI的推理能力将模糊创意意图转化为结构化技术指令。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 深色UI界面中显示对话式交互
- 左侧用户输入为口语化大白话
- 右侧AI输出为结构化分时段提示词
- 包含'即梦'平台特征的功能按钮

## 示例

- 用户输入'15秒古风女子微表情变化，从隐忍到崩溃'，AI自动生成包含'0-3秒眼尾低垂、4-8秒喉结滚动、9-15秒泪珠滑落'的精细化分镜提示词

## 提示词写法

`无需手动编写复杂提示词，直接使用口语化描述向AI委托任务，由AI自动拆解并生成包含时间轴、表情细节、运镜参数的专业级提示词。核心原理是利用AI的推理能力将模糊创意意图转化为结构化技术指令。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 来源

- unknown《告别提示词🔥精准控制AI演员表情演技爆表》
- verified source: `knowledge_base/10_verified_sources/records/2026-06-15_xiaohongshu_6a256c10_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-06-15_xiaohongshu_6a256c10_ai-emotional-tension-techniques.md`
