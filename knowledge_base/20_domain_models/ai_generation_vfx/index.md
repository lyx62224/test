# ai_generation_vfx

图片生成、视频生成、首尾帧、模型适配、Prompt、VFX

## Source Queue

- [[20_domain_models/ai_generation_vfx/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/ai_generation_vfx/control/absolute_subject_anchor|绝对主体锚定法]] | control | technique | verified | 复杂 AI 视频场景中先确定唯一绝对主体，其他元素降级为客体或环境，避免模型注意力分散。 |
| [[20_domain_models/ai_generation_vfx/control/absolute_subject_attention_anchor|绝对主体注意力锚定]] | control | technique | verified | 在多人物或复杂场景里先声明绝对主体和主体动作，避免模型把注意力平分给所有人物。 |
| [[20_domain_models/ai_generation_vfx/control/action_strength_downgrade_rewrite|动作强度降级改写]] | control | technique | verified | 把抬头、捧起等高幅度动作改成转头、停顿等低强度动作，降低模型为展示动作付出的构图代价。 |
| [[20_domain_models/ai_generation_vfx/control/agent模式自然语言委托|Agent模式自然语言委托]] | control | technique | verified | 无需手动编写复杂提示词，直接使用口语化描述向AI委托任务，由AI自动拆解并生成包含时间轴、表情细节、运镜参数的专业级提示词。核心原理是利用AI的推理能力将模糊创意意图转化为结构化技术指令。 |
| [[20_domain_models/ai_generation_vfx/control/ai_video_camera_prompt_formula|AI 视频镜头提示词六段公式]] | control | technique | verified | 用视觉风格、主体动作、镜头角度、运镜指令、环境光影和输出参数组织 AI 视频镜头提示词。 |
| [[20_domain_models/ai_generation_vfx/control/ai图像生成-后期修正混合流程|AI图像生成+后期修正混合流程]] | control | technique | verified | 不直接输出AI生成图为最终画面，而是将其作为素材库，在确定视角后进行透视调整、光影调整，再人工融入人物或元素，形成'AI生成+人工精修'的混合工作流。 |
| [[20_domain_models/ai_generation_vfx/control/ai提示词的时间控制指令嵌入|AI提示词的时间控制指令嵌入]] | control | technique | verified | 在Midjourney、Stable Diffusion等AI图像/视频生成工具中，不仅描述画面内容，更需加入时间维度的控制词汇，将'电影时间'转化为可计算的提示参数。这是从静态图像生成向电影语法模拟的关键跃迁。 |
| [[20_domain_models/ai_generation_vfx/control/ai视频生成提示词工程-prompt-engineering-for-ai-video|AI视频生成提示词工程（Prompt Engineering for AI Video）]] | control | technique | verified | 通过结构化提示词精确控制AI生成视频的多维参数，包括：主体描述（性别、年龄、 ethnicity）、情绪状态（具体微表情词汇）、运镜指令（环绕、推进、角度变化）、光影参数（侧逆光、冷色调、明暗对比）、风格参照（电影感、戏剧性、具体导演风格）。提示词需分层组织，优先保证核心情绪词和运镜词的权重。 |
| [[20_domain_models/ai_generation_vfx/control/ai认知边界利用|AI认知边界利用]] | control | technique | verified | 理解AI'没有空间记忆、不懂透视、只是模仿透视'的本质局限，将技术限制转化为创作策略——不追求绝对一致，而追求感知一致。 |
| [[20_domain_models/ai_generation_vfx/control/character_turnaround_detail_lock|人物三视图与细节锁定]] | control | technique | verified | 用人物三视图、下半身细节图和服饰解析锁定角色五官、发型、服装、比例和配饰，降低多镜头角色漂移。 |
| [[20_domain_models/ai_generation_vfx/control/claude_skill_workflow_decomposition|Claude Skill 工作流拆分：选型、翻译、生成、分镜、诊断分开]] | control | technique | verified | 将 AI 视频项目中的模型选型、跨模型翻译、单模型生成、剧情分镜和问题诊断拆成独立 Claude Skill。 |
| [[20_domain_models/ai_generation_vfx/control/clean_signal_prompt_iteration|高信号短提示词迭代]] | control | technique | verified | 先用极简提示词验证主体和风格方向，再按失败点逐条追加修正，避免第一轮就引入互相冲突的生成信号。 |
| [[20_domain_models/ai_generation_vfx/control/composition_parameter_prompting|构图参数提示词化]] | control | technique | verified | 把位置、视角、光源方向和画面比例写成可执行参数，让提示词从描述内容升级为描述关系。 |
| [[20_domain_models/ai_generation_vfx/control/cross_model_prompt_matrix|跨模型 Prompt 矩阵：用同一场景对齐不同模型写法]] | control | technique | verified | 用 10 个固定场景 × 11 个模型构建 110 条对照 prompt，为模型选型、翻译和 A/B 测试提供基准。 |
| [[20_domain_models/ai_generation_vfx/control/face_bone_skin_prompt_control|骨相与皮相分层控制人脸]] | control | technique | verified | 把人脸提示词拆成脸型、眼眶、颧骨、下颌和皮肤细节，避免多人同脸和 AI 标准脸。 |
| [[20_domain_models/ai_generation_vfx/control/gpt_image2_subtractive_portrait_prompting|GPT-image2 人像提示词做减法]] | control | technique | verified | GPT-image2 人像生成更适合极简高信号提示词，不宜直接套用适合 Nano Banana 的长提示词堆叠。 |
| [[20_domain_models/ai_generation_vfx/control/high_interference_action_deletion|高干扰动作删除法]] | control | technique | verified | 删除会抢占模型注意力的强动作，让空间关系、主体朝向和核心目标重新获得执行权重。 |
| [[20_domain_models/ai_generation_vfx/control/layered_image_prompt_decomposition|复杂画面层级提示词拆分]] | control | technique | verified | 把复杂参考图拆成前景、主体、背景、光感、构图和节奏，分别约束每层生成。 |
| [[20_domain_models/ai_generation_vfx/control/libtv节点式工作流|LibTV节点式工作流]] | control | technique | verified | 采用集成化AI短剧制作平台，将角色图、场景图、参考图集中管理于单一画布，避免多软件切换导致的素材版本混乱。核心优势为'一次上传、全局调用'的素材复用机制。 |
| [[20_domain_models/ai_generation_vfx/control/local_edit_boundary_control|局部编辑边界控制]] | control | technique | verified | 用框选区域和明确编辑指令限制修改范围，避免改一处崩全图。 |
| [[20_domain_models/ai_generation_vfx/control/model_specific_prompt_formula|模型专属公式：不要把不同视频模型揉成通用模板]] | control | technique | verified | Sora、Veo、Kling、Seedance、Wan 等模型各有官方结构，跨模型复用时应转换公式，而不是直接粘贴同一 prompt。 |
| [[20_domain_models/ai_generation_vfx/control/multi_reference_subject_consistency|多参考主体一致性]] | control | technique | verified | 用参考图、机位分工和一致性约束生成同一产品或角色的多视角系列图。 |
| [[20_domain_models/ai_generation_vfx/control/negative_constraint_taxonomy|视频生成约束词分类：稳定、风格、主体、镜头、音频]] | control | technique | verified | 约束词应按问题类型组织，分别控制画面稳定性、风格一致性、主体一致性、镜头稳定性和音频干净度。 |
| [[20_domain_models/ai_generation_vfx/control/offscreen_space_explicit_coordinates|画外空间坐标显化]] | control | technique | verified | 把前方、背景、画外等隐含空间关系改成画面中心、人物右侧、背景深处等明确坐标。 |
| [[20_domain_models/ai_generation_vfx/control/prompt_corpus_tag_taxonomy|Prompt 语料库组织：模型、场景、标签三维索引]] | control | technique | verified | 将 301 条单模型 prompt 与 110 条跨模型矩阵按模型、场景分类和标签组织，避免 prompt 堆成不可检索文本堆。 |
| [[20_domain_models/ai_generation_vfx/control/prompt_length_by_reference_complexity|提示词长度随参考图复杂度调整]] | control | technique | verified | 根据参考图复杂度和歧义风险决定提示词长短，简单目标短写，复杂层次展开写。 |
| [[20_domain_models/ai_generation_vfx/control/prompt_logic_chain_attention_control|提示词逻辑链注意力控制]] | control | concept | verified | 用主体、动作、客体、镜头、光影和时间节奏建立提示词之间的逻辑联系，让 AI 视频模型优先抓住重点。 |
| [[20_domain_models/ai_generation_vfx/control/prompt_source_governance|Prompt 来源治理：每条样本必须可追溯]] | control | technique | verified | 将每条 AI 视频 prompt 绑定 source 字段，记录官方文档、论文、博客或实测来源，避免来源不明的提示词污染知识库。 |
| [[20_domain_models/ai_generation_vfx/control/quality_word_overstacking_failure|质量词堆叠导致过度完成]] | control | technique | verified | 在 GPT-image2 人像提示词中重复堆叠质量词，容易让画面过度锐化、过度精修并增强 AI 后期味。 |
| [[20_domain_models/ai_generation_vfx/control/reference_asset_role_mapping|参考素材角色映射]] | control | technique | verified | 给每个图片、视频、音频参考分配明确任务，避免多模态视频生成时参考素材互相污染。 |
| [[20_domain_models/ai_generation_vfx/control/reference_tag_asset_binding|引用标签绑定素材角色]] | control | technique | draft | 把图片、视频、声音等参考素材绑定到明确标签和任务，避免模型把身份、风格、动作和声音参考混用。 |
| [[20_domain_models/ai_generation_vfx/control/seedance-2-0-ai视频生成引擎|Seedance 2.0 AI视频生成引擎]] | control | technique | verified | 字节跳动旗下的AI视频生成工具，支持图片生视频（I2V）模式，通过结构化提示词实现相机运动的精确控制，提供16:9画幅和15秒时长等标准输出规格 |
| [[20_domain_models/ai_generation_vfx/control/seedance_8_element_formula|Seedance 8 要素工程化提示词]] | control | technique | verified | 用精准主体、动作细节、场景环境、光影色调、镜头运镜、视觉风格、画质、约束条件组织 Seedance 类视频 prompt。 |
| [[20_domain_models/ai_generation_vfx/control/semantic_ambiguity_specific_action_rewrite|语义歧义具体化改写]] | control | technique | verified | 把参拜、前方、虔诚等可多解词改成更具体的文化动作、空间坐标或可见姿态。 |
| [[20_domain_models/ai_generation_vfx/control/simple_target_short_prompt_rule|明确目标短提示词规则]] | control | technique | verified | 当参考图目标单一、动作少且背景弱化时，用短提示词保留稳定性，不额外引入干扰。 |
| [[20_domain_models/ai_generation_vfx/control/strong_weak_prompt_weight_pairing|强词弱词配合控制]] | control | technique | verified | 用强词负责主权重控制，弱词负责补充感觉和节奏，避免提示词只有情绪没有执行。 |
| [[20_domain_models/ai_generation_vfx/control/tool_enhancement_not_realism_source|工具增强不是唯一真实感来源]] | control | technique | verified | SRPO、LoRA、细节增强模型只能补纹理，真实感仍要由光、镜头、动作、空间和物理反馈共同成立。 |
| [[20_domain_models/ai_generation_vfx/control/专业摄影术语植入提示词|专业摄影术语植入提示词]] | control | technique | verified | 将商业摄影、高端器材、后期工艺的专业术语作为'负向/正向提示词'植入，利用AI模型对专业术语的学习关联，定向触发高质量渲染路径。 |
| [[20_domain_models/ai_generation_vfx/control/专业调色与后期合成|专业调色与后期合成]] | control | technique | verified | 在AI生成素材基础上，使用DaVinci Resolve等专业软件进行节点调色、多机位剪辑和最终合成，统一全片色调风格，弥补AI生成素材的色彩不一致问题 |
| [[20_domain_models/ai_generation_vfx/control/主体一致性绑定|主体一致性绑定]] | control | technique | verified | 在AI工具的主体库中上传人物参考图，生成视频时选择'绑定主体'功能，确保人物外貌在多镜头中保持一致。 |
| [[20_domain_models/ai_generation_vfx/control/主观视角-过肩镜头替换客观镜头|主观视角/过肩镜头替换客观镜头]] | control | technique | verified | 将默认的客观全知视角（God's-eye view）改为主观视角（POV）或过肩镜头（OTS, Over-The-Shoulder），让观众从'旁观者'变为'参与者'，建立情感连接。核心原理是利用摄影机位置模拟人类肉身的观看位置，触发镜像神经元效应。 |
| [[20_domain_models/ai_generation_vfx/control/九宫格批量生成对比法|九宫格批量生成对比法]] | control | technique | verified | 通过单张底图配合多组提示词，批量生成同一人物的多种表情变体，形成矩阵式视觉对比。这种方法便于快速验证提示词效果，也适合社交媒体传播中的信息密度展示。 |
| [[20_domain_models/ai_generation_vfx/control/人物情绪动机写作|人物情绪动机写作]] | control | technique | verified | 在提示词中写入人物的情绪状态和动机（如\"窃喜\"），而非仅描述外貌动作。情绪服务于剧情转折和情感传递。 |
| [[20_domain_models/ai_generation_vfx/control/伪透视核心策略-规则操控而非规则遵循|伪透视核心策略——规则操控而非规则遵循]] | control | technique | verified | 视频反复强调的元方法论：AI绘画中的透视不是'正确再现'透视规则，而是'利用关键词引导AI操纵其默认的透视规则'。这要求使用者理解AI的'伪理解'机制——AI通过统计关联模仿透视，而非像人类一样理解三维空间投影。因此，提示词设计应针对AI的'判断依据'（线条方向、密度变化、尺寸落差）进行精准打击，而非描述真实世界的物理关系。 |
| [[20_domain_models/ai_generation_vfx/control/光学瑕疵植入|光学瑕疵植入]] | control | technique | verified | 在提示词中增加实际镜头拍摄过程中可能存在的光学缺陷，如眩光、色散、动态模糊等，打破AI过于'完美'的图像特征 |
| [[20_domain_models/ai_generation_vfx/control/光影参数结构化描述|光影参数结构化描述]] | control | technique | verified | 将光线方向、明暗分区、色温数值转化为AI可解析的标准化提示词模块，避免自然语言歧义 |
| [[20_domain_models/ai_generation_vfx/control/全能参考双图模式|全能参考双图模式]] | control | technique | verified | 使用即梦/Seedance 2.0模型的\"全能参考\"功能，同时上传两张参考图（原图+轨迹标记图），让AI综合理解空间结构与运动意图。VIP/Fast模式优先保证生成速度与质量。 |
| [[20_domain_models/ai_generation_vfx/control/关键信息高亮标注|关键信息高亮标注]] | control | technique | verified | 在文本展示环节使用黄色高亮标记核心词汇（如眉头、眼神、嘴角、面部），引导观众快速抓取提示词公式中的关键变量，降低认知负荷。 |
| [[20_domain_models/ai_generation_vfx/control/关键帧与动态提示词分离-keyframe-motion-prompt-separation|关键帧与动态提示词分离（Keyframe-Motion Prompt Separation）]] | control | technique | verified | 将静态画面构图（关键帧描述）与运镜动态（后续运动描述）分离开来，先生成高质量静态图像，再通过视频生成工具添加可控运动，实现'静中求动'的精细控制。 |
| [[20_domain_models/ai_generation_vfx/control/冲突检测与折中预测|冲突检测与折中预测]] | control | technique | verified | 主动识别提示词间的物理或逻辑冲突，预判模型的折中策略。当'背对镜头''看向前方佛像''观众明显看到人物表情'三者并存时，模型无法同时满足'背对'与'看到表情'的空间矛盾，最终可能输出侧脸折中方案。需在提示词设计阶段就进行冲突消解。 |
| [[20_domain_models/ai_generation_vfx/control/冷暖光源搭配运用|冷暖光源搭配运用]] | control | technique | verified | 将色温作为情绪设计工具，冷调光线营造清冷疏离感，暖调光线传递温柔亲密氛围，通过冷暖对比打破单一色调的单调 |
| [[20_domain_models/ai_generation_vfx/control/冷暖色对比构建|冷暖色对比构建]] | control | technique | verified | 在场景中有意识地设置冷暖光源对比，如夜晚室外冷光与室内暖光的交织，增强画面层次感和真实感 |
| [[20_domain_models/ai_generation_vfx/control/分区定义亮部与暗部|分区定义亮部与暗部]] | control | technique | verified | 在提示词中主动划分明亮区域与暗部区域，强制打破AI默认的全域均匀曝光，通过拉大明暗反差创造体积感和空间深度 |
| [[20_domain_models/ai_generation_vfx/control/前后分屏对比法|前后分屏对比法]] | control | technique | verified | 采用固定镜头的左右分屏剪辑，将'错误示范'与'正确示范'并置呈现，直观展示提示词策略差异带来的效果鸿沟。无镜头运动，完全依赖画面内容对比制造张力。 |
| [[20_domain_models/ai_generation_vfx/control/动作在前-表情在后|动作在前，表情在后]] | control | technique | verified | 不直接描述情绪状态，而是先写外部触发源，再写身体反应，最后写表情变化。让AI理解情绪产生的因果逻辑，避免表情突然出现。 |
| [[20_domain_models/ai_generation_vfx/control/参考图惯性利用与对抗|参考图惯性利用与对抗]] | control | technique | verified | 认识到参考图（image prompt）与文本提示词处于平等竞争地位，而非从属关系。参考图中人物的偏左位置、佛像的居中构图会形成空间惯性，模型可能据此'推导'出人物左转凝视佛像的姿态，即使文本未明确指令。需将参考图视为独立控制源进行协同设计。 |
| [[20_domain_models/ai_generation_vfx/control/否定式提示词结构|否定式提示词结构]] | control | technique | verified | 采用'要...不要...'的对比句式，通过明确排除常见错误（如'不要出逃脆机''拒绝暴力过度降噪'）来约束AI生成方向，比单纯正面描述更有效。 |
| [[20_domain_models/ai_generation_vfx/control/图生视频-image-to-video-分镜控制|图生视频（Image-to-Video）分镜控制]] | control | technique | verified | 先通过文生图生成关键分镜画面（分音头/分镜头），再基于静态图片生成动态视频片段，实现'让角色该做什么就做什么'的精确动作控制，而非完全依赖文本提示的随机生成 |
| [[20_domain_models/ai_generation_vfx/control/多模态信息叠加|多模态信息叠加]] | control | technique | verified | 同时运用旁白讲解、字幕标注、界面截图、生成效果四种信息渠道，降低理解门槛，适应不同学习偏好。 |
| [[20_domain_models/ai_generation_vfx/control/多维度叠加公式|多维度叠加公式]] | control | technique | verified | 将光质、环境介质、材质反射三个维度组合使用，形成'硬光+烟雾+金属反射'或'软光+薄雾+皮肤微汗'等复合公式，产生协同增效。 |
| [[20_domain_models/ai_generation_vfx/control/宫格切分与聚焦裁剪工具|宫格切分与聚焦裁剪工具]] | control | technique | verified | 利用软件的宫格切分功能（支持4/9/16/25宫格），将生成的多机位图自动切分为独立场景图；如需特写镜头，可使用聚焦宫格框选特定区域，保持场景一致性 |
| [[20_domain_models/ai_generation_vfx/control/密度词分层法|密度词分层法]] | control | technique | verified | 原理：AI判断深度的第二个依据是画面元素的密度变化（近疏远密或近密远疏的默认逻辑）。通过刻意植入密度暗示词汇，无需具体场景描述或环境词，AI会自动将画面分层为前景、中景、背景三层空间。这种方法将复杂的场景构建简化为单一的密度参数控制。 |
| [[20_domain_models/ai_generation_vfx/control/对抗性运动描述法|对抗性运动描述法]] | control | technique | verified | 对于需要同时存在两种相反运动的镜头（如推拉变焦），必须在提示词中明确写出两种运动的对抗关系，使用'同时''而''对抗'等逻辑连接词，帮助AI理解非单一方向的复合运动。 |
| [[20_domain_models/ai_generation_vfx/control/对比式分屏-叠化演示|对比式分屏/叠化演示]] | control | technique | verified | 将静帧（起点状态）与动态结果并置，或采用文字标注覆盖，使学习者明确'输入-输出'的对应关系。降低认知负荷，实现35秒高密度信息传递。 |
| [[20_domain_models/ai_generation_vfx/control/对比式教学结构|对比式教学结构]] | control | technique | verified | 每个技巧均采用'错误写法→问题分析→正确写法→效果展示'的四段式结构，强化认知冲突和记忆点。 |
| [[20_domain_models/ai_generation_vfx/control/对角延伸感-前方向外拉伸|对角延伸感/前方向外拉伸]] | control | technique | verified | 原理：AI判断透视的首要依据是线条的收束方向。常规描述如'前景+中景+背景'会让AI按教科书式的一点透视或两点透视生成画面；而替换为'对角延伸感''前方向外拉伸'等带有动态线条延伸感的词汇，会欺骗AI在画面中制造更强的纵深拉伸效果。具体表现为地面被拉长、建筑或景物向远处推挤，形成视觉上的强制透视。 |
| [[20_domain_models/ai_generation_vfx/control/小梦视频-d-idle辅助工具链|小梦视频/D-IDLE辅助工具链]] | control | technique | verified | 视频生成的前置处理工具，用于图片准备、路径标注预处理等，形成\"图片准备→路径标注→AI生成\"的完整工作流 |
| [[20_domain_models/ai_generation_vfx/control/屏幕录制-箭头标注的操作引导|屏幕录制+箭头标注的操作引导]] | control | technique | verified | 在可灵/快手AI视频生成工具的界面录屏中，使用红色箭头精确标注功能入口（如'Agent模式'），黄色字幕同步强化关键信息。深色UI背景下红黄色标注形成高对比度，符合界面设计的费茨定律——缩短用户的视觉搜索路径。 |
| [[20_domain_models/ai_generation_vfx/control/情境化微表情构建法|情境化微表情构建法]] | control | technique | verified | 为特定社会情境设计矛盾性面部动作组合，制造真实的心理复杂性。重点在于让不同面部区域（眼、嘴、头）呈现非同步、甚至矛盾的运动状态，模拟真实人类情绪压抑或表里不一的状态。 |
| [[20_domain_models/ai_generation_vfx/control/情绪-光影映射公式|情绪-光影映射公式]] | control | technique | verified | 建立\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"画面明暗秩序→故事情绪→思想表达\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"的三层结构，将技术参数转化为叙事语言。 |
| [[20_domain_models/ai_generation_vfx/control/情绪关键词植入法|情绪关键词植入法]] | control | technique | verified | 将抽象情绪转化为可视觉化的具体词汇，如'肃瀏感''这样感''自然杂叶'，利用AI对特定风格词汇的关联学习来定向输出情绪氛围。 |
| [[20_domain_models/ai_generation_vfx/control/情绪词汇-肌肉动作转换法|情绪词汇→肌肉动作转换法]] | control | technique | verified | 将抽象情绪词（如'开心''尴尬''悲伤'）替换为具体可观察的面部肌肉运动描述。原理：AI对抽象情绪的理解易产生模式化、过度夸张的结果，而肌肉动作是物理层面的客观描述，约束更强，生成更精准。 |
| [[20_domain_models/ai_generation_vfx/control/情绪降维法-限制强度|情绪降维法（限制强度）]] | control | technique | verified | 避免直接使用'非常''极度'等强化词，转而用具体的生理细节描写来呈现克制、内敛的情绪状态，让表演更真实可信。 |
| [[20_domain_models/ai_generation_vfx/control/情绪颗粒度拆解法|情绪颗粒度拆解法]] | control | technique | verified | 将宏观情绪（如'悲伤'）拆解为可视觉化的微观生理反应和面部动作单元，包括眼周肌肉运动、呼吸节奏、泪液分泌时序等，使AI生成的人物表演具有真实演员级别的层次感。 |
| [[20_domain_models/ai_generation_vfx/control/截图指令-资料引流|截图指令+资料引流]] | control | technique | verified | 在视频高潮点（提示词表完整展示时）明确发出\"记得截图\"的行动指令，同时预告\"所有成果和提示词都已经整理成文档\"，为后续私域引流或资料包变现埋下钩子。 |
| [[20_domain_models/ai_generation_vfx/control/提示词工程-prompt-engineering|提示词工程（Prompt Engineering）]] | control | technique | verified | 通过结构化、专业化的提示词描述，向AI精确传达视觉意图。需包含主体描述、环境设定、光照条件、镜头参数、风格参考、动态指令等多维度信息，以约束生成结果的随机性。 |
| [[20_domain_models/ai_generation_vfx/control/提示词工程-电影术语嵌入-cinematic-prompt-engineering|提示词工程：电影术语嵌入（Cinematic Prompt Engineering）]] | control | technique | verified | 在AI视频生成提示词中直接嵌入专业电影术语（如'伦勃朗光''黑色电影''noir风格'），利用模型对电影史视觉范式的学习成果，快速锁定特定美学风格，降低描述成本。 |
| [[20_domain_models/ai_generation_vfx/control/提示词结构化写法|提示词结构化写法]] | control | technique | verified | 将复杂需求拆解为标准化模块，提升AI出图稳定性和可控性 |
| [[20_domain_models/ai_generation_vfx/control/提示词结构化模板|提示词结构化模板]] | control | technique | verified | 使用固定格式的提示词模板，包含：场景描述+运动方式+速度修饰+首尾控制+风格参数。教程强调'注意更改细节'以适应不同场景，避免直接复制导致效果偏差。 |
| [[20_domain_models/ai_generation_vfx/control/时间顺序分镜法|时间顺序分镜法]] | control | technique | verified | 利用'自定义分镜'功能，按情绪递进的时间顺序逐个镜头描述，让AI生成动态的情绪演变过程而非静态的最终结果。 |
| [[20_domain_models/ai_generation_vfx/control/明确标注光线摄入方向|明确标注光线摄入方向]] | control | technique | verified | 避免使用'摄影灯光'等模糊表述，必须在提示词中精确描述光源位置（如侧光、逆光、顶光）及阴影排布方式，使AI理解三维空间中的光照逻辑 |
| [[20_domain_models/ai_generation_vfx/control/智能分镜与自定义分镜切换|智能分镜与自定义分镜切换]] | control | technique | verified | 根据情绪复杂度选择分镜模式：简单情绪可用智能分镜，复杂情绪演变建议用自定义分镜手动控制时间顺序。 |
| [[20_domain_models/ai_generation_vfx/control/森林系清晰-学院风古典-极薄柔光的三层叠加|森林系清晰+学院风古典+极薄柔光的三层叠加]] | control | technique | verified | 通过风格关键词的复合叠加实现美学格调统一：底层为'森林系的清晰'（自然通透的基调），中层为'学院风的古典'（知识分子的优雅气质），表层为'极薄的柔光效果'（消除数码感的日历风）。柔光层需控制厚度，保留底层清晰度同时柔化边缘锐度，最终呈现'柔和但无机械感'的人物质感。 |
| [[20_domain_models/ai_generation_vfx/control/森林系清晰-学院风干净的混合美学|森林系清晰+学院风干净的混合美学]] | control | technique | verified | 将'森林系的清晰'（自然、通透、有机）与'学院风的干净'（秩序、知性、经典）相结合，形成统一的美学基调，再通过柔光效果调和两种风格的冲突感，最终呈现既有知识女性气质又不失自然亲和力的视觉人格。 |
| [[20_domain_models/ai_generation_vfx/control/模型选择与组合|模型选择与组合]] | control | technique | verified | 根据需求选择不同AI模型：Banana、EmmyG等模型用于高质量图像生成，可灵Kling用于图生视频。 |
| [[20_domain_models/ai_generation_vfx/control/正反打镜头组接|正反打镜头组接]] | control | technique | verified | 在对话或互动场景中，使用正反打（Shot-Reverse-Shot）建立空间关系和情感张力。AI视频中可通过分别生成两个互补视角的片段后剪辑实现，或在支持多镜头控制的模型中直接规划。 |
| [[20_domain_models/ai_generation_vfx/control/焦距控制与提示词优化|焦距控制与提示词优化]] | control | technique | verified | 在将模特合成到场景图中时，使用特定提示词控制焦距参数，推荐'追焦点养无时毫无以上的中焦'（即50mm以上的中焦镜头，如75mm），避免广角畸变导致的人物变形和物品扭曲 |
| [[20_domain_models/ai_generation_vfx/control/物理摄影特性锚定法|物理摄影特性锚定法]] | control | technique | verified | 将抽象风格转化为具体摄影技术参数，用光学/机械特性替代情感形容词。如将'梦幻感'转化为'低速快门''浅景深''高饱和色彩对比'等可执行的技术指标。 |
| [[20_domain_models/ai_generation_vfx/control/物理规律显式编码|物理规律显式编码]] | control | technique | verified | 将AI'不懂'的物理世界规律转化为显式的提示词指令，而非堆砌'电影感''光影好'等模糊形容词。需具体描述光的软硬、介质、反射机制。 |
| [[20_domain_models/ai_generation_vfx/control/环境光源写实还原|环境光源写实还原]] | control | technique | verified | 根据真实场景的光源特性进行描述，避免使用不符合实际的'摄影棚灯光'或'高级灯光'等泛化描述 |
| [[20_domain_models/ai_generation_vfx/control/生活质感对白设计|生活质感对白设计]] | control | technique | verified | 编写口语化、带生活气息的对白，包含抱怨、误解、反转等层次，避免广告腔。AI生成后需人工精修对白。 |
| [[20_domain_models/ai_generation_vfx/control/电影术语提示词注入|电影术语提示词注入]] | control | technique | verified | 将传统电影工业的标准术语直接转化为AI可解析的提示词元素，包括机位（Camera Angle）、镜头类型（Shot Type）、光学特性（Lens Specs）和运动指令（Camera Movement）。避免使用模糊形容词，代之以精确的技术词汇。 |
| [[20_domain_models/ai_generation_vfx/control/科技感粒子特效包装|科技感粒子特效包装]] | control | technique | verified | 采用深蓝色调的数字粒子构成抽象人脸轮廓和网络节点，营造AI、大数据、神经网络相关的视觉隐喻。粒子流动动画增加了静态教学内容的动态吸引力，同时强化了\"AI生成\"的主题认知。 |
| [[20_domain_models/ai_generation_vfx/control/积分成本压缩策略|积分成本压缩策略]] | control | technique | verified | 通过减少生成次数直接降低平台积分消耗：将原本需要3-4次分镜头生成合并为1次长片段生成，积分消耗呈非线性下降（因平台通常按生成次数而非时长计费）。 |
| [[20_domain_models/ai_generation_vfx/control/空间关系限定法|空间关系限定法]] | control | technique | verified | 对于特殊视角镜头，必须完整描述观察者-被观察者-环境的三方空间关系，使用'第一人称''POV''从...看向...'等明确的空间锚定语，防止AI退化为常规机位。 |
| [[20_domain_models/ai_generation_vfx/control/类型化光影氛围设计|类型化光影氛围设计]] | control | technique | verified | 根据情绪主题切换整体视觉风格，强化教学案例的情境代入感。不同情绪匹配不同的光源色温、场景陈设和镜头距离。 |
| [[20_domain_models/ai_generation_vfx/control/精准化与详细化原则|精准化与详细化原则]] | control | technique | verified | 当两次抽卡未获得理想结果时，问题通常在于提示词不够详细、不够精准，而非模型能力不足 |
| [[20_domain_models/ai_generation_vfx/control/结构化提示词顺序|结构化提示词顺序]] | control | technique | verified | 按照'场景→元素→构图→光线'的顺序组织提示词，最后增加光线描述以强化模型理解深度 |
| [[20_domain_models/ai_generation_vfx/control/色片与闪光灯效果|色片与闪光灯效果]] | control | technique | verified | 在提示词中添加色片(gel)和机顶闪/闪光灯效果，模拟特定环境（如地铁站）的标志性光线特征 |
| [[20_domain_models/ai_generation_vfx/control/节点式ai视频生成工作流|节点式AI视频生成工作流]] | control | technique | verified | 采用ComfyUI或类似节点式界面管理AI生成流程，将概念设计、图片生成、视频生成分为三个板块，通过节点连接实现数据流的可视化控制和参数调整 |
| [[20_domain_models/ai_generation_vfx/control/节点式合成工作流|节点式合成工作流]] | control | technique | verified | 使用节点式编辑器（如Nuke、Blender或国产AI工具）管理多图层素材，通过可视化连接控制数据流，实现非破坏性编辑和灵活视角调整。 |
| [[20_domain_models/ai_generation_vfx/control/节点式工作流搭建|节点式工作流搭建]] | control | technique | verified | 使用ComfyUI等节点式工具搭建从图生视频到后期编辑的完整流程，实现可控的AI生成管线。 |
| [[20_domain_models/ai_generation_vfx/control/视觉化程度评估法|视觉化程度评估法]] | control | technique | verified | 评估提示词能否直接转化为可视觉化的空间特征。'抬头'可直接映射为头部仰角、视线方向、颈部拉伸等几何参数；而'虔诚'属于抽象情感概念，模型需通过'低头''双手合十''闭目'等代理特征间接表达，导致语义损耗和随机性增加。 |
| [[20_domain_models/ai_generation_vfx/control/角色锚定法|角色锚定法]] | control | technique | verified | 通过固定角色名、参考图和角色特征描述实现多镜头人物一致性，避免AI每个镜头重新生成导致形象漂移。 |
| [[20_domain_models/ai_generation_vfx/control/训练数据频率借势|训练数据频率借势]] | control | technique | verified | 利用模型在训练数据中形成的高频模式偏好，将目标输出与常见组合绑定。'僧人+双手合十+侧面/三分之二侧脸+参拜'是训练数据中的高频模板，模型会优先复现此类统计显著的模式，而非严格遵循提示词的精确描述。 |
| [[20_domain_models/ai_generation_vfx/control/评论区互动裂变|评论区互动裂变]] | control | technique | verified | 视频结尾以开放式提问\"还想要什么表情，评论区告诉我\"激发用户UGC内容生产，既增加互动数据提升算法推荐，又为后续内容选题收集需求。 |
| [[20_domain_models/ai_generation_vfx/control/词强度分级法|词强度分级法]] | control | technique | verified | 将提示词按语义强度分为'强词'（如双手合十、跪拜等具体动作）和'弱词'（如克制的、自然的等抽象修饰），强词在权重竞争中优先被模型识别执行。原理在于强词对应更明确的视觉特征和空间关系，在扩散模型的注意力机制中获得更高激活值。 |
| [[20_domain_models/ai_generation_vfx/control/负向提示词规避典型缺陷|负向提示词规避典型缺陷]] | control | technique | verified | 虽未在字幕中明示，但教学类视频通常隐含此技巧。针对AI视频常见问题（画面抖动、主体变形、运动不连贯、文字乱码），在负向提示词中排除'模糊'、'变形'、'抖动'、'多余肢体'等，可显著提升输出稳定性。 |
| [[20_domain_models/ai_generation_vfx/control/负面提示词-negative-prompt-运用|负面提示词（Negative Prompt）运用]] | control | technique | verified | 明确排除不想要的元素，减少后期修正成本 |
| [[20_domain_models/ai_generation_vfx/control/逆光模拟|逆光模拟]] | control | technique | verified | 在白天场景中明确添加'逆光'提示词，模拟真实摄影中镜头直面光源时的光学效果，营造电影感和氛围感 |
| [[20_domain_models/ai_generation_vfx/control/透视比例词欺骗法|透视比例词欺骗法]] | control | technique | verified | 原理：AI判断透视的第三个关键点是物体间的尺寸落差。常规比例描述会让AI按正常逻辑出图；而将'比例'替换为'画张透视画'等元描述词汇，AI会理解为需要强化透视变形效果，从而生成具有强烈透视夸张感的图像。这是一种对AI的'元指令'操控，直接干预其风格推理层。 |
| [[20_domain_models/ai_generation_vfx/control/逐字拆解提示词逻辑|逐字拆解提示词逻辑]] | control | technique | verified | 强调电影感布光不是单一词汇（如\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"cinematic lighting\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\"）能覆盖的，需要理解每个词背后的视觉原理，构建有逻辑的光影描述体系。 |
| [[20_domain_models/ai_generation_vfx/control/静帧锚定-动态描述的双层结构|静帧锚定+动态描述的双层结构]] | control | technique | verified | AI视频提示词分为两层：第一层描述画面内容（主体、环境、光影、风格），确保首帧质量；第二层叠加运动指令（镜头方式、速度、方向），控制时间维度。两层用逗号或分号分隔，动态词前置可强化权重。 |
| [[20_domain_models/ai_generation_vfx/control/面部组件拆解公式法|面部组件拆解公式法]] | control | technique | verified | 将复杂的表情描述拆解为可量化的面部器官参数，通过组合眉毛形态、眼睛状态、眼神方向、鼻子细节、嘴巴动作、面部整体氛围及肢体变化七个维度，系统化生成精准的表情提示词。该方法降低了AI表情生成的随机性，提升了可控性。 |
| [[20_domain_models/ai_generation_vfx/control/首尾帧控制法|首尾帧控制法]] | control | technique | verified | 在AI视频生成工具中设定首帧（起始状态）与尾帧（结束状态），由AI自动计算中间过渡帧。这种方法可精确控制画面变化的关键节点，是实现复杂动态效果的核心技术手段。 |
| [[20_domain_models/ai_generation_vfx/control/黄金三层结构提示词|黄金三层结构提示词]] | control | technique | verified | AI视频生成提示词可按三层组织：全局美学控制画风与节奏；角色锚点用角色名和参考图固定形象；分镜脚本按时间顺序写镜头、构图、动作和转场。 |
| [[20_domain_models/ai_generation_vfx/debugging/seedance_12_issue_debugging|Seedance 视频生成 12 类问题诊断]] | debugging | technique | verified | 将人物 ID 漂移、字幕、水印、风格漂移、延长跳变、双胞胎、画质劣化、音频问题等归为可定位根因的诊断表。 |
| [[20_domain_models/ai_generation_vfx/model_selection/ai_video_model_selection_decision_tree|AI 视频模型选型决策树]] | model_selection | technique | verified | 按编辑、数字人、音频、中文、物理、本地部署、时长等需求维度选择 1-3 个合适视频模型。 |
| [[20_domain_models/ai_generation_vfx/prompt_structure/logical_prompt_module_chain|逻辑结构化 Prompt 模块链]] | prompt_structure | technique | verified | 把复杂 AI 视频 prompt 组织成主体动作、平行场景、触发事件和环境反应的逻辑链，减少堆砌描述。 |
| [[20_domain_models/ai_generation_vfx/realism/ai_actor_imperfection_layer|AI演员不完美质感层]] | realism | technique | verified | 在演员关键帧里主动写入毛孔、眼下泛红、泪痕、卡粉和肤色变化，先打破 AI 默认完美脸。 |
| [[20_domain_models/ai_generation_vfx/realism/anti_ai_plastic_four_dimension_prompt|去 AI 假人感四维提示词]] | realism | technique | verified | 把 AI 视频的僵硬、塑料、数码感拆成动作、光影、皮肤纹理和美学统一四个可控维度，用摄影语义替代笼统画面描述。 |
| [[20_domain_models/ai_generation_vfx/realism/anti_flawless_prompt_rewrite|反完美提示词改写]] | realism | technique | verified | 把 flawless、clean render、ultra smooth 这类完美词替换为可见摄影瑕疵和物理痕迹。 |
| [[20_domain_models/ai_generation_vfx/realism/fashion_portrait_texture_stack|时尚人像质感分层提示词]] | realism | technique | verified | 把脸部、五官、头发、眼神和摄影介质分开描述，避免 AI 时尚大片廉价假脸和头盔头。 |
| [[20_domain_models/ai_generation_vfx/realism/imperfection_texture_injection|瑕疵纹理注入]] | realism | technique | verified | 主动加入皮肤纹理、肤色不均、雀斑、毛孔和胶片颗粒，把 AI 的数字完美拉回真实摄影。 |
| [[20_domain_models/ai_generation_vfx/realism/physical_feedback_realism|物理反馈真实感]] | realism | technique | verified | 让人物动作对环境产生泥水飞溅、衣服被风吹动、水面涟漪等可见反馈。 |
| [[20_domain_models/ai_generation_vfx/realism/physical_imperfection_grain_realism|物理瑕疵颗粒真实感]] | realism | technique | verified | 用胶片颗粒、自然漏光、色散、轻微失焦等可控影像瑕疵打破 AI 默认的光滑塑料感。 |
| [[20_domain_models/ai_generation_vfx/realism/physiological_noise_texture|生理噪点稀释平滑算法]] | realism | technique | verified | 用毛孔、雀斑、黑眼圈、眼袋和不均匀肤色打破 AI 默认磨皮和平均脸。 |
| [[20_domain_models/ai_generation_vfx/realism/realism_prompt_stack_template|真实感提示词堆栈模板]] | realism | technique | verified | 用主体、场景、主动作、镜头、环境干扰、微动作、表情肢体和物理细节组成稳定的真实感提示词。 |
| [[20_domain_models/ai_generation_vfx/realism/skin_light_foreground_prompt_triage|人物真实感三类提示词排查]] | realism | technique | verified | 用光源词、面部细节词和前景遮挡词快速排查 AI 人物假感来源。 |
| [[20_domain_models/ai_generation_vfx/realism/skin_oil_specular_volume|皮肤油光镜面反射体积感]] | realism | technique | verified | 用 T 区油光和锐利高光重建脸部体积，让人像从扁平柔光变成真实受光表面。 |
| [[20_domain_models/ai_generation_vfx/realism/skin_texture_device_parameter_prompt|设备参数触发皮肤微纹理]] | realism | technique | verified | 用高规格摄影设备和分辨率参数触发模型保留毛孔、绒毛、肤色不均和织物细节，避免 AI 人像出现过度磨皮的塑料脸。 |
| [[20_domain_models/ai_generation_vfx/realism/skin_texture_micro_imperfection_prompting|皮肤纹理微瑕疵真实感]] | realism | technique | verified | 用毛孔、绒毛、细小肤色差和摄影级解析力保留皮肤微纹理，抵消 AI 默认磨皮和塑料脸。 |
| [[20_domain_models/ai_generation_vfx/realism/subsurface_skin_light|皮肤次表面散射真实感]] | realism | technique | verified | 把皮肤写成半透明的生物组织，通过耳垂、鼻尖、血色和微血管让光进入皮肤，而不是停在表面。 |
| [[20_domain_models/ai_generation_vfx/realism/真实毛孔保留法|真实毛孔保留法]] | realism | technique | verified | 在AI生成或后期处理中，刻意保留真实毛孔、细微皮肤纹理和自然红晕感，避免过度磨皮导致的塑料感或逃脆机（陶瓷娃娃般的虚假质感）。强调'有瑕疵的真实'比'完美的虚假'更具情绪感染力。 |
| [[20_domain_models/ai_generation_vfx/realism/颗粒灰度质感法|颗粒灰度质感法]] | realism | technique | verified | 通过保留光源颗粒和灰度噪点，营造胶片般的肃瀏感（肃穆而流动的美学气质），拒绝暴力降噪导致的过度干净和层次丢失。 |
| [[20_domain_models/ai_generation_vfx/schema/generation_control_prompt_schema|AI 生成控制 Schema：模型、素材角色、约束、失败诊断]] | schema | technique | verified | 把 AI 视频生成任务拆成模型选择、素材角色、提示词结构、约束词和失败诊断闭环。 |
| [[20_domain_models/ai_generation_vfx/tools/agent_video_director_skill|Agent 视频导演 Skill]] | tools | technique | verified | 把 Agent Skill 当作视频导演工作流使用，让模型先完成素材分析、镜头设计和提示词组装，再进入生成。 |
| [[20_domain_models/ai_generation_vfx/tools/flux2_klein_detail_enhancement|Flux2-Klein 细节增强写实流程]] | tools | technique | verified | 用图生图细节增强 LoRA 把手绘、3D 渲染或基础 AI 图转向更真实的摄影质感。 |
| [[20_domain_models/ai_generation_vfx/tools/realistic_skin_micro_detail_lora|真实皮肤微细节 LoRA]] | tools | technique | verified | 通过毛孔、绒毛、色斑、红血丝、油光和皮下色彩变化，降低 AI 人像塑料感。 |
| [[20_domain_models/ai_generation_vfx/tools/srpo_portrait_realism_workflow|SRPO 人物真实感增强工作流]] | tools | technique | verified | 用 SRPO 类模型和 ComfyUI 工作流增强 AI 人像的皮肤、头发和五官细节。 |
