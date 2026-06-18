---
title: "细腻情绪身体部位绑定"
description: "把悲伤、压抑、强忍等抽象情绪拆成眼神、睫毛、嘴唇、鼻孔和泪光的可见反应。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "AI演员"
  - "表演"
  - "微表情"
  - "情绪具象化"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/ai_actor_imperfection_layer"
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/character_performance/performance/incidental_micro_actions"
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
  - "20_domain_models/character_performance/performance/惯性动态定格法"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 细腻情绪身体部位绑定

## 定义

细腻情绪身体部位绑定是把抽象情绪词翻译成身体局部的可见反应，让 AI 演员知道应该通过哪些细节来表演，而不是只摆出一个情绪标签。

## 解决什么问题

解决提示词只写“悲伤、想哭、崩溃”时，AI 演员容易生成夸张大哭、空洞表情或情绪不稳定的问题。

## 操作步骤

- 先确定情绪阶段：忍住、快崩溃、已经崩溃、麻木、释然等。
- 再绑定身体部位：眼眶、泪光、睫毛、嘴角、嘴唇、鼻孔、下巴、呼吸。
- 最后写成状态句，而不是词表堆叠：角色仍在克制，眼部和嘴角给出压抑情绪，动作幅度保持很小。

## 提示词模板

`角色处于[情绪阶段]，眼眶[可见反应]，睫毛[细微动作]，嘴唇[张力/颤动/抿住]，鼻翼和呼吸[轻微变化]，整体不是大哭，而是[具体表演状态]。`

## 适用场景

- 情绪特写、短剧哭戏、送别、压抑告白、强忍委屈。
- 需要 AI 演员有“演技”，而不是只有脸部美观。
- 图生视频或视频模型对人物表演细节可控时。

## 常见失败

- 身体部位太多且互相冲突，导致表情混乱。
- 只写局部细节，没有说明情绪阶段，画面缺少表演方向。
- 把“细腻”误写成静止，人物没有呼吸、眼神和嘴部变化。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/ai_actor_imperfection_layer|AI演员不完美质感层]]
- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/character_performance/performance/incidental_micro_actions|人物冗余微动作建立真人感]]
- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]
- [[20_domain_models/character_performance/performance/惯性动态定格法|惯性动态定格法]]

## 来源

- 里加一《AI短剧演员真实感提示词》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.md`
