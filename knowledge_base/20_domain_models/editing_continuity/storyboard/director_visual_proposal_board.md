---
title: "导演视觉方案板"
description: "把角色、场景、俯视调度、关键帧、光影材质和摄影说明整合成一张可供视频模型参考的前期视觉方案板。"
domain: "editing_continuity"
subdomain: "storyboard"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "故事板"
  - "视觉方案板"
  - "Seedance"
  - "分镜"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md"
  - "../../../../web/raw/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.md"
related_cards:
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/editing_continuity/storyboard/visual_anchor_frame"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# 导演视觉方案板

## 定义

导演视觉方案板，是一张面向 AI 视频模型的前期视觉参考图，把角色设定、场景概念、空间调度、关键帧、光影材质和摄影说明整合在同一张 16:9 看板里。

## 解决什么问题

解决视频模型只看到单张关键帧或单段 prompt，无法同时理解人物、场景、机位、调度、光影和声音设计的问题。

## 六模块结构

| 模块 | 作用 |
| --- | --- |
| 人物设定 | 固定角色外观、身份、情绪和关键道具 |
| 场景概念 | 固定地点、时间、天气、情绪氛围和空间纵深 |
| 空间结构 / 调度图 | 用俯视图标出人物站位、摄影机、镜头方向、移动路线和道具 |
| 关键帧 | 拆出连续镜头，标注景别、时长、角度、运镜、动作、表情和台词 |
| 光影与材质参考 | 固定光源、肤色、服装、道具、场景材质和色彩板 |
| 摄影与技术说明 | 明确运镜、景深、节奏、剪辑、特效和声音设计 |

## 适用场景

- 需要给 Seedance / 即梦 / 多模态视频模型提供综合视觉参考。
- 需要多人、多场景、多镜头保持统一。
- 需要先把导演意图可视化，再生成视频片段。

## 常见失败

- 做成海报而不是生产方案板，缺少机位和调度信息。
- 文字过密，模型和人都难以读取。
- 关键帧之间人物站位跳变，空间方向不统一。
- 只强调画面美感，缺少声音、剪辑和技术说明。

## 关联知识

- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]
- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix|场景一致性工作流选择矩阵]]

## 来源

- 本地文件《AIGC教学》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_local_aigc_teaching_asset_storyboard_scene_consistency.verified.md`
