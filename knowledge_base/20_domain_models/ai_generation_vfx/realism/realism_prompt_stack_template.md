---
title: "真实感提示词堆栈模板"
description: "用主体、场景、主动作、镜头、环境干扰、微动作、表情肢体和物理细节组成稳定的真实感提示词。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "提示词模板"
  - "真实感"
  - "AI视频"
  - "电影感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md"
  - "../../../10_verified_sources/records/2026-04-09_xiaohongshu_1775722348778.verified.md"
  - "../../../../web/raw/2026-04-09_xiaohongshu_1775722348778.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/physical_feedback_realism"
  - "20_domain_models/ai_generation_vfx/realism/skin_light_foreground_prompt_triage"
  - "20_domain_models/character_performance/performance/incidental_micro_actions"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
created_at: "2026-05-22"
updated_at: "2026-05-22"
---

# 真实感提示词堆栈模板

## 定义

真实感提示词堆栈，是把“更真实”拆成可生成的画面部件，而不是只写一个抽象形容词。

## 结构

`主体 + 场景 + 主动作 + 主观/跟随运镜 + 合理环境干扰 + 人物微动作 + 表情肢体反应 + 皮肤/环境物理细节`

## 示例

`一个女人坐在窗边喝热咖啡，喝之前先轻轻吹一下杯口热气，手指自然调整杯柄，窗帘被风轻轻吹动，画面前景有玻璃反光和轻微噪点，人物皮肤保留真实纹理。`

`暴风雪中的男人站在路灯下说话，呼出明显白气，轻轻吸鼻子，身体微微发抖，衣领和头发被风吹动，雪花从镜头前掠过，皮肤有冻红和疲惫细节。`

## 适用场景

- AI 视频看起来像摆拍。
- 人物动作和环境没有互动。
- 画面过度干净、过度稳定、过度磨皮。

## 常见失败

- 单条提示词承载太多动作，8 秒内容塞不下。
- 只补皮肤细节，不补镜头和环境。
- 把真实感写成风格词，没有落到可见动作。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/physical_feedback_realism|物理反馈真实感]]
- [[20_domain_models/ai_generation_vfx/realism/skin_light_foreground_prompt_triage|人物真实感三类提示词排查]]
- [[20_domain_models/character_performance/performance/incidental_micro_actions|人物冗余微动作建立真人感]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]

## 来源

- Xuan酱《5大技巧，让你的AI视频更真实！》
- 赛博AI关注《AI人物太假？三大提示词，让你AI视频更真实》
