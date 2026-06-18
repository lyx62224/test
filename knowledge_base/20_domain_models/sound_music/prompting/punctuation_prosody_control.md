---
title: "配音标点韵律控制"
description: "用逗号、句号、问号、感叹号、省略号、波浪号和破折号控制 AI 配音的停顿、收束、重音、尾音和语气转折。"
domain: "sound_music"
subdomain: "prompting"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "AI配音"
  - "TTS"
  - "标点"
  - "韵律"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_feishu_ai_voice_realism_three_step.verified.md"
  - "../../../../web/raw/2026-05-28_feishu_ai_voice_realism_three_step_summary.md"
related_cards:
  - "20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff"
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/sound_music/prompting/audio_timeline_sync_prompting"
  - "20_domain_models/sound_music/prompting/music_rhythm_scene_acceleration"
  - "20_domain_models/sound_music/prompting/sound_design_narrative_context"
  - "20_domain_models/sound_music/prompting/voice_emotion_symbol_combo"
  - "20_domain_models/sound_music/prompting/voice_prompt_rewrite_formula"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 配音标点韵律控制

## 定义

配音标点韵律控制，是把台词文本里的标点当成语音节奏指令，用来影响 AI 配音的停顿、收束、疑问、爆发、尾音和转折。

## 解决什么问题

解决 AI 配音像“平铺直读”、没有真实呼吸、没有思考停顿、情绪一口气冲到底的问题。

## 标点功能

| 标点 | 主要作用 | 适合控制 |
| --- | --- | --- |
| 逗号 | 短暂停顿 | 思考、犹豫、试探、小心翼翼 |
| 句号 | 语气落地 | 平静、冷淡、克制、陈述 |
| 感叹号 | 重音和情绪加强 | 惊讶、愤怒、兴奋、命令 |
| 问号 | 疑问和试探 | 怀疑、不确定、确认 |
| 问号+感叹号 | 质问和爆发 | 激烈反问、情绪失控 |
| 省略号 | 情绪停顿 | 难过、紧张、舍不得、迟疑 |
| 波浪号 | 尾音柔化 | 撒娇、轻快、亲近 |
| 破折号 | 语气转折 | 打断、改口、情绪突变 |

## 提示词写法

```text
请按台词标点控制配音韵律：逗号处短停顿，省略号处拉长情绪停顿，句号处收住语气。
角色声音低而克制，语速偏慢，像在强忍情绪。
```

## 常见失败

- 只写情绪词，不调整台词标点。
- 标点过密，导致配音断裂。
- 感叹号过多，让所有句子都变成喊叫。
- 标点和发声提示互相冲突，例如“语气平静”却使用大量爆发符号。

## 关联知识

- [[20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff|生成边界的成本与稳定性权衡]]
- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/sound_music/prompting/audio_timeline_sync_prompting|声画时间轴同步提示]]
- [[20_domain_models/sound_music/prompting/music_rhythm_scene_acceleration|音乐节奏推动场面变速]]
- [[20_domain_models/sound_music/prompting/sound_design_narrative_context|声音设计改变叙事语境]]
- [[20_domain_models/sound_music/prompting/voice_emotion_symbol_combo|配音情绪符号组合]]
- [[20_domain_models/sound_music/prompting/voice_prompt_rewrite_formula|配音真实感改写公式]]

## 来源

- 飞书《AI 视频配音真实感三步法焚诀》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_feishu_ai_voice_realism_three_step.verified.md`
