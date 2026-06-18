---
title: "绝对主体注意力锚定"
description: "在多人物或复杂场景里先声明绝对主体和主体动作，避免模型把注意力平分给所有人物。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "主体控制"
  - "注意力锚定"
  - "提示词"
  - "多人物场景"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/cinematography/composition/center_composition"
  - "20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure"
  - "20_domain_models/scene_space/environment/object_presence_interference_control"
related_domains:
  - "blocking_staging_action"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 绝对主体注意力锚定

## 定义

绝对主体注意力锚定，是在提示词开头明确“唯一主角/绝对主体”以及该主体正在执行的核心动作，让模型知道画面重点应该落在哪里。

## 解决什么问题

解决大远景、多人物、街道群像中所有人一起执行动作的问题。比如只想让一个女人微笑，如果画面里有多个女人且提示词不锚定主体，模型可能让所有女性角色都笑。

## 操作要点

- 先写主体身份、位置和可识别特征。
- 紧接着写主体核心动作，不要把主体动作埋在末尾。
- 对非主体人物明确“背景人物/弱动作/不抢主体”。
- 场景复杂时，用“唯一执行该动作的主体”强化约束。

## 提示词写法

`唯一绝对主体是画面右侧穿米色风衣的女人，她在街道上向左匀速走路；其他行人只是背景客体，缓慢移动，不做明显表情和动作，不抢主体。`

## 常见误区

- 只写“女人笑起来”，但画面里有多个女人。
- 主体动作被放在长提示词中间，模型抓不到主次。
- 没有说明其他人物不参与核心动作。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/cinematography/composition/center_composition|中心构图]]
- [[20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure|广角突出对峙压迫和侵略感]]
- [[20_domain_models/scene_space/environment/object_presence_interference_control|客体存在感与干扰控制]]
- [[20_domain_models/blocking_staging_action|blocking_staging_action]]

## 来源

- 张mark《AI视频不听话？ 用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md`
