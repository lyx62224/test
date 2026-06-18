---
title: "氛围颗粒空气厚度"
description: "用尘埃、水汽、蒸汽、雪花、哈气和反光界面让空气成为可见介质，解决 AI 画面过净、过平、像真空的问题。"
domain: "scene_space"
subdomain: "environment"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "空气感"
  - "氛围颗粒"
  - "环境真实感"
  - "电影感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-19_xiaohongshu_6968ee82_foreground-air-cinematic.verified.md"
  - "../../../../web/raw/2026-05-19_xiaohongshu_6968ee82_foreground-air-cinematic.md"
related_cards:
  - "20_domain_models/cinematography/composition/depth_of_field_spatial_embedding"
  - "20_domain_models/lighting_color/light_formula/cinematic_lighting_prompt_decomposition"
  - "20_domain_models/lighting_color/light_formula/tyndall_volumetric_god_rays_formula"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/environment_foreground_interference"
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# 氛围颗粒空气厚度

## 定义

氛围颗粒空气厚度，是把空气写成可见介质：尘埃、水汽、蒸汽、雪花、哈气、烟雾、玻璃反光等元素在光线中出现，让环境不再像真空。

## 解决什么问题

解决 AI 视频画面过于干净、一尘不染、主体像贴在背景上、空间没有呼吸感的问题。空气介质能让光线、距离和环境温度变得可见。

## 可用元素

| 场景 | 空气介质 |
| --- | --- |
| 室内逆光 | 尘埃、微粒、烟雾、体积光 |
| 雨天街道 | 水汽、雨丝、镜头雨滴、玻璃反光 |
| 早餐铺/厨房 | 翻腾蒸汽、热气、油烟 |
| 雪地 | 飘雪、寒冷哈气、雪雾 |
| 火炉/营地 | 热浪、火气、烟雾 |
| 宇航/头盔视角 | 面罩反光、透光界面、隔层朦胧 |

## Prompt 写法

```text
空气中有 {particles}，在 {light_source} 中可见，形成轻微氛围遮挡和空间厚度。
{particles} 只增强环境真实感，不遮住主体脸部、动作和关键道具。
```

## 强度控制

- 轻度：细微尘埃、薄雾、轻微水汽。
- 中度：明显蒸汽、雨雾、飘雪、哈气。
- 重度：浓烟、大雾、强沙尘；只在恐怖、灾难、战场或强情绪场景使用。

## 常见失败

- 空气颗粒写得太强，主体变脏或画面失焦。
- 只写“氛围感”，没有写具体介质。
- 有体积光但没有尘埃、雾气或水汽支撑。
- 空气介质和场景天气不匹配。

## 关联知识

- [[20_domain_models/cinematography/composition/depth_of_field_spatial_embedding|景深虚化空间嵌入]]
- [[20_domain_models/lighting_color/light_formula/cinematic_lighting_prompt_decomposition|电影感布光提示词拆解]]
- [[20_domain_models/lighting_color/light_formula/tyndall_volumetric_god_rays_formula|丁达尔体积光束公式]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]]
