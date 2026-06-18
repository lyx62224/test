---
title: "提示词逻辑链注意力控制"
description: "用主体、动作、客体、镜头、光影和时间节奏建立提示词之间的逻辑联系，让 AI 视频模型优先抓住重点。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "concept"
status: "verified"
confidence: "high"
tags:
  - "提示词逻辑"
  - "注意力控制"
  - "AI视频"
  - "生成稳定性"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor"
  - "20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy"
  - "20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure"
  - "20_domain_models/editing_continuity/storyboard/ai_video_timeline_state_staging"
  - "20_domain_models/scene_space/environment/object_presence_interference_control"
related_domains:
  - "cinematography"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 提示词逻辑链注意力控制

## 定义

提示词逻辑链注意力控制，是把 AI 视频提示词组织成一条可执行链路：谁是主体、主体做什么、客体如何配合、镜头看哪里、光影服务什么情绪、每个时间段状态如何变化。

## 解决什么问题

解决提示词越堆越多但视频越不听话的问题。模型会优先执行图像和文字里最清晰、关联最强的重点；如果提示词内部没有主次关系，背景人物、道具和环境都会抢注意力。

## 操作要点

- 先确定绝对主体，再围绕主体写动作。
- 给核心动作排序，辅助动作只能服务核心动作。
- 明确客体是背景、互动对象还是触发事件。
- 镜头运动要始终围绕主体和核心动作。
- 光影色彩要让主体成为情绪中心。
- 用秒数拆分状态演变，避免模型随机发挥。

## 提示词写法

`绝对主体：街道上的女人；核心动作：向左匀速走路；客体：建筑静止、行人慢速移动且不抢主体；镜头：同速左移跟拍并保持主体居中；光影：主体身上暖黄色路灯，背景冷蓝弱化；时间：1-3秒入画，4-6秒到画面中心，7-10秒走向左侧。`

## 常见误区

- 把主体动作埋在一大段提示词中。
- 同时给多个角色写同等强度动作。
- 镜头、光影、时间节奏各写各的，没有共同服务主体。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor|绝对主体注意力锚定]]
- [[20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy|核心动作与辅助动作层级]]
- [[20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure|广角突出对峙压迫和侵略感]]
- [[20_domain_models/editing_continuity/storyboard/ai_video_timeline_state_staging|AI视频时间段状态规划]]
- [[20_domain_models/scene_space/environment/object_presence_interference_control|客体存在感与干扰控制]]
- [[20_domain_models/cinematography|cinematography]]

## 来源

- 张mark《AI视频不听话？ 用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md`
