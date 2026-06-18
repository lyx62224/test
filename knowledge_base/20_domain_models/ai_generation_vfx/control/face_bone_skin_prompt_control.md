---
title: "骨相与皮相分层控制人脸"
description: "把人脸提示词拆成脸型、眼眶、颧骨、下颌和皮肤细节，避免多人同脸和 AI 标准脸。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "人脸控制"
  - "骨相"
  - "皮相"
  - "一致性"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776067451955.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067451955.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067471837.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067471837.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776070580125.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776070580125.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/local_edit_boundary_control"
  - "20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency"
  - "20_domain_models/ai_generation_vfx/realism/physiological_noise_texture"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check"
  - "20_domain_models/lighting_color/color/palette_ratio_control"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 骨相与皮相分层控制人脸

## 定义

骨相与皮相分层控制，是把人脸从“美女/帅哥/真实人像”拆成骨骼结构和表层皮肤两个层级分别描述。

## 解决什么问题

解决 AI 生图多人像容易变成同一张平均脸，只靠发型、衣服和年龄变化区分人物的问题。

## 操作步骤

- 骨相：写脸型、下颌线、颧骨、眼眶深度、鼻梁走势。
- 眼部：写丹凤眼、杏仁眼、深眼窝、单眼皮、肿眼泡等差异。
- 皮相：写毛孔、雀斑、肤色不均、轻微瑕疵。
- 多人合影时逐人列出差异，并明确避免“像同一个人换发型”。

## 常见失败

- 只写年龄、性别和服装，脸仍然趋同。
- 只写负面词“不要网红脸”，没有正向结构描述。
- 人脸特征过多互相冲突，模型执行不稳定。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/local_edit_boundary_control|局部编辑边界控制]]
- [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]]
- [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]]
- [[20_domain_models/lighting_color/color/palette_ratio_control|调色盘比例控制]]

## 来源

- 甲子光年《比画质更重要的，是控制力：看懂阿里 Wan2.7-Image》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776067451955.verified.md`
- raw source: `web/raw/2026-04-13_web_1776067451955.md`
