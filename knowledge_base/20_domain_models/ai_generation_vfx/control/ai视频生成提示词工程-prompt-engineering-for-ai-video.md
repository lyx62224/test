---
title: "AI视频生成提示词工程（Prompt Engineering for AI Video）"
description: "通过结构化提示词精确控制AI生成视频的多维参数，包括：主体描述（性别、年龄、 ethnicity）、情绪状态（具体微表情词汇）、运镜指令（环绕、推进、角度变化）、光影参数（侧逆光、冷色调、明暗对比）、风格参照（电影感、戏剧性、具体导演风格）。提示词需分层组织，优先保证核心情绪词和运镜词的权重。"
domain: ai_generation_vfx
subdomain: control
type: technique
status: verified
confidence: high
tags:
  - "AI视频"
  - "技巧"
  - "技术工具应用"
  - "AI视频生成提示词工程（Prompt Engineering for AI Video）"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_xiaohongshu_687fc4cd_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-29_xiaohongshu_687fc4cd_ai-emotional-tension-techniques.md"
related_cards: []
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# AI视频生成提示词工程（Prompt Engineering for AI Video）

## 定义

通过结构化提示词精确控制AI生成视频的多维参数，包括：主体描述（性别、年龄、 ethnicity）、情绪状态（具体微表情词汇）、运镜指令（环绕、推进、角度变化）、光影参数（侧逆光、冷色调、明暗对比）、风格参照（电影感、戏剧性、具体导演风格）。提示词需分层组织，优先保证核心情绪词和运镜词的权重。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 画面左上角'AI生成'水印标识
- 高度仿真的皮肤纹理与光影质感
- 运镜流畅度超越传统关键帧动画

## 示例

- 8种微表情提示词对应：嘲讽(scornful/sneering)、委屈(grievous/restrained tears)、茫然(vacant/lost focus)、释然(relieved/tension release)等

## 提示词写法

`通过结构化提示词精确控制AI生成视频的多维参数，包括：主体描述（性别、年龄、 ethnicity）、情绪状态（具体微表情词汇）、运镜指令（环绕、推进、角度变化）、光影参数（侧逆光、冷色调、明暗对比）、风格参照（电影感、戏剧性、具体导演风格）。提示词需分层组织，优先保证核心情绪词和运镜词的权重。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 来源

- unknown《8种电影级微表情AI提示词，让人物更逼真！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-29_xiaohongshu_687fc4cd_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-29_xiaohongshu_687fc4cd_ai-emotional-tension-techniques.md`
