---
title: "LibTV节点式工作流"
description: "采用集成化AI短剧制作平台，将角色图、场景图、参考图集中管理于单一画布，避免多软件切换导致的素材版本混乱。核心优势为'一次上传、全局调用'的素材复用机制。"
domain: "ai_generation_vfx"
subdomain: "control"
type: "technique"
status: "verified"
confidence: "high"
tags:
  - "AI视频"
  - "技巧"
  - "技术工具与流程优化"
  - "LibTV节点式工作流"
source_refs:
  - "../../../10_verified_sources/records/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md"
  - "../../../../web/raw/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse"
  - "20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示"
  - "20_domain_models/ai_generation_vfx/control/积分成本压缩策略"
  - "20_domain_models/ai_generation_vfx/control/角色锚定法"
  - "20_domain_models/ai_generation_vfx/control/黄金三层结构提示词"
created_at: "2026-05-28"
updated_at: "2026-05-28"
---

# LibTV节点式工作流

## 定义

采用集成化AI短剧制作平台，将角色图、场景图、参考图集中管理于单一画布，避免多软件切换导致的素材版本混乱。核心优势为'一次上传、全局调用'的素材复用机制。

## 解决什么问题

用于把教程中的具体做法转化为可复用的 AI 视频生成控制点，避免只写抽象目标，却没有给模型可执行的镜头、动作、场景、道具或连续性约束。

## 可见线索

- 深色模式UI的节点式编辑器布局
- 素材缩略图与提示词的编号对应系统
- 生成参数（音色、音调、气息）的颗粒化控制面板

## 示例

- 0:00:30 LibTV启动界面：角色三视图、首帧图生视频、音频生视频四大模块并列
- 0:00:40素材库界面：5张古风人物设定图（文官、武将、老臣）与宫殿场景图统一编号管理
- 0:00:50提示词中直接引用'图1''图5'等素材标签实现精准调用

## 提示词写法

`采用集成化AI短剧制作平台，将角色图、场景图、参考图集中管理于单一画布，避免多软件切换导致的素材版本混乱。核心优势为'一次上传、全局调用'的素材复用机制。`

## 常见失败

- 只写抽象效果词，没有转成可见的镜头、动作、场景、道具或节奏线索。
- 把所有信息堆进一段提示词，缺少时间顺序和主次层级。
- 没有给角色、空间或道具建立连续性锚点，导致多镜头之间形象漂移或逻辑断裂。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/single_canvas_reference_asset_reuse|单画布参考资产复用]]
- [[20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示|对比式分屏/叠化演示]]
- [[20_domain_models/ai_generation_vfx/control/积分成本压缩策略|积分成本压缩策略]]
- [[20_domain_models/ai_generation_vfx/control/角色锚定法|角色锚定法]]
- [[20_domain_models/ai_generation_vfx/control/黄金三层结构提示词|黄金三层结构提示词]]

## 来源

- unknown《同一场景人物位置不跑位技巧！还省积分💰》
- verified source: `knowledge_base/10_verified_sources/records/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.verified.md`
- raw source: `web/raw/2026-05-28_xiaohongshu_unknown__ai-emotional-tension-techniques.md`
