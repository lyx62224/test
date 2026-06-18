---
title: "物理反馈真实感"
description: "让人物动作对环境产生泥水飞溅、衣服被风吹动、水面涟漪等可见反馈。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "真实感"
  - "物理反馈"
  - "环境互动"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template"
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/scene_space/environment_foreground_interference"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 物理反馈真实感

## 定义

物理反馈真实感是让动作和环境发生因果关系：脚踩泥地有泥水，风吹会动衣服，人在寒冷中呼白气。

## 解决什么问题

解决 AI 视频人物和世界互不影响、动作像悬浮在背景上的问题。

## 适用场景

- 雨雪、泥地、水边、大风、寒冷、高强度动作。
- 人物与场景接触明确的镜头。
- 需要从“高清”转为“可信”。

## 提示词写法

`mud splashes`, `wind-blown clothes`, `water ripples`, `breathing vapor`, `角色踏入泥地时泥水真实飞溅到裤脚和鞋面`。

## 常见失败

- 动作和反馈时间顺序不清。
- 反馈过多，画面变脏。
- 反馈与环境条件不匹配。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template|真实感提示词堆栈模板]]
- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]]

## 来源

- Xuan酱《5大技巧，让你的AI视频更真实！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md`
- raw source: `web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md`
