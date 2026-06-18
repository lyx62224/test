---
title: "画面太干净的五维诊断"
description: "从镜头、环境、微动作、表情肢体、瑕疵反馈五个维度判断 AI 画面为什么太假。"
domain: "delivery_evaluation_learning"
subdomain: "realism_checks"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "质量检查"
  - "真实感"
  - "去AI味"
  - "太干净"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.md"
  - "../../../10_verified_sources/records/2026-04-09_xiaohongshu_1775722348778.verified.md"
  - "../../../../web/raw/2026-04-09_xiaohongshu_1775722348778.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template"
  - "20_domain_models/cinematography/camera_movement/subjective_follow_camera"
  - "20_domain_models/scene_space/environment_foreground_interference"
created_at: "2026-05-22"
updated_at: "2026-05-22"
---

# 画面太干净的五维诊断

## 定义

当 AI 画面看起来高清、平滑、完整，但仍然像渲染样片时，先不要继续堆画质词，而要检查镜头、环境、动作、表演和物理反馈是否缺少现实世界的不完美。

## 检查维度

| 维度 | 问题 | 修正方向 |
| --- | --- | --- |
| 运镜 | 镜头是不是太客观、太稳？ | 第一视角、跟随、手持、甩镜头 |
| 环境 | 主角是否像贴在背景上？ | 路人、窗帘、雨滴、反光、前景遮挡 |
| 微动作 | 人物是否只做主动作？ | 吹咖啡、呼白气、吸鼻子、调整手势 |
| 表情肢体 | 情绪是否只靠脸？ | 歪头、后退、转头、身体失衡、手指收紧 |
| 瑕疵反馈 | 人物和世界是否过度完美？ | 皮肤纹理、胶片颗粒、泥水飞溅、风吹衣服 |

## 提示词写法

`subject + scene + main action + subjective/following camera + environmental interference + micro action + body reaction + skin/environment physical details`

## 常见失败

- 只写 8K、超写实、大师级，没有写任何可见现实线索。
- 所有维度都加一点，导致 8 秒画面过载。
- 把真实感理解成越脏越好，主体反而不可读。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template|真实感提示词堆栈模板]]
- [[20_domain_models/cinematography/camera_movement/subjective_follow_camera|主观跟随镜头增强代入感]]
- [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]]

## 来源

- Xuan酱《5大技巧，让你的AI视频更真实！》
- 艾伦的AI知识库《拒绝AI塑料感！瑕疵才是电影感的王道》
- 赛博AI关注《AI人物太假？三大提示词，让你AI视频更真实》
