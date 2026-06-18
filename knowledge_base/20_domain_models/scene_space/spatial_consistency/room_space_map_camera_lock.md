---
title: "房间空间地图与摄影机锁定"
description: "先用房间俯视图、四向参考和空镜建立室内空间母版，再锁定摄影机位置和镜头规则，最后加入人物，降低室内多镜头空间漂移。"
domain: "scene_space"
subdomain: "spatial_consistency"
type: "workflow"
status: "verified"
confidence: "high"
tags:
  - "场景一致性"
  - "室内空间"
  - "俯视图"
  - "摄影机锁定"
source_refs:
  - "../../../10_verified_sources/records/2026-05-29_user_image_gpt_image_2_room_space_consistency.verified.md"
  - "../../../../web/raw/2026-05-29_user_image_gpt_image_2_room_space_consistency.md"
related_cards:
  - "20_domain_models/editing_continuity/storyboard/shot_state_lock"
  - "20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor"
  - "20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair"
  - "20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix"
created_at: "2026-05-29"
updated_at: "2026-05-29"
---

# 房间空间地图与摄影机锁定

## 定义

房间空间地图与摄影机锁定，是在生成室内多镜头之前，先让模型建立房间的稳定空间母版：俯视图确定平面布局，四向参考确定背景结构，空镜确定镜头语言，摄影机位置确定观察坐标，最后再加入人物。

## 解决什么问题

解决室内场景中常见的空间漂移：门窗换边、家具重新布局、房间方向反转、第二镜头像另一个房间、人物加入后背景被重新生成。

## 核心原则

- 先建空间，再建镜头，最后加人物。
- 先空房间，再人物戏。
- 摄影机必须有位置、朝向和焦段。
- 门、窗、床、沙发、书桌、地板、墙面是空间锚点，不是装饰描述。
- 每次换镜头时，只改变镜头位置或人物动作，不重新解释房间。

## 空间母版组成

| 层级 | 作用 | 必写信息 |
| --- | --- | --- |
| 俯视图 | 固定平面布局 | 门在哪、窗在哪、家具怎么摆、房间比例 |
| 四向参考 | 固定背景方向 | 朝北、朝南、朝东、朝西分别看到什么 |
| 空镜头 | 固定镜头语言 | 门口空镜、窗边空镜、客厅空镜、床边空镜 |
| 摄影机规则 | 固定观察坐标 | 机位角落、拍摄朝向、焦段、光线、手持/固定 |
| 人物加入 | 保持空间不重建 | 人物在已存在空间中活动，不改变门窗家具 |

## Prompt 写法

```text
先生成空房间，不要出现人物。
房间俯视图：{room_type}，门在{door_position}，窗在{window_position}，{furniture_layout}，房间比例为{aspect_ratio}。
空间锚点必须固定：{locked_anchors}。
```

```text
基于同一个房间空间母版，生成朝{direction}看的空镜参考图。
保持门、窗、床、沙发、书桌、墙面、地板位置不变，只改变观察方向。
```

```text
摄影机位于{camera_position}，使用{lens}，朝{camera_direction}拍摄。
保持房间布局、门窗位置、家具位置和光源方向不变。
人物{character_action}，人物只在已存在空间中活动，不重新设计房间。
```

## 常见失败

- 一开始就把人物放进房间，模型为了服务人物重新生成背景。
- 只写“现代公寓”“温馨卧室”，没有门窗家具坐标。
- 只写人物坐在沙发上，没有写摄影机在房间哪个位置。
- 每个镜头都重新描述房间风格，导致模型把风格当成新空间。
- 四向参考缺失，模型不知道同一房间背面是什么样。

## 适用场景

- 单身公寓、酒店房间、办公室、客厅、卧室、病房、审讯室、餐厅包间。
- 需要同一房间内多镜头对话、走位、空镜、人物入画和视角切换。

## 不适用场景

- 大规模开放外景。
- 空间结构本身需要变化的梦境、幻觉、超现实场景。
- 只需要单张图、不需要连续镜头的静态展示图。

## 关联知识

- [[20_domain_models/editing_continuity/storyboard/shot_state_lock|镜头状态锁]]
- [[20_domain_models/scene_space/environment/scene_nine_grid_camera_anchor|场景九宫格机位锚定]]
- [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]]
- [[20_domain_models/scene_space/spatial_consistency/scene_consistency_workflow_decision_matrix|场景一致性工作流选择矩阵]]
