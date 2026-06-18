---
title: "时尚人像质感分层提示词"
description: "把脸部、五官、头发、眼神和摄影介质分开描述，避免 AI 时尚大片廉价假脸和头盔头。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "人像质感"
  - "时尚摄影"
  - "去AI感"
  - "提示词"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067316647.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067316647.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/physiological_noise_texture"
  - "20_domain_models/ai_generation_vfx/realism/skin_light_foreground_prompt_triage"
  - "20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 时尚人像质感分层提示词

## 定义

时尚人像质感分层提示词，是把人像真实感拆成脸部皮肤、五官结构、头发丝、眼神表达和摄影介质五层分别控制，而不是只写“高级时尚大片”。

## 解决什么问题

解决 AI 时尚人像脸部过度磨皮、头发像头盔、眼神空、五官糊、皮肤和头发没有专业摄影质感的问题。

## 操作步骤

- 脸部质感：写 natural skin texture、visible pores、cinematic skin tones、subtle imperfections。
- 五官细节：写 defined cheekbones、expressive eyes、natural lips texture、detailed eyelashes。
- 头发质感：写 individual hair strands、natural hair movement、realistic hair texture、soft light on hair。
- 眼神表达：写 powerful gaze、confident expression、subtle emotion in the eyes。
- 摄影介质：用 medium format camera、fashion magazine cover quality 等约束商业摄影标准。

## 常见失败

- 只写“真实皮肤”，没有单独控制头发和眼神。
- 质感词全部堆在一起，缺少层级。
- 杂志级强化词替代了具体光线、皮肤和头发描述。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]]
- [[20_domain_models/ai_generation_vfx/realism/skin_light_foreground_prompt_triage|人物真实感三类提示词排查]]
- [[20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume|皮肤油光镜面反射体积感]]

## 来源

- 站酷《从AI假脸到真人脸我只改了1%》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067316647.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067316647.md`
