---
title: "AI 视频镜头提示词六段公式"
description: "用视觉风格、主体动作、镜头角度、运镜指令、环境光影和输出参数组织 AI 视频镜头提示词。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "提示词结构"
  - "AI视频"
  - "镜头语言"
  - "运镜"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a15747d_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a15747d_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/seedance_8_element_formula"
  - "20_domain_models/cinematography/camera_movement/back_follow_side_face_reveal"
  - "20_domain_models/cinematography/camera_movement/high_angle_subjective_pressure"
  - "20_domain_models/cinematography/schema/cinematography_prompt_schema"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# AI 视频镜头提示词六段公式

## 定义

AI 视频镜头提示词六段公式，是把单条视频 prompt 拆成：视觉风格、主体动作、镜头角度、AI 运镜指令、环境光影、输出参数。

## 解决什么问题

解决 prompt 只写“电影感”“高级感”“出片”，但没有告诉模型该拍什么、怎么拍、光从哪里来、输出规格是什么的问题。

## 六段结构

| 段落 | 作用 |
| --- | --- |
| 视觉风格 | 定整体质感，例如写实电影、纪录片、商业广告 |
| 主体动作 | 定人物或物体正在做什么 |
| 镜头角度 | 定低机位、俯拍、背面、过肩、主观视角 |
| AI 运镜指令 | 定推、拉、跟拍、环绕、上升、横移等运动 |
| 环境光影 | 定背景、光源、反光、体积光、阴影和氛围 |
| 输出参数 | 定时长、比例、清晰度、人物比例、无畸变等约束 |

## 提示词骨架

```text
视觉风格 + 主体动作 + 镜头角度 + AI运镜指令 + 环境光影 + 输出参数
```

## 常见误区

- 只有风格词，没有主体动作和镜头角度。
- 同一条里叠多个运镜，模型无法稳定执行。
- 忘记输出约束，例如人物比例正常、无广角畸变。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/seedance_8_element_formula|Seedance 8 要素工程化提示词]]
- [[20_domain_models/cinematography/camera_movement/back_follow_side_face_reveal|背面跟拍侧脸揭示]]
- [[20_domain_models/cinematography/camera_movement/high_angle_subjective_pressure|高位主观俯拍压迫感]]
- [[20_domain_models/cinematography/schema/cinematography_prompt_schema|摄影镜头 Schema：景别、机位、焦段、构图、运镜目的]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]

## 来源

- 会AI的猫《ai视频画面怎么才能出片？》
