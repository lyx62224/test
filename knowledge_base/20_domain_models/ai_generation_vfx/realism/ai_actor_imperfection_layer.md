---
title: "AI演员不完美质感层"
description: "在演员关键帧里主动写入毛孔、眼下泛红、泪痕、卡粉和肤色变化，先打破 AI 默认完美脸。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "AI演员"
  - "真实感"
  - "反完美"
  - "皮肤质感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法"
  - "20_domain_models/character_performance/performance/subtle_emotion_body_part_binding"
  - "20_domain_models/cinematography/shot_size/close_up_emotion_amplifier"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# AI演员不完美质感层

## 定义

AI 演员不完美质感层是在角色外貌描述中加入轻微、可控、符合妆面和情绪的瑕疵，让角色从“精修虚拟人”靠近“被镜头拍到的真人演员”。

## 解决什么问题

解决 AI 默认生成五官过分协调、皮肤过度光滑、脸部缺少真实肌理，导致短剧角色像假人或美颜模型的问题。

## 提示词写法

- 先写人物身份和造型，再补真实皮肤层：轻微毛孔、自然肤色变化、眼下泛红、淡淡泪痕、妆面卡粉。
- 瑕疵要绑定情绪和妆造，不要泛泛堆“脏、丑、破损”。
- 用“轻微、自然、淡淡、可见但不过度”控制强度，避免把真实感写成病态或脏污。

## 适用场景

- AI 短剧、古风人物、近景和特写表演。
- 需要角色承担情绪戏，而不是只展示漂亮脸的镜头。
- 先生成演员关键帧，再进入图生视频或智能分镜流程。

## 常见失败

- 只写“美女”“高清”“精致”，模型会回到过度完美。
- 瑕疵不服务人物状态，画面变脏但没有表演信息。
- 在远景里写过多皮肤细节，模型无法稳定呈现。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法|颗粒灰度质感法]]
- [[20_domain_models/character_performance/performance/subtle_emotion_body_part_binding|细腻情绪身体部位绑定]]
- [[20_domain_models/cinematography/shot_size/close_up_emotion_amplifier|特写作为情绪放大器]]

## 来源

- 里加一《AI短剧演员真实感提示词》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.md`
