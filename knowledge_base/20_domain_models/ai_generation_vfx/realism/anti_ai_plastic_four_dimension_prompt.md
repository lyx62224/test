---
title: "去 AI 假人感四维提示词"
description: "把 AI 视频的僵硬、塑料、数码感拆成动作、光影、皮肤纹理和美学统一四个可控维度，用摄影语义替代笼统画面描述。"
domain: "ai_generation_vfx"
subdomain: "realism"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "去AI味"
  - "真实感"
  - "提示词结构"
  - "AI视频"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/森林系清晰-学院风古典-极薄柔光的三层叠加"
  - "20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template"
  - "20_domain_models/ai_generation_vfx/realism/skin_texture_device_parameter_prompt"
  - "20_domain_models/character_performance/performance/动作目的感-行走中的定格瞬间"
  - "20_domain_models/lighting_color/light_direction/大光比模拟自然光-发丝与轮廓高光"
related_domains:
  - "character_performance"
  - "cinematography"
  - "lighting_color"
  - "style_genre_reference"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 去 AI 假人感四维提示词

## 定义

去 AI 假人感四维提示词，是把“看起来真实”拆成四个可见生成约束：动作要有目的，光影要通透，皮肤要有纹理，美学要统一。它不是单纯增加“真实、电影感、高清”等强度词，而是用摄影和商业人像语言描述成像机制。

## 四维结构

1. 动作目的感：不要只写“走路、跑步”，改成“行走中的定格瞬间”，让姿态像被摄影师抓拍到的时间切片。
2. 光影通透感：不要只写“阳光”，写清自然光从侧上方进入、发丝和轮廓出现高光、眼部保留细节、暗部不死黑。
3. 皮肤真实纹理：不要让人物过度磨皮，加入 8K 超写实、100MP、哈苏一亿像素拍摄、毛孔、绒毛、皮肤纹理等微观线索。
4. 美学格调统一：把森林系清晰、学院风古典、极薄柔光分层使用，既保留清晰度，也消除数码锐边和日历风。

## 适用场景

- 人物像假人，姿态僵硬，没有被拍摄到的瞬间感。
- 画面光线平、暗部死黑、边缘像抠图。
- 脸部过度光滑，缺少毛孔、绒毛和肤色细节。
- 风格词互相打架，导致画面既不真实也不统一。

## 提示词写法

`行走中的定格瞬间，侧上方大光比自然光，发丝边缘高光和面部轮廓亮边，眼部保留细节、暗部不死黑，8K 超写实，100MP，哈苏一亿像素拍摄，真实毛孔、皮肤纹理和细微绒毛清晰可见，森林系清晰，学院风古典，叠加极薄柔光。`

## 常见失败

- 只堆“电影感、真实感、高清”，没有落到动作、光源、皮肤和风格层。
- 用过厚柔光掩盖皮肤细节，画面变成朦胧滤镜感。
- 只补皮肤纹理，不修正动作和光影，人物仍像静态假人。
- 把器材参数当万能词，忽略主体姿态和场景光源的逻辑。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/森林系清晰-学院风古典-极薄柔光的三层叠加|森林系清晰+学院风古典+极薄柔光的三层叠加]]
- [[20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template|真实感提示词堆栈模板]]
- [[20_domain_models/ai_generation_vfx/realism/skin_texture_device_parameter_prompt|设备参数触发皮肤微纹理]]
- [[20_domain_models/character_performance/performance/动作目的感-行走中的定格瞬间|动作目的感——行走中的定格瞬间]]
- [[20_domain_models/lighting_color/light_direction/大光比模拟自然光-发丝与轮廓高光|大光比模拟自然光——发丝与轮廓高光]]
- [[20_domain_models/character_performance|character_performance]]
- [[20_domain_models/cinematography|cinematography]]
- [[20_domain_models/lighting_color|lighting_color]]
- [[20_domain_models/style_genre_reference|style_genre_reference]]

## 来源

- 上德大象摄影课堂《为什么你的画面虚假？找准根源弱化 AI 特质》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_6a117e46_ai-emotional-tension-techniques.md`
