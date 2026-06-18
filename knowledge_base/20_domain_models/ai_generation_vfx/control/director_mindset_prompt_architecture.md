---
title: "导演思维提示词架构"
description: "把 AI 当作摄影机执行者，按物理环境、表演调度、技术参数三层写提示词，而不是堆抽象指令。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "method"
status: "verified"
confidence: "high"
tags:
  - "导演思维"
  - "提示词结构"
  - "表演调度"
  - "真实感"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.verified.md"
  - "../../../../web/raw/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/director_style_camera_prompt_stack"
  - "20_domain_models/ai_generation_vfx/control/photographic_mechanism_prompt_translation"
  - "20_domain_models/ai_generation_vfx/realism/physical_imperfection_grain_realism"
  - "20_domain_models/character_performance/performance/emotion_process_micro_expression_prompting"
  - "20_domain_models/scene_space/environment/dynamic_environment_interference_system"
related_domains:
  - "character_performance"
  - "cinematography"
  - "scene_space"
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# 导演思维提示词架构

## 定义

导演思维提示词架构，是把 AI 视为执行摄影机，而不是替你思考的创作者。提示词要像导演给演员和摄影组讲戏：先定物理环境，再定表演调度，最后补技术参数。

## 三层结构

1. 物理环境条件：自然光、风、空间材质、空气颗粒、前景遮挡。
2. 表演调度：动作时序、视线方向、情绪转折、微表情流转。
3. 技术参数：胶片颗粒、镜头焦段、轻微失焦、色散、景深。

## 提示词写法

```text
阴天窗边自然光，微风吹动她的发丝和衣角；她先低头沉思，随后慢慢抬头，眼神聚焦镜头，嘴角轻微上扬但没有完全笑开；画面带轻微胶片颗粒、自然漏光和浅景深。
```

## 常见失败

- 像程序员下命令，只写“开心、真实、电影感”。
- 技术参数压过表演过程，人物仍然空洞。
- 没有物理环境，角色像浮在背景前。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/director_style_camera_prompt_stack|导演风格运镜提示词栈]]
- [[20_domain_models/ai_generation_vfx/control/photographic_mechanism_prompt_translation|摄影机制提示词转译]]
- [[20_domain_models/ai_generation_vfx/realism/physical_imperfection_grain_realism|物理瑕疵颗粒真实感]]
- [[20_domain_models/character_performance/performance/emotion_process_micro_expression_prompting|情绪过程化微表情提示]]
- [[20_domain_models/scene_space/environment/dynamic_environment_interference_system|动态环境干扰系统]]
- [[20_domain_models/character_performance|character_performance]]
- [[20_domain_models/cinematography|cinematography]]
- [[20_domain_models/scene_space|scene_space]]

## 来源

- 设计师言炎《AIGC教程｜这3招给AI注入灵魂，真实到可怕》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.verified.md`
- raw source: `web/raw/2026-05-29_xiaohongshu_unknown__ai-character-micro-expression-prompts.md`
