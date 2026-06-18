---
title: "方向硬光压掉 AI 柔光感"
description: "用侧光、局部光、方向光或直闪替代全局柔光，让人物和空间重新出现立体阴影。"
domain: "lighting_color"
subdomain: "light_direction"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "光影"
  - "方向光"
  - "硬光"
  - "去AI感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/cinematography/lens_texture/optical_imperfection_layer"
  - "20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism"
  - "20_domain_models/lighting_color/continuity/lighting_inconsistency_check"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 方向硬光压掉 AI 柔光感

## 定义

方向硬光是有明确来源、方向和阴影边界的光线。它能打破 AI 常见的全脸均匀柔光。

## 情绪作用

阴影会让脸部和空间有体积，也会带来压迫、真实、现场感或闪光灯直拍的粗粝感。

## 适用场景

- 人物看起来太平、太亮、太网红柔光。
- 需要真实摄影感或街拍感。
- 需要让画面从“漂亮”变成“可信”。

## 光色设计方法

- 光源位置：侧光、局部顶侧光、直闪都可。
- 光质：可以偏硬，保留阴影边界。
- 光比：不要让脸部所有区域都一样亮。
- 阴影形态：阴影必须和光源方向一致。

## 常见失败

- 只写 hard light，却没有说明光从哪来。
- 阴影太脏，破坏人物可读性。
- 主体和背景像处在不同光环境。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/cinematography/lens_texture/optical_imperfection_layer|光学缺陷层]]
- [[20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism|广角边缘畸变真实感]]
- [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]]

## 来源

- 大象学长_《AI图一眼假？因为太完美了！三个方法破除AI感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.md`
