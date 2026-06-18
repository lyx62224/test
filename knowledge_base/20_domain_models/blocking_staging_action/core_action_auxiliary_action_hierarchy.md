---
title: "核心动作与辅助动作层级"
description: "先定一个核心动作，再让手部、头部、视线等小动作服务它，避免多个动作同时抢模型注意力。"
domain: "blocking_staging_action"
subdomain: "action"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "核心动作"
  - "辅助动作"
  - "动作层级"
  - "人物调度"
source_refs:
  - "../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md"
  - "../../../web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/blocking_staging_action/staging_position_orientation_motion_emotion"
  - "20_domain_models/character_performance/performance/incidental_micro_actions"
  - "20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure"
related_domains:
  - "ai_generation_vfx"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 核心动作与辅助动作层级

## 定义

核心动作与辅助动作层级，是先确定一个主要动作，再把小动作设计为它的补充，而不是让角色同时做多个同等重要的动作。

## 解决什么问题

解决 AI 视频主体动作变形、画面无重点的问题。模型同时接到走路、挥手、打招呼、转身、拿东西等动作时，会难以判断哪个动作最重要。

## 操作要点

- 核心动作只能有一个，例如“向左走路”。
- 辅助动作必须弱于核心动作，例如自然摆臂、头部偶尔侧转。
- 无关动作要删除，而不是继续堆提示词。
- 动作层级最好按“核心动作 -> 辅助动作 -> 微动作”书写。

## 提示词写法

`核心动作：女人向左匀速走路；辅助动作：手臂自然摆动，脚步稳定；微动作：头部偶尔轻微侧转观察四周；不加入挥手、打招呼或拿东西等无关动作。`

## 常见误区

- 每个动作都写得很强，模型无法排序。
- 辅助动作和核心动作方向冲突。
- 为了丰富画面加入无关动作，反而破坏主体执行。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor|绝对主体注意力锚定]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/blocking_staging_action/staging_position_orientation_motion_emotion|调度四要素匹配情绪]]
- [[20_domain_models/character_performance/performance/incidental_micro_actions|人物冗余微动作建立真人感]]
- [[20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure|广角突出对峙压迫和侵略感]]
- [[20_domain_models/ai_generation_vfx|ai_generation_vfx]]

## 来源

- 张mark《AI视频不听话？ 用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md`
