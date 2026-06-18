---
title: "配音真实感改写公式"
description: "把原始台词改写成“情绪目标 + 标点韵律 + 发声提示 + 台词文本”的结构，让 AI 配音更像真人表达。"
domain: "sound_music"
subdomain: "prompting"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "AI配音"
  - "改写公式"
  - "声音提示词"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_feishu_ai_voice_realism_three_step.verified.md"
  - "../../../../web/raw/2026-05-28_feishu_ai_voice_realism_three_step_summary.md"
related_cards:
  - "20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff"
  - "20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation"
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/sound_music/prompting/audio_timeline_sync_prompting"
  - "20_domain_models/sound_music/prompting/punctuation_prosody_control"
  - "20_domain_models/sound_music/prompting/sound_design_narrative_context"
  - "20_domain_models/sound_music/prompting/voice_emotion_symbol_combo"
  - "20_domain_models/sound_music/schema/sound_music_prompt_schema"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 配音真实感改写公式

## 定义

配音真实感改写公式，是把一段普通台词改写成包含情绪目标、标点韵律、发声提示和最终台词的结构，让 AI 配音更接近真人表达。

## 公式

```text
配音 prompt = 情绪目标 + 发声方式 + 标点策略 + 改写后台词
```

## 操作步骤

1. 判断角色此刻的情绪，不要只写“自然”。
2. 选择发声方式：语速、音量、气息、声线、尾音。
3. 调整台词标点：停顿、收束、重音、疑问、转折。
4. 检查标点和发声提示是否一致。

## Prompt 模板

```text
情绪目标：{emotion}
发声方式：{voice_style}
标点策略：{punctuation_strategy}
台词：{rewritten_line}
```

## 示例

```text
情绪目标：失望但不想失控。
发声方式：语速慢，音量低，气息发紧，尾音下沉。
标点策略：使用短句和省略号，避免感叹号。
台词：我以为，你会明白的。可是……算了。
```

## 常见失败

- 只把原台词交给配音模型，没有任何发声提示。
- 只写“真实配音”“有感情”，缺少可执行参数。
- 标点策略和情绪冲突。
- 每句都写同一种强情绪，导致整段没有层次。

## 关联知识

- [[20_domain_models/delivery_evaluation_learning/monitoring/generation_boundary_cost_stability_tradeoff|生成边界的成本与稳定性权衡]]
- [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]]
- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/sound_music/prompting/audio_timeline_sync_prompting|声画时间轴同步提示]]
- [[20_domain_models/sound_music/prompting/punctuation_prosody_control|配音标点韵律控制]]
- [[20_domain_models/sound_music/prompting/sound_design_narrative_context|声音设计改变叙事语境]]
- [[20_domain_models/sound_music/prompting/voice_emotion_symbol_combo|配音情绪符号组合]]
- [[20_domain_models/sound_music/schema/sound_music_prompt_schema|声音音乐 Schema：环境声、定向音效、对白、音乐、声画关系]]

## 来源

- 飞书《AI 视频配音真实感三步法焚诀》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_feishu_ai_voice_realism_three_step.verified.md`
