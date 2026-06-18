---
title: "参考素材角色映射"
description: "给每个图片、视频、音频参考分配明确任务，避免多模态视频生成时参考素材互相污染。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "参考素材"
  - "多模态"
  - "Seedance"
  - "主体一致性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md"
  - "../../../../web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/seedance_8_element_formula"
  - "20_domain_models/ai_generation_vfx/tools/agent_video_director_skill"
  - "20_domain_models/delivery_evaluation_learning/monitoring/video_generation_api_execution_boundary"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 参考素材角色映射

## 定义

参考素材角色映射，是在图生视频、首尾帧、视频参考、音频参考等多模态生成中，明确每个素材的用途：它是身份锚点、首帧、尾帧、动作参考、运镜参考、风格参考，还是节奏参考。

## 解决什么问题

解决模型把参考素材混用的问题。例如把风格参考当角色外观，把动作参考里的主体替换掉目标角色，或把音频只当背景而没有用于节奏设计。

## 适用场景

- Seedance / 即梦视频中使用多个 `@image`、`@video`、`@audio` 引用。
- 需要保持同一角色、产品或场景连续。
- 首尾帧目标明确，但中间运动需要由模型补全。
- 用视频素材只借运镜或节奏，不想复制其人物和场景。

## 操作要点

- 每个素材只给一个主要职责，必要时补一个次要职责。
- 在 prompt 中显式写出引用关系，例如：`@image1 仅作为角色外观与服装参考`。
- 区分身份锚点和运动参考：身份锚点锁定脸、服装、产品结构；运动参考只借动作路径和镜头节奏。
- 首尾帧要写清楚过渡方向：从哪个画面开始，经过什么动作，最终到达哪个状态。
- 音频参考要转成可见节奏：鼓点切动作、停顿给表情、高潮给镜头推进或空间揭示。

## 常见误区

- 只上传参考素材，不说明每个素材的角色。
- 同一个参考同时要求外观、风格、动作、运镜全部复刻，导致控制目标混乱。
- 把视频参考写成“参考这个视频”，没有说明要参考运动、构图、节奏还是氛围。
- 首帧和尾帧之间缺少可执行动作，模型只能硬变形。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/seedance_8_element_formula|Seedance 8 要素工程化提示词]]
- [[20_domain_models/ai_generation_vfx/tools/agent_video_director_skill|Agent 视频导演 Skill]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/video_generation_api_execution_boundary|视频生成 API 执行边界]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]

## 来源

- verified source: `knowledge_base/10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md`
- raw source: `web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md`
