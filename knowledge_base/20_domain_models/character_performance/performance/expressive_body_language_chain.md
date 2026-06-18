---
title: "表情与肢体动作链"
description: "把情绪拆成眼神、头部、肩颈、身体重心和手部反应，而不是只写一个情绪词。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "表演"
  - "肢体语言"
  - "情绪动作"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/character_performance/performance/incidental_micro_actions"
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
  - "20_domain_models/scene_space/environment_foreground_interference"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 表情与肢体动作链

## 定义

表情与肢体动作链是把情绪表现拆成多个可见身体线索，例如翻白眼、转头、后退、低头笑、身体失衡。

## 解决什么问题

解决人物面部有表情但身体僵硬、情绪没有过程、故事感不足的问题。

## 适用场景

- 轻蔑、不屑、得意、惊吓、醉意、疯癫。
- 人物情绪需要明确被观众感知。
- 表情有了但动作不成立时。

## 提示词写法

`expressive body language`, `subtle head tilt`, `rolling eyes then turning away`, `先翻白眼，再转头避开对方，嘴角轻微下压`。

## 常见失败

- 只写 natural expression，没有可见动作。
- 动作链超过时间预算。
- 表情、身体重心和情境互相矛盾。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/character_performance/performance/incidental_micro_actions|人物冗余微动作建立真人感]]
- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]
- [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]]

## 来源

- Xuan酱《5大技巧，让你的AI视频更真实！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md`
- raw source: `web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md`
