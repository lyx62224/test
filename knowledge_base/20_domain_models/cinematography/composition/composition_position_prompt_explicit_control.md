---
title: "构图位置显性化提示词"
description: "把主体位置写成明确的三分之一、三分之二、左侧、右侧、留白等构图指令，打破 AI 默认中心构图。"
domain: "cinematography"
subdomain: "composition"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "构图"
  - "提示词"
  - "三分法"
  - "去AI感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a142918_composition-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a142918_composition-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/composition_parameter_prompting"
  - "20_domain_models/cinematography/composition/asymmetric_visual_balance"
  - "20_domain_models/cinematography/composition/center_composition"
  - "20_domain_models/cinematography/composition/rule_of_thirds"
  - "20_domain_models/cinematography/composition/visual_flow_guided_composition"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 构图位置显性化提示词

## 定义

构图位置显性化提示词，是把隐性的画面安排直接写进提示词，例如“主体位于画面左侧三分之一”“右侧留白”“人物放在画面三分之二处”，让 AI 不再默认把主体放在正中心。

## 解决什么问题

AI 画面常见的假感不只来自画质，而来自结构过于平均、主体过度居中、空间没有方向。显性位置指令能让主体和环境产生关系，画面更像人为构思过。

## 可见线索

- 主体偏离画面几何中心。
- 画面一侧保留明确呼吸空间。
- 人物视线、身体朝向或动作方向与留白区域呼应。
- 背景不再只是填充，而是参与叙事。

## 提示词写法

`将人物放在画面左侧三分之一处，右侧保留环境留白。`

`主体位于画面右侧三分之二处，左侧用远景建筑和雾气形成空间纵深。`

`不要中心构图，人物偏左，视线朝向右侧空白区域。`

## 常见失败

- 只写“电影感构图”，没有明确主体位置。
- 偏移主体后没有补视觉平衡，导致画面一边太空。
- 只改位置，不写人物视线、光源或环境关系。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/composition_parameter_prompting|构图参数提示词化]]
- [[20_domain_models/cinematography/composition/asymmetric_visual_balance|非对称视觉平衡]]
- [[20_domain_models/cinematography/composition/center_composition|中心构图]]
- [[20_domain_models/cinematography/composition/rule_of_thirds|三分法构图]]
- [[20_domain_models/cinematography/composition/visual_flow_guided_composition|视觉动线引导构图]]

## 来源

- 灵岸LinKon-AI《三招教你如何通过构图摆脱AI感》
