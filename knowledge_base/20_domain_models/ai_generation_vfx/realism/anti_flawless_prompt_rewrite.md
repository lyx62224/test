---
title: "反完美提示词改写"
description: "把 flawless、clean render、ultra smooth 这类完美词替换为可见摄影瑕疵和物理痕迹。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "提示词"
  - "反完美"
  - "真实感"
  - "去AI味"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_698cabe7_ai-video-realism-5-tips.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection"
  - "20_domain_models/ai_generation_vfx/realism/physical_feedback_realism"
  - "20_domain_models/cinematography/lens_texture/optical_imperfection_layer"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check"
  - "20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic"
created_at: "2026-05-22"
updated_at: "2026-05-22"
---

# 反完美提示词改写

## 定义

反完美提示词改写，是把模型容易理解成磨皮、洁净、过锐的抽象画质词，替换为真实摄影中能看见的不完美。

## 要减少的词

- `perfect skin`
- `ultra smooth`
- `flawless`
- `clean render`
- 只堆 `8K`、`ultra realistic`、`masterpiece`

## 更稳的替换

| 目标 | 英文关键词 | 中文写法 |
| --- | --- | --- |
| 打破磨皮感 | `film grain`, `subtle noise` | 胶片颗粒、轻微噪点 |
| 像人拍的 | `handheld camera`, `subtle camera shake` | 手持镜头、轻微自然抖动 |
| 老镜头质感 | `vintage lens`, `optical imperfections` | 复古老镜头、光学缺陷 |
| 边缘色散 | `chromatic aberration`, `red and cyan fringing` | 边缘色散、红青重影 |
| 广角真实感 | `wide-angle edge distortion` | 广角边缘拉伸畸变 |

## 提示词写法

`cinematic photorealistic film still with organic grain, not a clean render, subtle handheld camera shake, mild chromatic aberration, visible skin texture`

## 常见失败

- 加了颗粒但光线仍然像无影棚渲染。
- 缺陷强到遮住主体和情绪。
- 每个镜头都套同一组缺陷，变成滤镜味。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]]
- [[20_domain_models/ai_generation_vfx/realism/physical_feedback_realism|物理反馈真实感]]
- [[20_domain_models/cinematography/lens_texture/optical_imperfection_layer|光学缺陷层]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]]
- [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]]

## 来源

- 艾伦的AI知识库《拒绝AI塑料感！瑕疵才是电影感的王道》
- Xuan酱《5大技巧，让你的AI视频更真实！》
