---
title: "复杂画面层级提示词拆分"
description: "把复杂参考图拆成前景、主体、背景、光感、构图和节奏，分别约束每层生成。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags: "[\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"层次感\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"复杂画面\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"提示词\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\", \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"图生视频\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"]"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69eb41f8_prompt-length-layered-image.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity"
  - "20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule"
  - "20_domain_models/cinematography/composition/foreground_occlusion_dirty_frame"
  - "20_domain_models/lighting_color/color/subject_centered_lighting_color_emotion"
  - "20_domain_models/scene_space/environment/object_presence_interference_control"
related_domains:
  - "scene_space"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 复杂画面层级提示词拆分

## 定义

复杂画面层级提示词拆分，是把一张内容多、景深多、元素多的参考图拆成前景、主体、背景、光感、构图和节奏等层级分别描述。

## 解决什么问题

解决 AI 视频只有主体在动、但背景和前景缺少声明，导致画面没有质感和层次的问题。

## 操作要点

- 前景：说明遮挡物、虚化、边缘进入方向。
- 主体：写清动作、状态、微表情和关键道具。
- 背景：写清动态或静态，不让背景随机抢戏。
- 光感：明确逆光、体积光、沉浸光或弱化背景光。
- 构图：说明镜头技法和主体空间关系。

## 提示词写法

`前景虚化遮挡从画面边缘伸入，主体机械手臂细节清晰，背景博物馆沉在逆光中，体积光穿过雾气，镜头隔着环境观察主体。`

## 常见误区

- 复杂图只写主体动作。
- 每层都写强动作，导致生成焦点分裂。
- 背景元素没有存在感规则。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity|提示词长度随参考图复杂度调整]]
- [[20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule|明确目标短提示词规则]]
- [[20_domain_models/cinematography/composition/foreground_occlusion_dirty_frame|前景构图 / 脏构图]]
- [[20_domain_models/lighting_color/color/subject_centered_lighting_color_emotion|主体中心光影色彩情绪]]
- [[20_domain_models/scene_space/environment/object_presence_interference_control|客体存在感与干扰控制]]
- [[20_domain_models/scene_space|scene_space]]

## 来源

- 何止维《想要画面具有层次感，提示词是写多还是少？》
