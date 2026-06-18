---
title: "克制哭戏微表情时间轴"
description: "用 0-8 秒连续镜头表现从平静到隐忍落泪的情绪推进，强调构图锁定、身份一致和声音约束。"
domain: "character_performance"
subdomain: "performance"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "微表情"
  - "哭戏"
  - "隐忍"
  - "连续镜头"
source_refs:
  - "../../../10_verified_sources/records/2026-06-15_xiaohongshu_ai-comic-expression-camera-microexpression.verified.md"
  - "../../../../web/raw/2026-06-15_xiaohongshu_ai-comic-expression-camera-microexpression.md"
related_cards:
  - "20_domain_models/character_performance/performance/ai_comic_expression_prompt_matrix"
  - "20_domain_models/character_performance/performance/unnatural_action_expression_check"
created_at: "2026-06-15"
updated_at: "2026-06-15"
---

# 克制哭戏微表情时间轴

## 定义

克制哭戏微表情时间轴，是在单一连续镜头里，将“难过但忍住”拆成眼神、嘴唇、眉头、泪光和呼吸的渐进变化。

## 解决什么问题

- 避免把悲伤直接写成夸张大哭、张嘴哭喊或抽泣。
- 避免视频生成中途改变人物身份、构图、光线和背景。
- 让 8 秒短镜头具备清楚的情绪推进。

## 时间轴

| 时间 | 表演目标 | 可见线索 |
|---|---|---|
| 0-2 秒 | 安静平静 | 眼神低垂，嘴唇放松，表情平静安静 |
| 2-5 秒 | 情绪被压住 | 嘴唇轻轻抿住，嘴角微微下压，眉头轻皱，眼神失落委屈 |
| 5-8 秒 | 隐忍落泪 | 眼眶湿润，左侧脸颊出现一两滴细小自然泪滴或泪痕，像努力忍住眼泪 |

## Prompt 模板

```text
单一连续镜头，无剪切，无镜头移动。严格保持原图构图，半脸近景，人物身份、脸型、发型、服装、光线、色调色彩和背景不变。
人物从安静平静逐渐过渡到克制难过。
0-2秒：眼神低垂，嘴唇放松，表情平静安静。
2-5秒：嘴唇轻轻抿住，嘴角微微下压，眉头轻皱，眼神失落委屈。
5-8秒：眼眶湿润，左侧脸颊出现一两滴细小自然泪滴或泪痕，像努力忍住眼泪。
全程表情自然细腻，情绪安静隐忍，不大哭，不张嘴哭喊，不夸张抽泣。
音频只保留人物极轻微的真实声音：轻微鼻息、压抑呼吸、短促吸气、低声哽咽和克制哭腔，音量很小，贴近面部。
无背景音乐，无配乐，无旁白，无台词，无字幕。
```

## 操作要点

- 先锁定画面：单一连续镜头、无剪切、无镜头移动、人物身份和背景不变。
- 再写情绪曲线：平静 -> 失落委屈 -> 眼眶湿润/自然泪痕。
- 声音只保留极轻微的真实呼吸和哽咽，不加入音乐、旁白、台词和字幕。

## 常见误区

- 加入大幅运镜，导致微表情不可见。
- 写成“大哭、崩溃、喊叫”，破坏克制感。
- 忽略“原图构图和身份不变”，造成角色漂移。

## 关联知识

- [[20_domain_models/character_performance/performance/ai_comic_expression_prompt_matrix|AI 漫剧表情提示词矩阵]]
- [[20_domain_models/character_performance/performance/unnatural_action_expression_check|动作与表情不自然检查]]

## 来源

- 小红书《花一万积分测试出的 ai 表演微表情》，视频抽帧 OCR + 正文，2026-06-15 整理。
- verified source: `knowledge_base/10_verified_sources/records/2026-06-15_xiaohongshu_ai-comic-expression-camera-microexpression.verified.md`
- raw source: `web/raw/2026-06-15_xiaohongshu_ai-comic-expression-camera-microexpression.md`
