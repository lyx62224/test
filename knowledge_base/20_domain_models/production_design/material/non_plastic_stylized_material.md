---
title: "非塑料化风格材质"
description: "动画风格中控制高光和表面反应，避免角色变成过度光滑的玩具或塑料 CG。"
domain: "production_design"
subdomain: "material"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "材质"
  - "塑料感"
  - "动画风格"
  - "高光控制"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_bilibili_BV1X25v6ZETb_pixar-style-ai-feel-removal.verified.md"
  - "../../../../web/raw/2026-05-19_bilibili_BV1X25v6ZETb_pixar-style-ai-feel-removal.md"
related_cards:
  - "20_domain_models/cinematography/animation/cinematic_space_for_animation"
  - "20_domain_models/lighting_color/light_direction/skin_specular_realism"
  - "20_domain_models/production_design/texture/repetitive_texture_pattern_check"
  - "20_domain_models/style_genre_reference/animation/three_d_render_two_d_animation_aesthetic"
  - "20_domain_models/style_genre_reference/schema/style_genre_reference_schema"
created_at: "2026-05-21"
updated_at: "2026-05-21"
---

# 非塑料化风格材质

## 定义

非塑料化风格材质是在动画角色上保留设计化表面，但避免均匀、过亮、过滑的塑料高光。

## 解决什么问题

解决 AI 动画角色像玩具、像技术演示、像廉价 CG 模型的问题。

## 操作要点

- 控制 specular response，不让高光到处平均发亮。
- 用 painterly texture 或 stylized shading 增加设计化纹理。
- 保留材质差异：皮肤、衣服、头发、环境不能都像同一种塑料。

## 常见失败

- 高光统一覆盖所有材质。
- 表面太平滑，缺少转折和纹理。
- 只靠负面词 anti plastic，没有正向指定材质处理。

## 关联知识

- [[20_domain_models/cinematography/animation/cinematic_space_for_animation|动画画面的电影空间感]]
- [[20_domain_models/lighting_color/light_direction/skin_specular_realism|皮肤非均匀高光真实感]]
- [[20_domain_models/production_design/texture/repetitive_texture_pattern_check|重复纹理与不自然秩序检查]]
- [[20_domain_models/style_genre_reference/animation/three_d_render_two_d_animation_aesthetic|三维技术承载二维动画审美]]
- [[20_domain_models/style_genre_reference/schema/style_genre_reference_schema|风格类型参考 Schema：类型片规则、导演参考、材质边界]]

## 来源

- 何止维《皮克斯风格去除AI感》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-19_bilibili_BV1X25v6ZETb_pixar-style-ai-feel-removal.verified.md`
- raw source: `web/raw/2026-05-19_bilibili_BV1X25v6ZETb_pixar-style-ai-feel-removal.md`
