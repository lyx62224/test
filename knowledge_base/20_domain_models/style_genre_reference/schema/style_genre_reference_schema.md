---
title: "风格类型参考 Schema：类型片规则、导演参考、材质边界"
description: "把风格参考拆成类型规则、镜头语法、美术边界和不可混用元素，避免风格词堆叠。"
domain: "style_genre_reference"
subdomain: "schema"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "Schema"
  - "类型片"
  - "风格参考"
  - "导演参考"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1X25v6ZETb_pixar-style-ai-feel-removal.verified.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69218639_cinematic-storyboard-7-methods.verified.md"
related_cards:
  - "20_domain_models/cinematography/schema/cinematography_prompt_schema"
  - "20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema"
  - "20_domain_models/scene_space/schema/scene_space_prompt_schema"
  - "20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema"
  - "20_domain_models/style_genre_reference/animation/three_d_render_two_d_animation_aesthetic"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 风格类型参考 Schema：类型片规则、导演参考、材质边界

## 用途

风格类型参考 Schema 用来把“像某种电影/动画/广告”拆成可执行规则，避免只堆导演名、平台热词或审美标签。

## 必填字段

- `genre_rule`：恐怖、广告、古典、动画、纪录片等类型的核心观看规则。
- `visual_grammar`：常用景别、机位、运镜、剪辑节奏和构图偏好。
- `production_texture`：材质、颗粒、色彩、镜头缺陷、动画概括度。
- `performance_mode`：写实、夸张、克制、舞台化、漫画化或纪录片式。
- `reference_boundary`：参考什么，不参考什么，哪些元素不能混进来。
- `anti_generic_terms`：需要替换掉的空泛风格词。

## 生成前检查

- 风格参考是否被拆成镜头、光影、表演和材质规则。
- 是否明确禁止不属于该类型的元素。
- 风格是否服务故事目标，而不是单纯换皮。

## 关联知识

- [[20_domain_models/cinematography/schema/cinematography_prompt_schema|摄影镜头 Schema：景别、机位、焦段、构图、运镜目的]]
- [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]]
- [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]]
- [[20_domain_models/story_dramaturgy/schema/story_dramaturgy_prompt_schema|故事戏剧 Schema：目标、冲突、信息释放、情绪转折]]
- [[20_domain_models/style_genre_reference/animation/three_d_render_two_d_animation_aesthetic|三维技术承载二维动画审美]]
