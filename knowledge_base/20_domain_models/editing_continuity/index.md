# editing_continuity

剪辑、镜头链、轴线、视线、动作切点、连续性

## Source Queue

- [[20_domain_models/editing_continuity/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/editing_continuity/cut_points/action_match_cut|动作节点切换]] | cut_points | technique | verified | 在动作相近、姿态连续的位置切换镜头，让 AI 片段之间像同一组拍摄镜头。 |
| [[20_domain_models/editing_continuity/cut_points/action_motivated_reframe|动作触发式切镜与变景别]] | cut_points | technique | verified | 让角色动作、声音或反应先出现，再触发切镜、拉镜或景别变化，使镜头变化有叙事动机。 |
| [[20_domain_models/editing_continuity/cut_points/axis_180_degree_dialogue_rule|AI 对话镜头 180 度轴线规则]] | cut_points | principle | verified | 在双人对话和过肩反打中固定角色左右位置，避免镜头跨轴导致人物互换、空间关系混乱。 |
| [[20_domain_models/editing_continuity/cut_points/axis_crossing_neutral_transition|跨轴中性镜头过渡]] | cut_points | technique | verified | 需要改变轴线方向时，用无明确方向感的中性镜头或连续运动过渡，避免观众空间感错乱。 |
| [[20_domain_models/editing_continuity/cut_points/no_preemptive_wide_cut|防预判切镜原则]] | cut_points | principle | verified | 不要在动作发生前为了容纳动作提前切到大景别；让动作先发生，再由动作制造切镜或变景别的理由。 |
| [[20_domain_models/editing_continuity/cut_points/slow_fast_rhythm_breakpoint|慢快剪辑节奏断点]] | cut_points | technique | verified | 用前段长镜头慢节奏积累悬疑，再在分水岭处突然切入短镜头高速段落，让场面瞬间变奏。 |
| [[20_domain_models/editing_continuity/cut_points/thirty_degree_cut_rule_ai_video|AI 视频 30 度切换法则]] | cut_points | principle | verified | 同一人物切镜头时角度至少变化约 30 度，并最好同步改变景别，避免画面像跳帧或卡顿。 |
| [[20_domain_models/editing_continuity/horror/discontinuous_panic_cut|不连戏恐慌剪辑]] | horror | technique | verified | 故意打断动作连续性，模拟极度恐惧时记忆断片和物理距离失真。 |
| [[20_domain_models/editing_continuity/horror/fear_detail_push_in|恐惧细节放大]] | horror | technique | verified | 在尖叫或袭击前放大青筋、眼球、手指等生理细节，让恐惧像正在侵入身体。 |
| [[20_domain_models/editing_continuity/schema/editing_continuity_prompt_schema|剪辑连续性 Schema：视觉锚点、动作切点、轴线、状态锁]] | schema | technique | verified | 把 AI 视频拆成可剪辑的镜头链，用锚点、切点、轴线和状态锁降低片段断裂感。 |
| [[20_domain_models/editing_continuity/storyboard/ai_video_timeline_state_staging|AI视频时间段状态规划]] | storyboard | technique | verified | 把 5-10 秒视频拆成明确时间段，规定每段主体位置、动作和镜头状态，避免模型随机发挥导致节奏混乱。 |
| [[20_domain_models/editing_continuity/storyboard/implicit_storyboard_within_single_generation|单段生成内嵌隐性分镜]] | storyboard | technique | verified | 在一次长片段生成里预设景别、视线和叙事焦点变化，用伪剪辑替代多次硬切，降低同场景接不上风险。 |
| [[20_domain_models/editing_continuity/storyboard/preplanned_storyboard_not_coverage|预设分镜优先于 Coverage]] | storyboard | principle | verified | 关键反转段落要先设计完整视听逻辑，而不是现场拍大量 coverage 后交给剪辑师拼凑。 |
| [[20_domain_models/editing_continuity/storyboard/relationship_separation_no_two_shot|关系隔阂时避免双人镜头]] | storyboard | technique | verified | 当两个人物在心理或信息上已经分裂时，不用双人同框，而用正反打、空间距离和构图隔离表达关系破裂。 |
| [[20_domain_models/editing_continuity/storyboard/shot_level_prompt_pack|镜头级提示词包]] | storyboard | technique | verified | 把一个 AI 视频需求拆成单镜头可执行单元，每个单元包含镜头目的、主体动作、运镜、变化和素材约束。 |
| [[20_domain_models/editing_continuity/storyboard/shot_priority_hierarchy|镜头必要性分级]] | storyboard | technique | verified | 把分镜按核心镜头、支撑镜头、辅助镜头、风格镜头分层，先保证故事完整，再增加冲突、信息和作者风格。 |
| [[20_domain_models/editing_continuity/storyboard/symmetric_shot_echo_structure|对称呼应式镜头结构]] | storyboard | technique | verified | 让场面中的镜头形成一对一、三四对七、五六互照等呼应关系，使独立段落内部有清晰结构。 |
| [[20_domain_models/editing_continuity/storyboard/three_step_storyboard_workflow|三步分镜生成工作流]] | storyboard | technique | verified | 先定视觉锚点，再生成多景别分身，最后通过电影级转场让 AI 视频摆脱单镜头感。 |
| [[20_domain_models/editing_continuity/storyboard/time_segmented_action_prompting|分段时间节奏控制]] | storyboard | technique | verified | 把 AI 视频按秒拆成动作阶段，明确主体每个时间段的位置、动作和镜头关系，减少随机发挥。 |
| [[20_domain_models/editing_continuity/storyboard/visual_anchor_frame|视觉锚点图]] | storyboard | technique | verified | 先生成一张审美完整的核心静帧，用来统一角色、场景、色彩和光影基调。 |
