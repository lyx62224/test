# Domain Knowledge Cards

`20_domain_models/` 是 Obsidian 里真正长期使用的知识层。这里不保存原始资料全文，只保存从 verified source 拆出来的原子知识卡。

## 核心原则

1. 一张 md 只讲一个知识点。
2. 所有 md 使用统一 frontmatter，保证 Obsidian 和后续程序都能稳定读取。
3. 不同领域使用不同正文结构，保证知识读起来符合该领域的思考方式。
4. 每张卡必须能追溯到 `10_verified_sources` 或 `web/raw`。
5. 对不确定内容不强行写死，用 `confidence` 和 `status` 标记。

## 统一 Frontmatter

所有领域知识卡都必须包含这些字段：

```yaml
---
title: ""
description: ""
domain: ""
subdomain: ""
type: ""
status: draft
confidence: low
tags: []
source_refs: []
related_cards: []
created_at: "2026-05-20"
updated_at: "2026-05-20"
---
```

### 字段说明

- `title`: Obsidian 显示标题，使用中文知识名。
- `description`: 一句话说明这张卡解决什么问题。
- `domain`: 必须是 `20_domain_models/` 下的目录名。
- `subdomain`: 领域内二级分类，比如 `composition`、`camera_position`、`light_direction`。
- `type`: 知识类型，建议使用 `concept`、`technique`、`principle`、`checklist`、`case_pattern`、`failure_pattern`。
- `status`: `draft`、`verified`、`needs_review`、`deprecated`。
- `confidence`: `low`、`medium`、`high`。
- `tags`: Obsidian 标签，写中文短词。
- `source_refs`: 来源文件或验证记录。
- `related_cards`: 关联知识卡。

## 领域目录

- `story_dramaturgy`: 故事、主题、结构、场次、Beat、对白、信息释放。
- `character_performance`: 角色、关系、表演、微表情、身体状态、动作意图。
- `world_context`: 世界观、时代、社会规则、职业、阶层、文化语境。
- `scene_space`: 场景、空间、动线、空间压迫、遮挡、环境逻辑。
- `production_design`: 美术、置景、陈设、环境质感、视觉符号、生活痕迹。
- `props_costume_makeup_hair`: 道具、服装、化妆、发型、饰品、状态连续性。
- `cinematography`: 景别、镜头、焦段、构图、机位、景深、对焦、曝光。
- `lighting_color`: 光影、光源、光比、阴影、色温、色彩、调色。
- `blocking_staging_action`: 调度、场面调度、动作设计、身体重心、接触关系。
- `editing_continuity`: 剪辑、镜头链、轴线、视线、动作切点、连续性。
- `sound_music`: 声音、音乐、音效、环境声、声画关系。
- `style_genre_reference`: 类型片、风格、导演参考、广告类型、参考片拆解。
- `ai_generation_vfx`: 图片生成、视频生成、首尾帧、模型适配、Prompt、VFX。
- `delivery_evaluation_learning`: 交付目标、平台、诊断、修复、Outcome、经验沉淀。

## 命名规则

文件名使用英文 slug，便于跨系统处理：

```text
cinematography/composition/rule_of_thirds.md
lighting_color/light_direction/backlight.md
ai_generation_vfx/prompt_pattern/foreground_occlusion_prompt.md
```

正文标题使用中文：

```md
# 三分法构图
```

