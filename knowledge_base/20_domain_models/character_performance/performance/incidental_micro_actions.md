---
title: "人物冗余微动作建立真人感"
description: "给人物加入吹咖啡、呼白气、吸鼻子、调整手势等看似多余但符合场景的小动作。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "表演"
  - "微动作"
  - "真人感"
  - "动作细节"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
  - "20_domain_models/scene_space/environment_foreground_interference"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 人物冗余微动作建立真人感

## 定义

冗余微动作是主动作之外的细小反应，它们不直接推进剧情，却能证明人物真的处在当前环境中。

## 解决什么问题

解决 AI 人物只执行主动作、像机械木偶、缺少生活反应的问题。

## 适用场景

- 日常生活、情绪戏、冷环境、饮食动作。
- 角色动作太机械、太直接时。
- 需要让人物更自然、更像真人时。

## 提示词写法

`subtle micro-actions`, `natural small gestures`, `realistic breathing vapor`, `人物喝咖啡前轻轻吹热气，手指自然调整杯柄`。

## 常见失败

- 微动作太多，8 秒内容塞不下。
- 微动作和场景无关。
- 动作只是文字描述，画面中没有可见执行步骤。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]
- [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]]

## 来源

- Xuan酱《5大技巧，让你的AI视频更真实！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md`
- raw source: `web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md`
