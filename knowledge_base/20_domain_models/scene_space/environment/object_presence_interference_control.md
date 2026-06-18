---
title: "客体存在感与干扰控制"
description: "给背景客体和互动客体分别定规矩，让它们服务主体，而不是成为新的画面重点。"
domain: "scene_space"
subdomain: "environment"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "客体控制"
  - "背景弱化"
  - "互动元素"
  - "画面重点"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/cinematography/composition/背景柔焦分离法"
  - "20_domain_models/lighting_color/color/subject_centered_lighting_color_emotion"
  - "20_domain_models/scene_space/environment/dialogue_background_emotional_reinforcement"
related_domains:
  - "ai_generation_vfx"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 客体存在感与干扰控制

## 定义

客体存在感与干扰控制，是把主体之外的建筑、路人、摊贩、车辆、道具分成背景客体和互动客体，并分别限制它们的动作强度。

## 解决什么问题

解决复杂场景里客体无差别抢注意力的问题。所有客体如果都被写得很活跃，模型会把它们误判为新主体，导致主角动作丢失。

## 操作要点

- 背景客体只提供氛围，例如建筑静止、行人慢速移动。
- 互动客体只做低幅度配合，例如摊贩抬头看向主体。
- 明确客体“不抢主体镜头”。
- 客体动作必须围绕主体动作发生，不能另开剧情。

## 提示词写法

`街道建筑保持静止，远处行人缓慢移动且不看镜头；路边花摊摊贩作为互动客体，轻微抬头看向主体，手部小幅整理花束，不抢主体。`

## 常见误区

- 给每个路人都写动作，造成画面多中心。
- 互动客体动作过强，变成新主角。
- 背景元素和主体动作没有关系。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor|绝对主体注意力锚定]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/cinematography/composition/背景柔焦分离法|背景柔焦分离法]]
- [[20_domain_models/lighting_color/color/subject_centered_lighting_color_emotion|主体中心光影色彩情绪]]
- [[20_domain_models/scene_space/environment/dialogue_background_emotional_reinforcement|对话背景情绪强化]]
- [[20_domain_models/ai_generation_vfx|ai_generation_vfx]]

## 来源

- 张mark《AI视频不听话？ 用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md`
