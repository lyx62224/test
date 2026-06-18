# scene_space

场景、空间、动线、空间压迫、遮挡、环境逻辑

## Source Queue

- [[20_domain_models/scene_space/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/scene_space/environment/720度全景图空间漫游法|720度全景图空间漫游法]] | environment | technique | verified | 让AI生成720度全景图，通过鼠标拖动实现类似线上VR看房的空间漫游效果，自由查看整个房间的三维布局，从中选取满意的视角截图作为场景图，获得大广角的空间纵深感 |
| [[20_domain_models/scene_space/environment/ai生成案例作为视觉锚点|AI生成案例作为视觉锚点]] | environment | technique | verified | 以高质量AI生成图像替代传统示意图，既证明观点又展示应用效果。开篇的赛博朋克武士拔刀场景（疑似亚索同人）立即建立'AI生成内容可达到电影级品质'的认知基准，后续机械僧人系列则统一在'科技+佛学'的美学框架下，形成视觉品牌识别。 |
| [[20_domain_models/scene_space/environment/ai辅助前景元素选择|AI辅助前景元素选择]] | environment | technique | verified | 当创作者难以判断何种前景适合当前场景时，可直接询问AI（如ChatGPT、Claude等）获取建议，将场景描述输入后请求'推荐能增强空间感的前景元素'，再将建议整合入视频生成提示词。 |
| [[20_domain_models/scene_space/environment/atmospheric_particle_occlusion|氛围颗粒空气厚度]] | environment | technique | verified | 用尘埃、水汽、蒸汽、雪花、哈气和反光界面让空气成为可见介质，解决 AI 画面过净、过平、像真空的问题。 |
| [[20_domain_models/scene_space/environment/dialogue_background_emotional_reinforcement|对话背景情绪强化]] | environment | technique | verified | 在对话镜头里用背景事件、环境危险和空间信息强化台词情绪，让对话不只靠人物说话推进。 |
| [[20_domain_models/scene_space/environment/dynamic_environment_interference_system|动态环境干扰系统]] | environment | technique | verified | 用风、光影跳动、发丝衣角运动、雨滴雪花等环境物理交互，让人物不再像贴在静态背景上。 |
| [[20_domain_models/scene_space/environment/object_presence_interference_control|客体存在感与干扰控制]] | environment | technique | verified | 给背景客体和互动客体分别定规矩，让它们服务主体，而不是成为新的画面重点。 |
| [[20_domain_models/scene_space/environment/umbrella_space_compression_release|黑伞空间压缩与释放]] | environment | technique | verified | 先用推进把开阔空间压进黑伞，再通过开伞动作释放远景和光源，让空间变化兑现前镜头。 |
| [[20_domain_models/scene_space/environment/unseen_dark_field_threat|未被角色看见的黑暗威胁空间]] | environment | technique | verified | 把危险放在角色未察觉但观众可感知的黑暗区域，用模糊轮廓和空间留存制造关切。 |
| [[20_domain_models/scene_space/environment/丁达尔效应-tyndall-effect-god-rays|丁达尔效应（Tyndall Effect / God Rays）]] | environment | technique | verified | 特定环境介质技巧，阳光穿过树冠等遮挡物时，在含微粒空气中形成清晰可见的光路，是'让光线有了实体'的关键视觉手法。 |
| [[20_domain_models/scene_space/environment/三四线城市市井场景还原|三四线城市市井场景还原]] | environment | technique | verified | 精准定位目标用户群体的生活场景，选择具有地域特征和社会阶层标识的视觉元素：街边小超市、面馆招牌、堆放的纸箱货物、电动车等，建立观众的身份认同 |
| [[20_domain_models/scene_space/environment/产品功能场景化植入|产品功能场景化植入]] | environment | technique | verified | 将汽车容量参数转化为具体的生活困境解决方案，通过'拉货装不下→换大车解决'的情节，让产品功能自然融入叙事而非生硬参数罗列 |
| [[20_domain_models/scene_space/environment/光影戏剧化设计|光影戏剧化设计]] | environment | technique | verified | 主动设计光源位置与性质，用逆光、轮廓光、局部照明等制造戏剧性，而非依赖环境光。明确写出光源方向与效果，避免AI生成平淡的均匀照明。 |
| [[20_domain_models/scene_space/environment/光影氛围分层|光影氛围分层]] | environment | technique | verified | 通过主光、侧光、逆光、环境反射光的多层控制，在暗调场景中保留层次，避免AI画面变成平光或塑料感。 |
| [[20_domain_models/scene_space/environment/光影氛围设定|光影氛围设定]] | environment | technique | verified | 利用特定光源方向和性质定义场景情绪基调 |
| [[20_domain_models/scene_space/environment/全局俯视图先行法|全局俯视图先行法]] | environment | technique | verified | 先让AI基于参考图生成全局俯视场景图，建立完整的空间关系和布局结构，再以此为基础生成多机位分镜，确保各角度画面中的物品位置、空间结构保持一致，避免布局错乱和物品穿帮 |
| [[20_domain_models/scene_space/environment/全景图素材库法|全景图素材库法]] | environment | technique | verified | 生成一张全景图作为素材库而非最终画面，从中裁切所需视角，而非直接截图使用。需进行透视调整和光影调整后再融入人物，避免直接截图导致的扭曲问题。 |
| [[20_domain_models/scene_space/environment/冷暖对冲色温叙事|冷暖对冲色温叙事]] | environment | technique | verified | 利用光源色温的冷暖对比暗示角色内心冲突：冷调（青绿）代表压抑、理性或外界压力，暖调（金黄/灯笼光）代表情感、记忆或内在温度。两者交织形成视觉化的情绪张力。 |
| [[20_domain_models/scene_space/environment/分层景深构建|分层景深构建]] | environment | technique | verified | 通过前景、中景、背景三层元素构建空间深度，增强画面立体感 |
| [[20_domain_models/scene_space/environment/前景遮挡-背景虚化构建空间纵深|前景遮挡+背景虚化构建空间纵深]] | environment | technique | verified | 通过在提示词中明确添加前景遮挡物（Foreground Occlusion）和大光圈浅景深（Shallow Depth of Field），打破AI生成画面常见的'平面贴图感'，创造真实的三维空间错觉。前景元素不仅增加层次，还能引导视线、暗示摄影机与主体的物理距离。 |
| [[20_domain_models/scene_space/environment/动态主体与静态环境的对比构图|动态主体与静态环境的对比构图]] | environment | technique | verified | 将高动态主体（喷火表演）置于开阔静态环境中，通过动静对比强化视觉焦点，同时为AI提供明确的运动跟踪目标 |
| [[20_domain_models/scene_space/environment/同场景对话合并法|同场景对话合并法]] | environment | technique | verified | 将同一空间内人物走位不变的多段对话剧情合并为一段提示词，一次性生成，避免分镜头多次生成导致的人物位置漂移问题。核心原理是利用AI视频生成工具对连续叙事的内在一致性约束，通过延长单段时长来锁定人物空间关系。 |
| [[20_domain_models/scene_space/environment/地标性建筑作为运镜锚点|地标性建筑作为运镜锚点]] | environment | technique | verified | 选择具有强烈几何特征和认知度的地标建筑（如广州塔）作为视觉锚点，利用其独特的形态结构引导观众视线，增强运镜的路径可读性和视觉记忆点 |
| [[20_domain_models/scene_space/environment/地标性航拍构图|地标性航拍构图]] | environment | technique | verified | 选择具有强烈空间纵深感与标志性建筑的航拍图片作为底图，确保AI生成时空间结构稳定。优先选择包含河流、道路等线性引导元素的城市景观，便于轨迹方向与画面透视匹配。 |
| [[20_domain_models/scene_space/environment/场景信息预埋设计|场景信息预埋设计]] | environment | technique | verified | 在单张概念图中提前植入多层叙事信息：人物关系、矛盾冲突、环境背景、产品关联。让画面自己\"讲故事\"。 |
| [[20_domain_models/scene_space/environment/复古胶片边框的信息层级|复古胶片边框的信息层级]] | environment | technique | verified | 使用圆角黑边画框、轻微颗粒感、暗角效果构建复古放映质感，将教学界面与案例画面进行风格统一。此处理既掩盖AI生成图像可能的细节瑕疵，又赋予知识内容'档案文献'的权威感，同时通过边框限定视线聚焦中心信息区。 |
| [[20_domain_models/scene_space/environment/大光圈自然光模拟|大光圈自然光模拟]] | environment | technique | verified | 明确光源性质与方向，采用'大光圈模拟自然光'替代笼统的'阳光'描述，指定光源从侧上方照射，重点勾勒发丝和人物左边缘的高光亮边，同时确保眼部有细节不死黑，通过柔和的明暗过渡塑造商业大片的立体感。 |
| [[20_domain_models/scene_space/environment/大结构锚定法|大结构锚定法]] | environment | technique | verified | 大场景无法避免细节变化，核心是保证空间布局、光的方向、大的物体位置等宏观结构一致，让观众感知为同一空间。 |
| [[20_domain_models/scene_space/environment/宏大尺度对比构图|宏大尺度对比构图]] | environment | technique | verified | 通过人物与巨型建筑/自然景观的并置，建立悬殊的比例关系，触发观者的敬畏感（Sublime）。常见公式：人物置于画面下方1/3或边缘，巨型结构占据中心或上方，形成视觉压迫与心理震撼。 |
| [[20_domain_models/scene_space/environment/情绪转折场景对比设计|情绪转折场景对比设计]] | environment | technique | verified | 通过场景环境和光线色调的剧烈对比，外化人物心理变化和情节转折：从压抑的争吵街道转向温馨的车内黄昏，完成从冲突到和解的叙事弧线 |
| [[20_domain_models/scene_space/environment/时代与风格锚定|时代与风格锚定]] | environment | technique | verified | 通过标志性视觉元素快速建立故事时空背景 |
| [[20_domain_models/scene_space/environment/极薄柔光滤镜叠加|极薄柔光滤镜叠加]] | environment | technique | verified | 在基础清晰风格上叠加'极薄的柔光效果'，消除数码感的锐利边缘，模拟胶片或日历风格的温润质感，使人物呈现柔和无攻击性的视觉气质。 |
| [[20_domain_models/scene_space/environment/浅景深走廊背景的空间隐喻|浅景深走廊背景的空间隐喻]] | environment | technique | verified | 反复使用模糊的室内走廊作为文字卡背景，其纵深感暗示'知识的深度探索'，散景光斑提供视觉呼吸点避免单调，浅景深确保文字可读性。走廊的'通道'意象与视频'打破认知通道、建立新路径'的主题形成潜意识呼应。 |
| [[20_domain_models/scene_space/environment/海量战术试探法|海量战术试探法]] | environment | technique | verified | 通过反复调试提示词、大量生成测试来找到理想的美术基调图，而非一次性生成完美结果。强调AI生成需要人工迭代筛选。 |
| [[20_domain_models/scene_space/environment/物件主导的视觉权重重置|物件主导的视觉权重重置]] | environment | technique | verified | 颠覆传统人物中心的构图法则，将日常物件（汉堡、点唱机、车辆、马克杯等）提升为叙事的视觉主导，人物反而退居边缘或背景。通过前景压迫、浅景深聚焦等手法，让'物'获得主体性，承载情绪与符号意义。 |
| [[20_domain_models/scene_space/environment/环境介质-atmospheric-medium-运用|环境介质（Atmospheric Medium）运用]] | environment | technique | verified | 在提示词中加入空气中的微粒介质（薄雾、灰尘、烟雾、雨雾、水汽），模拟真实空气中的微尘和水气，使光线具有实体感，增强画面的空间层次与呼吸感。 |
| [[20_domain_models/scene_space/environment/环境元素密集化|环境元素密集化]] | environment | technique | verified | 在场景描述中增加更多符合真实世界的细节元素，如车灯、路牌、人群动态等，让画面'更加借劲于真实时间' |
| [[20_domain_models/scene_space/environment/环境元素的情绪隐喻|环境元素的情绪隐喻]] | environment | technique | verified | 选择具有文化符号意义的场景元素，通过其物理特性（如竹子的挺拔/脆弱、花的盛开/凋零）映射角色心理状态，同时利用景深控制使其在虚实之间若隐若现。 |
| [[20_domain_models/scene_space/environment/真实感与干净度的平衡|真实感与干净度的平衡]] | environment | technique | verified | 在画面物料处理上寻找介于\"真实粗糙\"和\"广告干净\"之间的平衡点，避免过度美化导致塑料感，或过度写实导致杂乱。 |
| [[20_domain_models/scene_space/environment/符号化空间布局|符号化空间布局]] | environment | technique | verified | 通过场景中元素的空间关系传递隐喻：雕像代表理想化的正义，光束代表法律的力量，而人物的位置与受光状态揭示其与现实法律体系的复杂关系。 |
| [[20_domain_models/scene_space/environment/类型化场景符号|类型化场景符号]] | environment | technique | verified | 运用具有明确文化指向的视觉符号快速建立场景认知与情感基调。如校园场景中的白衬衫校服、课桌椅、窗帘等元素， instantly 唤起青春、纯真、暗恋等情感联想。 |
| [[20_domain_models/scene_space/environment/类型片场景符号化|类型片场景符号化]] | environment | technique | verified | 直接调用成熟影视类型的视觉符号系统，降低观众认知成本，同时提升AI生成可控性。探险/盗墓类型：古埃及/玛雅遗迹、火把、藤蔓、象形文字；户外极限类型：岩壁、登山装备、自然光。 |
| [[20_domain_models/scene_space/environment/类型片场景符号建立人物地位|类型片场景符号建立人物地位]] | environment | technique | verified | 用欧式豪华庄园、黑色轿车、黑衣安保、壁炉书房、水晶威士忌杯等场景符号，在角色完整露面前先暗示身份和权力等级。 |
| [[20_domain_models/scene_space/environment/类型片环境编码|类型片环境编码]] | environment | technique | verified | 通过特定空间原型激活AI的类型片数据库，利用走廊、雨夜街道、汽车后备箱等具有强烈电影史记忆的场景，降低AI的理解成本，提高风格一致性。 |
| [[20_domain_models/scene_space/environment/细节主动弱化法|细节主动弱化法]] | environment | technique | verified | 通过减少复杂纹理、增加景深、加入轻微运动等方式主动弱化细节，使观众注意力集中于大结构，忽略不可避免的AI细节变化。 |
| [[20_domain_models/scene_space/environment/赛博朋克废土美学-cyberpunk-wasteland-aesthetic|赛博朋克废土美学（Cyberpunk Wasteland Aesthetic）]] | environment | technique | verified | 融合'高科技-低生活'核心矛盾，以霓虹数据流代表技术异化，以物理废墟呈现文明衰败，通过文化符号的错位拼贴（如传统艺伎与数字幽灵）制造认知冲突。 |
| [[20_domain_models/scene_space/environment/走位幅度判定标准|走位幅度判定标准]] | environment | technique | verified | 建立明确的合并阈值：单段15-25秒为安全区间，判定依据为'对话互动+无大幅度走位'。超过则需拆分，不足15秒则不宜继续合并后续剧情，避免信息过载导致生成质量下降。 |
| [[20_domain_models/scene_space/environment/逆光剪影与轮廓光运用|逆光剪影与轮廓光运用]] | environment | technique | verified | 将主体置于光源与摄影机之间，通过极端光比消除表面细节，仅保留轮廓形态。侧逆光可勾勒山体、人物边缘；正面逆光可制造完全剪影。适用于强化形态美感、隐藏AI生成瑕疵、营造神秘或崇高情绪。 |
| [[20_domain_models/scene_space/environment/透视与光影二次校准|透视与光影二次校准]] | environment | technique | verified | 确定视角后，必须进行透视调整和光影调整，再将人物融入场景，不能直接使用AI生成的全景图作为最终输出。 |
| [[20_domain_models/scene_space/environment/高对比度环境构建|高对比度环境构建]] | environment | technique | verified | 通过控制场景的整体明暗分布，创造低照度、高反差的环境条件。深色调背景与局部强光形成对比，使主体从环境中凸显，同时保留足够的阴影细节以维持画面层次。 |
| [[20_domain_models/scene_space/environment/高饱和撞色与风格化空间建构|高饱和撞色与风格化空间建构]] | environment | technique | verified | 通过极端的色彩对比（如黄黑、红黑）和高度风格化的空间类型（日式庭院、美式复古餐厅、霓虹酒吧），建立超越现实的戏剧化场景。色彩不仅是装饰，更是叙事冲突的视觉外化。 |
| [[20_domain_models/scene_space/environment/黑色电影-film-noir-美学移植|黑色电影（Film Noir）美学移植]] | environment | technique | verified | 将经典黑色电影的高反差低调照明、压抑氛围、道德模糊主题融入AI生成图像，通过特定视觉符号（法庭、法槌、蒙尘雕像）建立类型片认知。 |
| [[20_domain_models/scene_space/environment/黑色电影空间建构-noir-space-construction|黑色电影空间建构（Noir Space Construction）]] | environment | technique | verified | 通过高反差黑白对比、封闭压抑的室内空间、单一硬光源与阴影主导构图，构建充满心理悬疑的视觉场域。色彩控制为去饱和或单色调。 |
| [[20_domain_models/scene_space/environment_foreground_interference|环境前景干扰融入真实空间]] | environment_interaction | technique | verified | 在镜头与主体之间加入路人、雨滴、窗帘、玻璃反光等合理干扰，让主体不再像贴在背景上。 |
| [[20_domain_models/scene_space/horror/looping_space_trap|鬼打墙式空间陷阱]] | horror | technique | verified | 用重复、反转和走不出去的空间逻辑，制造角色无法离开同一区域的心理压力。 |
| [[20_domain_models/scene_space/schema/scene_space_prompt_schema|场景空间 Schema：前中后景、动线、遮挡、空间压力]] | schema | technique | verified | 把场景写成可导航的空间结构：层次、入口、动线、遮挡、压迫方向和环境反馈。 |
| [[20_domain_models/scene_space/spatial_consistency/anchored_subject_viewpoint_shift|锚定主体变视角法]] | spatial_consistency | technique | verified | 用一张基准图锁定人物动作、位置和空间关系，只改变镜头角度，生成场景一致的多角度图。 |
| [[20_domain_models/scene_space/spatial_consistency/constraint_first_viewpoint_instruction|约束优先变视角指令]] | spatial_consistency | technique | verified | 用“保持锁定元素不变，改变可变元素”的句式，把不可变约束前置，降低变视角生成时的空间漂移。 |
| [[20_domain_models/scene_space/spatial_consistency/line_frame_position_locking|线框标记固定站位法]] | spatial_consistency | technique | verified | 在参考图上用彩色线框直接标记人物位置，比只写左右方位更能稳定正反打和多人物场景的空间关系。 |
| [[20_domain_models/scene_space/spatial_consistency/perceptual_scene_consistency|感知场景一致性]] | spatial_consistency | concept | verified | AI 视频多镜头场景一致性不追求细节完全复刻，而是让观众持续感到这是同一个空间。 |
| [[20_domain_models/scene_space/spatial_consistency/scene_consistency_diagnostic_repair|场景一致性检查修复]] | spatial_consistency | checklist | verified | 用空间锚点、人物关系、状态锁、轴线、道具和光源逐项诊断多镜头视频漂移，并给出可回填到 prompt 的修复指令。 |
| [[20_domain_models/scene_space/spatial_consistency/主动弱化细节法|主动弱化细节法]] | spatial_consistency | technique | verified | 通过减少复杂纹理、增加景深模糊、添加轻微运动等方式，主动降低细节清晰度，使观众无法察觉AI生成中的细节变化。利用人眼对模糊和运动中的场景宽容度更高的特点。 |
| [[20_domain_models/scene_space/spatial_consistency/九宫格分镜生成法|九宫格分镜生成法]] | spatial_consistency | technique | verified | 从一张主场景图一次性扩展出 3x3 九张同空间空镜头，按需裁切为多镜头背景，降低反复抽卡导致的场景漂移。 |
| [[20_domain_models/scene_space/spatial_consistency/四方位视角扩展法|四方位视角扩展法]] | spatial_consistency | technique | verified | 从一张主场景图生成东、南、西、北四个水平视角，建立同一空间的方向认知，适合做多机位场景参考。 |
| [[20_domain_models/scene_space/spatial_consistency/大场景结构锚定法|大场景结构锚定法]] | spatial_consistency | technique | verified | 针对大场景，放弃追求细节完全一致，转而确保'大结构'稳定：空间布局、光的方向、大物体位置保持不变。接受细节变化，但通过控制核心结构元素维持空间认知连续性。 |
| [[20_domain_models/scene_space/spatial_consistency/小场景全景图切片法|小场景全景图切片法]] | spatial_consistency | technique | verified | 针对小场景，先生成一张全景图作为'素材库'而非最终画面，确定视角后进行裁切，再单独生成人物并融合进去。关键在于将全景图视为空间参考而非直接使用，避免直接截图加人导致的透视扭曲。 |
| [[20_domain_models/scene_space/spatial_consistency/纯提示词九宫格法-无平台依赖|纯提示词九宫格法（无平台依赖）]] | spatial_consistency | technique | verified | 不用 LibTV 专用功能时，用结构化提示词要求模型生成同一空间、同一时间段、同一事件的 3x3 空镜头。 |
