---
title: "AI视频时间段状态规划"
description: "把 5-10 秒视频拆成明确时间段，规定每段主体位置、动作和镜头状态，避免模型随机发挥导致节奏混乱。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "时间节奏"
  - "状态演变"
  - "分段提示词"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control"
  - "20_domain_models/cinematography/camera_movement/subject_locked_camera_follow_logic"
  - "20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy"
related_domains:
  - "ai_generation_vfx"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# AI视频时间段状态规划

## 定义

AI视频时间段状态规划，是把一条 5-10 秒视频按秒拆成连续阶段，并明确每个阶段主体位置、动作、镜头和画面状态。

## 解决什么问题

解决 AI 视频动作忽快忽慢、状态混乱和角色随机发挥的问题。没有时间段约束时，模型可能不知道什么时候入画、什么时候到中心、什么时候离开。

## 操作要点

- 用秒数拆分阶段，例如 1-3 秒、4-6 秒、7-10 秒。
- 每段都写主体位置、核心动作和镜头关系。
- 阶段之间保持同一主体和同一动作逻辑。
- 不要在短视频里加入过多状态变化。

## 提示词写法

`1-3秒：主体从画面右侧入镜，向左匀速走路，手臂自然摆动；4-6秒：主体走到画面中心，轻微侧头观察；7-10秒：主体继续走向画面左侧，镜头同速跟随并保持主体居中。`

## 常见误区

- 只写最终效果，不写过程状态。
- 每个时间段加入新的核心动作。
- 时间段之间主体位置和镜头方向不连续。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]]
- [[20_domain_models/cinematography/camera_movement/subject_locked_camera_follow_logic|主体锁定镜头跟随逻辑]]
- [[20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure|广角突出对峙压迫和侵略感]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy|镜头必要性分级]]
- [[20_domain_models/ai_generation_vfx|ai_generation_vfx]]

## 来源

- 张mark《AI视频不听话？ 用科学生成法驯服》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a16a959_ai-realistic-camera-language.md`
