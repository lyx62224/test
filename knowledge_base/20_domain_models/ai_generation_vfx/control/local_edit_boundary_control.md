---
title: "局部编辑边界控制"
description: "用框选区域和明确编辑指令限制修改范围，避免改一处崩全图。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "局部编辑"
  - "边界控制"
  - "图像编辑"
  - "工作流"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067451955.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067451955.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067471837.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067471837.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776070580125.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776070580125.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition"
  - "20_domain_models/ai_generation_vfx/control/face_bone_skin_prompt_control"
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
  - "20_domain_models/lighting_color/color/palette_ratio_control"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 局部编辑边界控制

## 定义

局部编辑边界控制，是先框选需要修改的区域，再用指令只对框内物体执行消除、替换、移动或尺寸变化。

## 解决什么问题

解决 AI 修图中改背景影响主体、改嘴角重建整张脸、替换物体导致全图风格漂移的问题。

## 操作步骤

- 上传底稿后先确认需要保留的主体和环境。
- 框选 1-2 个需要修改的区域。
- 指令中同时写“修改什么”和“框外保持不变”。
- 多区域编辑时分别说明框选 1、框选 2 的不同目标。

## 常见失败

- 框选范围太大，模型重绘过多。
- 只写替换目标，没有写框外保持。
- 多区域指令没有编号，模型混淆替换对象。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]]
- [[20_domain_models/ai_generation_vfx/control/face_bone_skin_prompt_control|骨相与皮相分层控制人脸]]
- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]
- [[20_domain_models/lighting_color/color/palette_ratio_control|调色盘比例控制]]

## 来源

- 甲子光年《比画质更重要的，是控制力：看懂阿里 Wan2.7-Image》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067451955.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067451955.md`
