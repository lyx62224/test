---
title: "体积光与烟雾氛围（Volumetric Lighting with Haze）"
description: "在光束路径中引入烟雾或尘埃粒子，使不可见光变为可见的'实体'，强化空间深度与神秘氛围。AI生成需叠加大气散射（atmospheric scattering）参数。"
domain: "lighting_color"
subdomain: "light_direction"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "光影"
  - "光源"
  - "情绪张力"
  - "光影布光技巧"
  - "体积光与烟雾氛围（Volumetric Lighting with Haze）"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/cinematography/camera_movement/低角度仰拍摇臂-low-angle-crane-shot"
  - "20_domain_models/lighting_color/light_direction/伦勃朗布光-rembrandt-lighting"
  - "20_domain_models/lighting_color/light_direction/动态光源变化法"
  - "20_domain_models/lighting_color/light_direction/多光源叠加法"
  - "20_domain_models/lighting_color/light_direction/百叶窗投影光影-venetian-blind-lighting"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 体积光与烟雾氛围（Volumetric Lighting with Haze）

## 定义

在光束路径中引入烟雾或尘埃粒子，使不可见光变为可见的'实体'，强化空间深度与神秘氛围。AI生成需叠加大气散射（atmospheric scattering）参数。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 光束边缘柔和雾化、粒子可见性、光路空间纵深感、明暗交界处空气透视

## 示例

- 0:00:00侦探吸烟场景——烟雾缠绕光束形成发光体积
- 0:00:10办公室单束硬光——光路在烟雾中呈现锥形扩散

## 提示词写法

`在光束路径中引入烟雾或尘埃粒子，使不可见光变为可见的'实体'，强化空间深度与神秘氛围。AI生成需叠加大气散射（atmospheric scattering）参数。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 关联知识

- [[20_domain_models/cinematography/camera_movement/低角度仰拍摇臂-low-angle-crane-shot|低角度仰拍摇臂（Low-angle Crane Shot）]]
- [[20_domain_models/lighting_color/light_direction/伦勃朗布光-rembrandt-lighting|伦勃朗布光（Rembrandt Lighting）]]
- [[20_domain_models/lighting_color/light_direction/动态光源变化法|动态光源变化法]]
- [[20_domain_models/lighting_color/light_direction/多光源叠加法|多光源叠加法]]
- [[20_domain_models/lighting_color/light_direction/百叶窗投影光影-venetian-blind-lighting|百叶窗投影光影（Venetian Blind Lighting）]]

## 来源

- unknown《用AI复刻电影光影，真的太有戏剧性了！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_unknown__ai-emotional-tension-techniques.md`
