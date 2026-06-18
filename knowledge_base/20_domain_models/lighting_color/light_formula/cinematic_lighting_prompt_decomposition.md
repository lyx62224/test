---
title: "电影感布光提示词拆解"
description: "不要只写 cinematic lighting，而要拆成光源方向、明暗结构、边缘光、空气介质、受光对象和叙事含义。"
domain: "lighting_color"
subdomain: "light_formula"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "提示词"
  - "电影感布光"
  - "光影公式"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_6a0ec460_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_6a0ec460_ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/情绪-光影映射公式"
  - "20_domain_models/lighting_color/light_direction/directional_split_light_emotional_order"
  - "20_domain_models/lighting_color/light_direction/film_reference_lighting_prompt_transfer"
  - "20_domain_models/lighting_color/light_direction/symbolic_chiaroscuro_storytelling"
  - "20_domain_models/lighting_color/light_direction/volumetric_tyndall_scale"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 电影感布光提示词拆解

## 定义

电影感布光提示词拆解，是把“cinematic lighting”拆成可执行的光影结构，而不是依赖一个抽象形容词。

## 拆解维度

- 光源方向：从右后上方、窗外斜射、顶光、侧逆光等。
- 明暗结构：强明暗对比、半张脸入暗、空间左右分区。
- 边缘高光：肩膀、耳朵、侧脸、道具边缘被光勾出。
- 空气介质：尘埃、烟雾、雾气、微粒形成体积光。
- 受光对象：人物、背景符号、关键道具、空间焦点。
- 叙事含义：光代表什么，暗部隐藏什么，人物为什么不被完全照亮。

## 提示词模板

```text
[光源方向] + [明暗结构] + [边缘高光] + [空气介质/体积光] + [被照亮的象征物] + [人物受光状态] + [情绪/主题含义]
```

示例：

```text
upper rear right key light, strong split chiaroscuro, thin rim light on the judge's shoulder and ear, visible dust particles forming volumetric light beams, the statue of justice and judge's desk are illuminated while the judge remains half-hidden in shadow, suggesting moral ambiguity and the heavy burden of judgment
```

## 常见失败

- 只写“有电影级质感”，没有写光从哪里来。
- 只写“自然流畅”，没有写明暗比例和空间分割。
- 写了体积光但没有尘埃、烟雾或空气介质。
- 写了法庭、雕像等符号，但没有说明它们为什么被照亮。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/情绪-光影映射公式|情绪-光影映射公式]]
- [[20_domain_models/lighting_color/light_direction/directional_split_light_emotional_order|方向性分割光建立明暗秩序]]
- [[20_domain_models/lighting_color/light_direction/film_reference_lighting_prompt_transfer|电影参考光影提示词转译]]
- [[20_domain_models/lighting_color/light_direction/symbolic_chiaroscuro_storytelling|象征性明暗叙事]]
- [[20_domain_models/lighting_color/light_direction/volumetric_tyndall_scale|丁达尔光强化空间尺度]]

## 来源

- 小红书《电影感布光没有电影感？我来手把手带练了！》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_6a0ec460_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_6a0ec460_ai-emotional-tension-techniques.md`
