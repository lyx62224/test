---
title: "配音情绪符号组合"
description: "把停顿、尾音、重音、疑问和转折组合起来，让 AI 配音表达撒娇、警告、思考、愤怒、难过、紧张等复杂情绪。"
domain: "sound_music"
subdomain: "prompting"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "AI配音"
  - "情绪"
  - "语气"
  - "提示词"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_feishu_ai_voice_realism_three_step.verified.md"
  - "../../../../web/raw/2026-05-28_feishu_ai_voice_realism_three_step_summary.md"
related_cards:
  - "20_domain_models/character_performance/performance/expressive_body_language_chain"
  - "20_domain_models/character_performance/relationship/character_relationship_state_machine"
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/sound_music/prompting/audio_timeline_sync_prompting"
  - "20_domain_models/sound_music/prompting/punctuation_prosody_control"
  - "20_domain_models/sound_music/prompting/sound_design_narrative_context"
  - "20_domain_models/sound_music/prompting/voice_prompt_rewrite_formula"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 配音情绪符号组合

## 定义

配音情绪符号组合，是针对一种情绪选择一组标点和发声提示，而不是依赖单一符号。复杂情绪通常由停顿、尾音、重音、疑问、转折和气息共同构成。

## 情绪组合方向

| 情绪 | 符号倾向 | 发声倾向 |
| --- | --- | --- |
| 撒娇 | 逗号、波浪号、轻问句 | 尾音柔软、语速轻快、音量偏低 |
| 警告 | 句号、短句、少量重音 | 低声、克制、压迫感 |
| 思考 | 逗号、省略号 | 语速放慢、像在组织语言 |
| 愤怒 | 感叹号、问号+感叹号 | 重音更强、气息更急、音量上升 |
| 难过 | 省略号、短句 | 声音发紧、气息断续、尾音下沉 |
| 开心 | 感叹号、波浪号 | 语速略快、尾音上扬、声音更亮 |
| 紧张 | 逗号、省略号、短问句 | 呼吸浅、语速不稳、音量收小 |
| 怀疑 | 问号、逗号 | 尾音上扬、语气试探 |
| 安慰 | 逗号、句号 | 语速慢、音色柔和但稳定 |
| 反派压迫感 | 句号、破折号、短停顿 | 低声、慢速、重音少但压迫强 |

## Prompt 写法

```text
情绪：紧张但强装镇定。
标点策略：多用短逗号和少量省略号，避免连续感叹号。
发声提示：语速略慢，呼吸浅，声音压低，尾音有轻微颤动。
```

## 常见失败

- 情绪和符号不匹配，例如“难过”却使用大量兴奋感叹号。
- 只有标点，没有发声提示，模型只能猜音色和气息。
- 一个句子里塞太多符号，导致语气碎裂。

## 关联知识

- [[20_domain_models/character_performance/performance/expressive_body_language_chain|表情与肢体动作链]]
- [[20_domain_models/character_performance/relationship/character_relationship_state_machine|人物关系状态机]]
- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/sound_music/prompting/audio_timeline_sync_prompting|声画时间轴同步提示]]
- [[20_domain_models/sound_music/prompting/punctuation_prosody_control|配音标点韵律控制]]
- [[20_domain_models/sound_music/prompting/sound_design_narrative_context|声音设计改变叙事语境]]
- [[20_domain_models/sound_music/prompting/voice_prompt_rewrite_formula|配音真实感改写公式]]

## 来源

- 飞书《AI 视频配音真实感三步法焚诀》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_feishu_ai_voice_realism_three_step.verified.md`
