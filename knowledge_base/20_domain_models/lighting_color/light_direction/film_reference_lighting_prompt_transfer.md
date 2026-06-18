---
title: "电影参考光影提示词转译"
description: "把经典电影中的光影范式转成 AI 可执行的光位、光质、投影和情绪提示词。"
domain: "lighting_color"
subdomain: "light_direction"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "电影参考"
  - "提示词"
  - "布光"
  - "风格迁移"
source_refs:
  - "../../../10_verified_sources/records/2026-05-27_xiaohongshu_697a0654_cinematic-lighting-six-patterns.verified.md"
  - "../../../../web/raw/2026-05-27_xiaohongshu_697a0654_cinematic-lighting-six-patterns.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/提示词工程-电影术语嵌入-cinematic-prompt-engineering"
  - "20_domain_models/lighting_color/light_direction/cinematic_lighting_six_pattern_matrix"
  - "20_domain_models/lighting_color/light_direction/hard_shadow_noir_projection"
  - "20_domain_models/lighting_color/light_formula/rembrandt_chiaroscuro_formula"
  - "20_domain_models/lighting_color/light_formula/venetian_blind_hard_light_formula"
created_at: "2026-05-27"
updated_at: "2026-05-27"
---

# 电影参考光影提示词转译

## 定义

电影参考光影提示词转译，是先识别经典电影镜头中的光影结构，再把它拆成 AI 能执行的提示词模块。

## 为什么有效

直接写“像电影一样”太空泛。把电影参考拆成光源方向、明暗比例、投影形态、空气介质和人物心理，模型更容易稳定复现。

## 转译步骤

1. 选电影参考：例如《教父》《现代启示录》《卡萨布兰卡》《银翼杀手》《第三人》。
2. 识别光型：顶光、侧光、逆光、伦勃朗光、百叶窗体积光、硬光阴影。
3. 写光源方向：头顶、侧面、背后、单侧 45 度、窗外斜射。
4. 写光质和投影：硬光、柔光、三角形光斑、条纹光、长投影、刀切般边缘。
5. 写叙事作用：权力压迫、精神撕裂、神秘剪影、人物深度、压抑空气感。

## 提示词模板

`参考[电影/类型]的[光型]，光源从[方向]打入，形成[投影/明暗形态]，人物处于[情绪/身份状态]，场景中有[烟雾/蒸汽/尘埃/百叶窗]，整体氛围[压抑/神秘/神圣/危险]。`

## 常见失败

- 只引用片名，没有描述可见光影结构。
- 同时混用多个电影参考，光影风格互相冲突。
- 写了光型但没写情绪作用，画面好看但没有叙事。
- 没有介质，导致百叶窗光、体积光和丁达尔效果不成立。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/提示词工程-电影术语嵌入-cinematic-prompt-engineering|提示词工程：电影术语嵌入（Cinematic Prompt Engineering）]]
- [[20_domain_models/lighting_color/light_direction/cinematic_lighting_six_pattern_matrix|影视布光六型矩阵]]
- [[20_domain_models/lighting_color/light_direction/hard_shadow_noir_projection|硬光长影黑色电影投射]]
- [[20_domain_models/lighting_color/light_formula/rembrandt_chiaroscuro_formula|伦勃朗明暗法肖像公式]]
- [[20_domain_models/lighting_color/light_formula/venetian_blind_hard_light_formula|百叶窗硬光条纹公式]]

## 来源

- 小红书《让AI更有电影感秘诀！6大影视布光速藏》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-27_xiaohongshu_697a0654_cinematic-lighting-six-patterns.verified.md`
- raw source: `web/raw/2026-05-27_xiaohongshu_697a0654_cinematic-lighting-six-patterns.md`
