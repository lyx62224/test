---
title: "可灵智能分镜提示词拆解"
description: "在视频 3.0 生成前开启智能分镜，让包含角色状态、情绪递进和镜头光影的提示词被拆成视频片段。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "workflow"
status: "verified"
confidence: "medium"
tags:
  - "可灵"
  - "智能分镜"
  - "AI短剧"
  - "视频生成"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/ai_actor_imperfection_layer"
  - "20_domain_models/character_performance/performance/subtle_emotion_body_part_binding"
  - "20_domain_models/cinematography/shot_size/multi_shot_coverage"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 可灵智能分镜提示词拆解

## 定义

可灵智能分镜提示词拆解是在视频生成前开启智能分镜，让模型根据一段完整提示词自动拆分镜头或片段，并生成带情绪递进的视频结果。

## 解决什么问题

解决 AI 视频只让人物“动一下”，但缺少分镜拆解、情绪推进和镜头组织的问题。

## 前置条件

提示词不能只写结果词，需要已经包含三类信息：

- 角色质感：人物身份、妆造、皮肤和真实瑕疵。
- 表演状态：具体情绪阶段和身体部位反应。
- 镜头光影：景别、人物占位、背景虚化、光位和前景深。

## 操作流程

1. 先生成或选定一张高质量人物参考图，确保角色质感成立。
2. 写入完整表演提示词，让情绪具象到身体反应。
3. 选择视频 3.0 模型并开启智能分镜。
4. 让工具把提示词拆解成对应视频片段，再检查情绪是否递进、镜头是否服务表演。

## 常见失败

- 在提示词过短时开启智能分镜，工具只能按空泛情绪拆镜，结果不可控。
- 角色真实感、表演和镜头语言没有写在同一段，拆解后片段之间风格漂移。
- 只相信智能分镜自动补全，缺少人工指定的情绪阶段和视觉锚点。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/ai_actor_imperfection_layer|AI演员不完美质感层]]
- [[20_domain_models/character_performance/performance/subtle_emotion_body_part_binding|细腻情绪身体部位绑定]]
- [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow|三步分镜生成工作流]]

## 来源

- 里加一《AI短剧演员真实感提示词》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a15702e_ai-short-drama-actor-prompt.md`
