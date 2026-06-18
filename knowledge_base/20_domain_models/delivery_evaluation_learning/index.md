# delivery_evaluation_learning

交付目标、平台、诊断、修复、Outcome、经验沉淀

## Source Queue

- [[20_domain_models/delivery_evaluation_learning/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/delivery_evaluation_learning/monitoring/model_version_endpoint_monitoring|模型版本端点监控：用 GitHub Action 发现官方文档变化]] | monitoring | technique | verified | 对 GitHub Releases、HuggingFace Model Card、官方 prompt guide 等端点做 SHA-256 巡检，变化后自动开 issue。 |
| [[20_domain_models/delivery_evaluation_learning/monitoring/real_time_multimodal_avatar_interaction_risk|实时多模态数字人交互风险]] | monitoring | concept | needs_review | 当模型同时处理视频、音频、文字和人设语音时，需要把实时性、人格控制、语音自然度和内容可追溯性纳入交付检查。 |
| [[20_domain_models/delivery_evaluation_learning/monitoring/video_generation_api_execution_boundary|视频生成 API 执行边界]] | monitoring | checklist | verified | 当 Agent Skill 可以调用视频生成 API 时，在提交任务前检查密钥、素材、参数和可追溯性。 |
| [[20_domain_models/delivery_evaluation_learning/platform/short_form_prompt_delivery_packaging|短视频 Prompt 交付包装]] | platform | technique | draft | 把竖屏比例、前3秒钩子、节奏、平台语境和行动目标写进 AI 视频 prompt，避免只生成好看但不好发布的素材。 |
| [[20_domain_models/delivery_evaluation_learning/realism_checks/ai_structure_error_check|AI 局部结构错误检查]] | realism_checks | technique | verified | 检查手指、眼睛、肢体数量和局部器官形状，定位最容易暴露 AI 感的结构问题。 |
| [[20_domain_models/delivery_evaluation_learning/realism_checks/false_detail_density_check|假细节密度检查]] | realism_checks | technique | verified | 识别 AI 画面中“细节很多但不成立”的假丰富问题，避免把过密纹理误认为真实。 |
| [[20_domain_models/delivery_evaluation_learning/realism_checks/too_clean_ai_frame_diagnostic|画面太干净的五维诊断]] | realism_checks | technique | verified | 从镜头、环境、微动作、表情肢体、瑕疵反馈五个维度判断 AI 画面为什么太假。 |
| [[20_domain_models/delivery_evaluation_learning/schema/delivery_evaluation_prompt_schema|交付评估 Schema：目标、缺陷、根因、修复、版本追踪]] | schema | technique | verified | 把 AI 视频交付评估拆成可复盘字段，定位问题来自 prompt、素材、模型、参数还是后期。 |
