---
title: "生理噪点稀释平滑算法"
description: "用毛孔、雀斑、黑眼圈、眼袋和不均匀肤色打破 AI 默认磨皮和平均脸。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "真实感"
  - "生理噪点"
  - "皮肤纹理"
  - "去AI感"
source_refs:
  - "../../../10_verified_sources/records/2026-04-13_web_1776064879847.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776064879847.md"
  - "../../../10_verified_sources/records/2026-04-13_web_1776067352301.verified.md"
  - "../../../../web/raw/2026-04-13_web_1776067352301.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume"
  - "20_domain_models/ai_generation_vfx/realism/subsurface_skin_light"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 生理噪点稀释平滑算法

## 定义

生理噪点是人脸上真实存在的不规则细节，例如 T 区毛孔、雀斑、轻微色沉、黑眼圈、眼袋和肤色不均。它们能打破 AI 默认的平滑平均值。

## 解决什么问题

解决提示词越写“高清”“完美”，模型越倾向磨皮和降噪，导致人像看起来干净但假的问题。

## 操作步骤

- 不只写“有毛孔”，要写毛孔出现的位置和强度。
- 选择符合角色年龄、状态、职业和场景的瑕疵。
- 保留轻微不均匀，而不是把瑕疵堆成脏乱。
- 和光源方向、景别一起写，近景才需要更细皮肤信息。

## 常见失败

- 瑕疵无差别铺满全脸。
- 把真实感误解成越脏越好。
- 远景人物仍强行写大量毛孔，造成提示词浪费。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume|皮肤油光镜面反射体积感]]
- [[20_domain_models/ai_generation_vfx/realism/subsurface_skin_light|皮肤次表面散射真实感]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]]

## 来源

- 掘金《重构 AI 人像真实感的 3 个底层变量》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-13_web_1776064879847.verified.md`
- raw source: `web/raw/2026-04-13_web_1776064879847.md`
