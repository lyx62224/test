---
title: "预设分镜优先于 Coverage"
description: "关键反转段落要先设计完整视听逻辑，而不是现场拍大量 coverage 后交给剪辑师拼凑。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "principle"
status: "verified"
confidence: "high"
tags:
  - "分镜设计"
  - "coverage"
  - "视听逻辑"
  - "反转"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_69fd7632_ai-realistic-camera-language.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_69fd7632_ai-realistic-camera-language.md"
related_cards:
  - "20_domain_models/cinematography/shot_size/action_driven_shot_scale_tightening"
  - "20_domain_models/editing_continuity/cut_points/action_match_cut"
  - "20_domain_models/editing_continuity/storyboard/relationship_separation_no_two_shot"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 预设分镜优先于 Coverage

## 定义

预设分镜优先于 coverage，是在关键剧情段落开拍或生成前，先确定每个镜头的叙事责任、景别变化、构图关系和剪辑顺序，而不是生成大量素材后再尝试拼出戏剧效果。

## 解决什么问题

解决 AI 视频“素材很多但段落不好看”的问题。关键反转、心理博弈、信息揭示需要完整视听设计，不能只靠后期筛素材。

## 方法

- 先标记段落核心：惊喜、误会、反转、二次反转、权力变化。
- 为每个信息点安排镜头职责：谁被看见、谁不被同框、谁变大或变小。
- 让动作、景别、构图和剪辑共同服务同一个戏剧方向。
- 只生成需要的镜头，不为“保险”生成大量无责任镜头。

## 提示词写法

```text
Preplanned storyboard, not coverage. Each shot must have a clear dramatic function:
1. the husband enters with the scarf, medium shot;
2. he steps forward and the frame tightens;
3. isolated reverse close-ups, no two-shot;
4. the wife sits lower in frame after the reveal;
5. final reaction shot reveals the power reversal.
```

## 常见失败

- 拍了一堆正反打，但没有主次和段落推进。
- 每个镜头都能用，但没有一个镜头承担关键反转。
- 把分镜问题误判成演员、剧本或剪辑问题。

## 关联知识

- [[20_domain_models/cinematography/shot_size/action_driven_shot_scale_tightening|动作推动景别收紧]]
- [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]]
- [[20_domain_models/editing_continuity/storyboard/relationship_separation_no_two_shot|关系隔阂时避免双人镜头]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy|镜头必要性分级]]

## 来源

- 小红书《拍同一个故事，希区柯克分镜为何胜人一筹？》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_69fd7632_ai-realistic-camera-language.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_69fd7632_ai-realistic-camera-language.md`
