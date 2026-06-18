# blocking_staging_action

调度、场面调度、动作设计、身体重心、接触关系

## Source Queue

- [[20_domain_models/blocking_staging_action/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/blocking_staging_action/action/core_action_priority|核心动作优先法]] | action | technique | verified | 一个 AI 视频镜头先确定唯一核心动作，再添加围绕核心动作服务的辅助动作，避免动作互相争夺注意力。 |
| [[20_domain_models/blocking_staging_action/action/subject_object_priority_staging|主体-客体优先级调度]] | action | technique | verified | 为背景客体和互动客体制定动作边界，让它们配合主体而不是抢夺镜头注意力。 |
| [[20_domain_models/blocking_staging_action/core_action_auxiliary_action_hierarchy|核心动作与辅助动作层级]] | action | technique | verified | 先定一个核心动作，再让手部、头部、视线等小动作服务它，避免多个动作同时抢模型注意力。 |
| [[20_domain_models/blocking_staging_action/eyeline_prop_decision_reveal|视线引导道具决策调度]] | staging | technique | verified | 让镜头顺着角色视线移动到道具动作，再回到人物决定，用手部操作兑现心理变化。 |
| [[20_domain_models/blocking_staging_action/schema/staging_blocking_prompt_schema|场面调度 Schema：人物走位、重心、接触关系、空间阻挡]] | schema | technique | verified | 把场面调度拆成位置、动线、重心、接触关系和遮挡关系，避免 AI 视频只剩人物摆拍。 |
| [[20_domain_models/blocking_staging_action/staging_depth_power_position|纵深调度表达权力位置]] | staging | technique | verified | 通过坐下、俯拍、仰视、前后景距离和画面大小，让人物在博弈中的上位或下位关系变成可见空间关系。 |
| [[20_domain_models/blocking_staging_action/staging_position_orientation_motion_emotion|调度四要素匹配情绪]] | staging | concept | needs_review | 用主体位置、朝向、运动方向和摄像机运镜共同服务情绪表达，避免 AI 视频只让人物机械移动。 |
