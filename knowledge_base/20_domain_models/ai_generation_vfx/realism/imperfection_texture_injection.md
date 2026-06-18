---
title: "瑕疵纹理注入"
description: "主动加入皮肤纹理、肤色不均、雀斑、毛孔和胶片颗粒，把 AI 的数字完美拉回真实摄影。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "真实感"
  - "去AI感"
  - "皮肤纹理"
  - "反完美"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.md"
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_69cd0e06_ai-video-imperfections.md"
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_evil-fix-break-ai-feel.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite"
  - "20_domain_models/ai_generation_vfx/realism/physiological_noise_texture"
  - "20_domain_models/cinematography/lens_texture/optical_imperfection_layer"
  - "20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism"
  - "20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism"
unresolved_related_cards:
  - "false_detail_density"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 瑕疵纹理注入

## 定义

瑕疵纹理注入是用可控的不完美细节打破 AI 默认的光滑、均匀、无瑕表面。

## 解决什么生成问题

解决人物皮肤太平、太干净、太像数字假人或过度磨皮的问题。

## 操作步骤

- 减少“完美无瑕皮肤”“大师杰作”等空泛美化词。
- 加入 skin texture、visible pores、uneven skin tone、freckles、subtle film grain 等真实纹理。
- 控制瑕疵强度，让它服务真实感，而不是把人物做脏。

## 常见失败

- 瑕疵过重，人物变脏或病态。
- 只加颗粒，不处理皮肤和光线的平滑问题。
- 把瑕疵当负面词堆砌，没有正向描述可见细节。

## 适用边界

适合写实人物、商业摄影、AI 视频关键帧；不适合本身需要洁净二次元或高度广告精修的画面。

## 关联知识

- [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]]
- [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]]
- [[20_domain_models/cinematography/lens_texture/optical_imperfection_layer|光学缺陷层]]
- [[20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism|广角边缘畸变真实感]]
- [[20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism|方向硬光压掉 AI 柔光感]]

## 来源

- 大象学长_《AI图一眼假？因为太完美了！三个方法破除AI感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1QYkLBPEt2_ai-image-too-perfect-three-fixes.md`
