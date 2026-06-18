---
title: "人物真实感三类提示词排查"
description: "用光源词、面部细节词和前景遮挡词快速排查 AI 人物假感来源。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "medium"
tags:
  - "真实感"
  - "提示词"
  - "人物"
  - "排查"
source_refs:
  - "../../../10_verified_sources/records/2026-04-09_xiaohongshu_1775722348778.verified.md"
  - "../../../../web/raw/2026-04-09_xiaohongshu_1775722348778.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
  - "20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism"
  - "20_domain_models/lighting_color/light_direction/skin_specular_realism"
  - "20_domain_models/scene_space/environment_foreground_interference"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 人物真实感三类提示词排查

## 定义

人物真实感三类提示词排查，是先从光源、面部细节、前景遮挡三个最容易补强的层面修正人物假感。

## 解决什么问题

解决人物纹理像假皮、受光太平、画面过度干净、主体与环境分离的问题。

## 操作步骤

- 加光源词：说明自然光、侧光、逆光、窗光或环境光来源。
- 加面部细节词：说明毛孔、纹理、红润、疲惫痕迹等可见细节。
- 加前景遮挡词：让人物处在真实空间层次中。

## 提示词写法

`natural side light, visible skin texture, pores, foreground obstruction, glass reflection`, `侧光照亮人物半边脸，皮肤保留细小毛孔，镜头前有玻璃反光轻微遮挡`。

## 常见失败

- 只加模型名或画质词，不处理光、脸、空间。
- 面部细节写成过度瑕疵。
- 前景遮挡随机盖住人物。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template|真实感提示词堆栈模板]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]
- [[20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism|方向硬光压掉 AI 柔光感]]
- [[20_domain_models/lighting_color/light_direction/skin_specular_realism|皮肤非均匀高光真实感]]
- [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]]

## 来源

- 赛博AI关注《AI人物太假？三大提示词，让你AI视频更真实》
- verified source: `knowledge_base/10_verified_sources/records/2026-04-09_xiaohongshu_1775722348778.verified.md`
- raw source: `web/raw/2026-04-09_xiaohongshu_1775722348778.md`
