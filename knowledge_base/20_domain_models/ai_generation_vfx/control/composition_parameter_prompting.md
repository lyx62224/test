---
title: "构图参数提示词化"
description: "把位置、视角、光源方向和画面比例写成可执行参数，让提示词从描述内容升级为描述关系。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "提示词"
  - "构图控制"
  - "AI生成"
  - "关系描述"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a142918_composition-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a142918_composition-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/否定式提示词结构"
  - "20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷"
  - "20_domain_models/ai_generation_vfx/control/黄金三层结构提示词"
  - "20_domain_models/cinematography/composition/composition_position_prompt_explicit_control"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 构图参数提示词化

## 定义

构图参数提示词化，是把创作者脑中的画面关系转译成模型可执行的空间参数：主体位置、留白方向、视角、光源方向、前中后景关系和画幅比例。

## 解决什么问题

只描述人物、服装、场景和风格，模型容易生成漂亮但平均的画面。构图参数能让提示词从“有什么”升级为“这些东西如何相互组织”。

## 提示词要素

- 位置：左侧三分之一、右侧三分之二、画面下方、前景边缘。
- 视角：低角度、俯拍、过肩、侧面、背面。
- 光源：右侧逆光、左前方硬光、门缝光、背景轮廓光。
- 层次：前景遮挡、中景主体、背景柔焦。
- 画幅：9:16、16:9、竖版中景、横版宽银幕。

## 提示词写法

`竖版 9:16，人物位于画面左侧三分之一，右侧保留远景建筑留白，右后方暖色逆光勾出轮廓。`

`过肩视角，前景肩部虚化，中景主体清晰，背景门窗灯光柔焦。`

## 常见失败

- 只写画幅，不写主体和空间关系。
- 只写低角度或过肩，但没有明确谁在前景、谁在中景。
- 多个构图参数互相冲突，例如正面中心构图同时要求大量侧向留白。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/否定式提示词结构|否定式提示词结构]]
- [[20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷|负向提示词规避典型缺陷]]
- [[20_domain_models/ai_generation_vfx/control/黄金三层结构提示词|黄金三层结构提示词]]
- [[20_domain_models/cinematography/composition/composition_position_prompt_explicit_control|构图位置显性化提示词]]

## 来源

- 灵岸LinKon-AI《三招教你如何通过构图摆脱AI感》
