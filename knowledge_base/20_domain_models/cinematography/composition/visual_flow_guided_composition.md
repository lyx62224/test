---
title: "视觉动线引导构图"
description: "用人物视线、光源方向、道路延伸、烟雾走向等动线控制观众观看顺序，避免 AI 元素平均铺开。"
domain: "cinematography"
subdomain: "composition"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "构图"
  - "视觉动线"
  - "引导线"
  - "信息层次"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a142918_composition-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a142918_composition-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/composition_parameter_prompting"
  - "20_domain_models/cinematography/composition/asymmetric_visual_balance"
  - "20_domain_models/cinematography/composition/composition_position_prompt_explicit_control"
  - "20_domain_models/cinematography/composition/diagonal_composition"
  - "20_domain_models/cinematography/composition/leading_lines"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 视觉动线引导构图

## 定义

视觉动线引导构图，是在画面里设计观众先看哪里、再看哪里。动线可以来自人物视线、肢体方向、光源方向、道路延伸、烟雾走向、明暗梯度或景深层次。

## 解决什么问题

AI 默认容易把元素平均铺开，导致画面信息多但观看顺序混乱。动线能把信息堆砌变成信息叙事。

## 可见线索

- 有明确视觉入口，例如亮光、人物脸、手部动作或前景遮挡。
- 人物视线或身体方向指向下一信息区。
- 光源、道路、栏杆、烟雾、衣摆等形成隐性线条。
- 主体区域和次要区域的信息密度不同。

## 提示词写法

`人物视线朝向画面右侧远处灯光，烟雾从左下向右上延伸，形成明确视觉动线。`

`单侧光源从右侧门窗透入，引导观众视线从人物脸部移动到背景建筑。`

`用道路延伸线和人物手势共同指向远处目标。`

## 常见失败

- 画面有很多元素，但没有观看顺序。
- 人物视线方向和留白方向矛盾。
- 光源、构图和动作各自为政，无法形成同一条视觉路径。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/composition_parameter_prompting|构图参数提示词化]]
- [[20_domain_models/cinematography/composition/asymmetric_visual_balance|非对称视觉平衡]]
- [[20_domain_models/cinematography/composition/composition_position_prompt_explicit_control|构图位置显性化提示词]]
- [[20_domain_models/cinematography/composition/diagonal_composition|对角线构图]]
- [[20_domain_models/cinematography/composition/leading_lines|引导线构图]]

## 来源

- 灵岸LinKon-AI《三招教你如何通过构图摆脱AI感》
