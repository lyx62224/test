---
title: "视频生成 API 执行边界"
description: "当 Agent Skill 可以调用视频生成 API 时，在提交任务前检查密钥、素材、参数和可追溯性。"
domain: "delivery_evaluation_learning"
subdomain: "monitoring"
type: "checklist"
status: "verified"
confidence: "medium"
tags:
  - "API"
  - "Seedance"
  - "安全边界"
  - "任务提交"
source_refs:
  - "../../../10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md"
  - "../../../../web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md"
related_cards:
  - "20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping"
  - "20_domain_models/ai_generation_vfx/tools/agent_video_director_skill"
  - "20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting"
  - "20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring"
  - "20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack"
created_at: "2026-05-26"
updated_at: "2026-05-26"
---

# 视频生成 API 执行边界

## 定义

视频生成 API 执行边界，是 Agent 从“写提示词”进入“调用脚本或接口生成视频”前必须检查的一组安全和交付条件，尤其适用于 Seedance / 火山 Ark / 即梦类工作流。

## 解决什么问题

解决 Agent 自动执行时的风险：误用 API key、上传敏感素材、模型参数不匹配、素材顺序错误、任务不可追溯、费用失控。

## 适用场景

- Skill 内置 `seedance.py`、HTTP 请求、SDK 或其他生成脚本。
- 需要把本地图片、视频、音频上传给第三方模型。
- 批量生成分镜或广告素材。
- 多人协作时需要复盘某条视频由什么 prompt 和素材生成。

## 检查清单

- 密钥：确认 `ARK_API_KEY` 或同类密钥只来自环境变量，不写入知识库、prompt 或日志。
- 素材：确认上传文件无隐私、人脸授权、商业机密或不可外传内容。
- 顺序：确认 `@image1`、`@video1`、`@audio1` 的顺序和 prompt 中引用一致。
- 参数：确认模型、时长、比例、分辨率、首尾帧模式、是否带音频参考。
- 成本：批量任务前先小样本测试，避免一次性提交大量失败请求。
- 追溯：保存 prompt、素材角色说明、模型参数、任务 ID 和结果链接。
- 失败处理：记录失败原因，区分提示词冲突、素材不合规、接口错误和模型能力边界。

## 常见误区

- 把生成脚本当成本地工具，忽略它会上传素材到外部服务。
- prompt 中引用的素材编号和实际上传顺序不一致。
- 只保存成片，不保存任务参数，后续无法复现。
- 失败后立刻堆叠更多风格词，没有先检查参数和素材边界。

## 关联知识

- [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]]
- [[20_domain_models/ai_generation_vfx/tools/agent_video_director_skill|Agent 视频导演 Skill]]
- [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]]
- [[20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring|模型版本端点监控：用 GitHub Action 发现官方文档变化]]
- [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]]

## 来源

- verified source: `knowledge_base/10_verified_sources/records/2026-05-26_x_seedance2_skill_agent_video_director.verified.md`
- raw source: `web/raw/2026-05-26_x_seedance2_skill_agent_video_director.md`
