# props_costume_makeup_hair

道具、服装、化妆、发型、饰品、状态连续性

## Source Queue

- [[20_domain_models/props_costume_makeup_hair/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/props_costume_makeup_hair/costume/dynamic_costume_breathing_texture|服装动态呼吸感]] | costume | technique | verified | 用褶皱、飘动、垂坠、叠压和织物纹理表现真实衣物受风、重力、动作影响的状态。 |
| [[20_domain_models/props_costume_makeup_hair/props/black_umbrella_dark_light_symbol|黑伞黑暗与光明符号]] | props | technique | verified | 把黑伞作为可开合的空间和符号道具，用黑色伞面压缩黑暗，再打开空间显露远处光明。 |
| [[20_domain_models/props_costume_makeup_hair/props/光线条件预设控制|光线条件预设控制]] | props | technique | verified | 在提示词中明确指定时间段和光线特征（黄昏暮光、正午强光等），利用特定光线方向强化运镜路径的立体感和材质表现 |
| [[20_domain_models/props_costume_makeup_hair/props/分屏对比验证法|分屏对比验证法]] | props | technique | verified | 采用上下分屏同时展示AI生成结果与真实参照/标注示意，直观验证运镜路径的执行精度，便于快速迭代调整提示词 |
| [[20_domain_models/props_costume_makeup_hair/props/前景压迫与空间层级重构|前景压迫与空间层级重构]] | props | technique | verified | 利用物理空间中的前景元素（桌角、门框、杯沿）形成对画面的侵入性构图，压缩人物的生存空间，制造视觉上的压迫感与窥视距离。这种'不够干净'的画面是对好莱坞经典构图的刻意违背。 |
| [[20_domain_models/props_costume_makeup_hair/props/动态模糊与运动匹配|动态模糊与运动匹配]] | props | technique | verified | 在提示词中指定运动模糊参数（如速度感、动态模糊强度），使AI生成的画面边缘模糊与轨迹速度匹配，增强真实航拍的高速飞行质感。 |
| [[20_domain_models/props_costume_makeup_hair/props/动态模糊控制|动态模糊控制]] | props | technique | verified | 根据运动速度调整模糊程度，平衡画面动感与清晰度 |
| [[20_domain_models/props_costume_makeup_hair/props/品牌信息清理与保留策略|品牌信息清理与保留策略]] | props | technique | verified | 去除多余第三方品牌信息避免侵权，同时预留可植入品牌方的空间。体现商业广告制作的专业意识。 |
| [[20_domain_models/props_costume_makeup_hair/props/品牌水印与专业标识植入|品牌水印与专业标识植入]] | props | technique | verified | 在画面角落持续放置'罐头Visuals'水印，既建立创作者品牌认知，又通过'影视工业感'的视觉暗示提升观众对AI生成内容的信任度和质感期待 |
| [[20_domain_models/props_costume_makeup_hair/props/多机位一致性校验|多机位一致性校验]] | props | technique | verified | 通过生成九宫格分镜图进行预审，在正式输出前检查各机位间的空间关系、物品位置、光影方向是否统一，提前发现并修正布局错乱或物品穿帮问题 |
| [[20_domain_models/props_costume_makeup_hair/props/影视级皮肤纹理模拟|影视级皮肤纹理模拟]] | props | technique | verified | 通过AI生成参数控制皮肤质感的真实度，包括毛孔可见性、光影下的细微起伏、情绪引起的面部充血（如眼尾泛红、鼻尖微红），避免过度磨平的塑料感。 |
| [[20_domain_models/props_costume_makeup_hair/props/微动作-小动作植入|微动作/小动作植入]] | props | technique | verified | 在人物动作提示词中增加特定的小动作细节，打破AI生成人物过于完美、僵硬的刻板印象 |
| [[20_domain_models/props_costume_makeup_hair/props/微表情时序编排|微表情时序编排]] | props | technique | verified | 将连续情绪拆解为可编码的时间序列，每个阶段标注具体的面部动作单元（AU）组合，如'眉毛内侧上扬（AU1）+ 眼睑收紧（AU7）= 痛苦压抑'，使AI按时间轴精确执行表演。 |
| [[20_domain_models/props_costume_makeup_hair/props/手持微动的呼吸感|手持微动的呼吸感]] | props | technique | verified | 在需要纪实感或情绪化的镜头中，加入'精微晃动''手持摄影'等描述，避免AI生成过度稳定的三脚架/稳定器质感，保留人的在场痕迹。 |
| [[20_domain_models/props_costume_makeup_hair/props/敏感信息主动规避|敏感信息主动规避]] | props | technique | verified | 人工审核并修改AI生成画面中的真实地区信息、第三方品牌等细节，确保合规。创作者判断高于AI输出。 |
| [[20_domain_models/props_costume_makeup_hair/props/数据流粒子剥落效果-data-stream-particle-dissipation|数据流粒子剥落效果（Data Stream Particle Dissipation）]] | props | technique | verified | 将数字实体的'物质性'表现为持续的不稳定状态——半透明身体中数据流不规则闪烁、局部剥落飘散，暗示虚拟存在的脆弱性与临时性。 |
| [[20_domain_models/props_costume_makeup_hair/props/方言口语化对白设计|方言口语化对白设计]] | props | technique | verified | 采用带有地域特征的口语化表达（字幕显示语音识别误差如'识派''皮酒''带文件'等，实际应为'实拍''啤酒''大容量'等），增强人物真实感和生活气息，掩盖AI生成人物口型可能的同步瑕疵 |
| [[20_domain_models/props_costume_makeup_hair/props/焦点转移-rack-focus|焦点转移（Rack Focus）]] | props | technique | verified | 有意识改变景深焦点，引导观众注意力转移 |
| [[20_domain_models/props_costume_makeup_hair/props/玻璃-水晶材质高光-glass-crystal-specular|玻璃/水晶材质高光（Glass/Crystal Specular）]] | props | technique | verified | 透明或半透明材质的边缘高光与内部折射，通过精确的光源位置和材质厚度描述，产生冷冽、科技感的未来主义视觉效果。 |
| [[20_domain_models/props_costume_makeup_hair/props/生理反应级细节拆解|生理反应级细节拆解]] | props | technique | verified | 将情绪分解为不可控的生理反应，而非可控的表演动作。重点描写瞳孔、鼻翼、嘴唇抖动等自主神经系统反应，这些细节人类演员难以精确控制，反而成为AI生成真实感的关键锚点。 |
| [[20_domain_models/props_costume_makeup_hair/props/画幅比例叙事|画幅比例叙事]] | props | technique | verified | 利用不同宽高比暗示内容性质或时代特征 |
| [[20_domain_models/props_costume_makeup_hair/props/画幅比例强制设定|画幅比例强制设定]] | props | technique | verified | 明确指定电影宽银幕画幅（2.35:1、2.39:1或更宽），作为电影感的底层框架，防止AI默认输出16:9或4:3的电视/监控质感。 |
| [[20_domain_models/props_costume_makeup_hair/props/皮肤微汗高光-skin-sweat-highlight|皮肤微汗高光（Skin Sweat Highlight）]] | props | technique | verified | 在人像提示词中指定皮肤表面的细腻微汗或油脂层，使额头、颧骨等部位产生真实的高光反射，增强人物的生命感和真实度。 |
| [[20_domain_models/props_costume_makeup_hair/props/积水倒影与湿表面反射-wet-surface-reflection|积水倒影与湿表面反射（Wet Surface Reflection）]] | props | technique | verified | 利用雨水积水的镜面反射复制并扭曲霓虹光源，扩展画面色彩层次与空间纵深感，同时'潮湿'作为赛博朋克的标志性气候特征强化氛围真实性。 |
| [[20_domain_models/props_costume_makeup_hair/props/空间方位精确描述法|空间方位精确描述法]] | props | technique | verified | 在提示词中加入明确的方位词和程度副词，建立面部动作的三维坐标系和强度刻度，避免AI的模糊解读。 |
| [[20_domain_models/props_costume_makeup_hair/props/穿帮预防性标注|穿帮预防性标注]] | props | technique | verified | 在生成前通过提示词主动约束易漂移元素（背景群演、道具位置、光影方向），并在预览阶段进行红圈标注式检查，建立'生成-检测-修正'的闭环。 |
| [[20_domain_models/props_costume_makeup_hair/props/表面湿润反射-wet-surface-reflection|表面湿润反射（Wet Surface Reflection）]] | props | technique | verified | 精确描述物体表面的湿润状态与反射特性，如雨后路面、微湿皮肤等，使材质正确'吃光'，产生真实的镜面或漫反射高光。 |
| [[20_domain_models/props_costume_makeup_hair/props/视角预选与批量输出|视角预选与批量输出]] | props | technique | verified | 在全景漫游模式下，先生成12个候选视角的场景图，再从中筛选满意的视角执行截图，实现批量化、高效率的场景图生产，同时保证空间一致性 |
| [[20_domain_models/props_costume_makeup_hair/props/角色一致性分区控制|角色一致性分区控制]] | props | technique | verified | 针对AI生成视频的核心难题——角色形象一致性，采用'单独资料分区+节点绑定'的工作流：为特定角色（如一家三口）建立独立参考图区域，通过节点锁定关联到对应生成模型 |
| [[20_domain_models/props_costume_makeup_hair/props/身体局部符号化|身体局部符号化]] | props | technique | verified | 把鞋、手、领带、戒指、腿部坐姿等身体局部转化为人物身份符号。局部不是装饰，而是角色气场的前置信息。 |
| [[20_domain_models/props_costume_makeup_hair/props/道具叙事|道具叙事]] | props | technique | verified | 用具有文化符号的道具传递角色背景，无需台词即可建立人物前史和权力关系。 |
| [[20_domain_models/props_costume_makeup_hair/props/音色参数精细化控制|音色参数精细化控制]] | props | technique | verified | 在合并长片段时，通过音调、质感、发音方式、气息等多维参数锁定角色声音特征，避免多段生成拼接时的音色跳变问题，与视觉稳定性形成通感统一。 |
| [[20_domain_models/props_costume_makeup_hair/props/首尾帧衔接控制|首尾帧衔接控制]] | props | technique | verified | 通过\"手尾排一张图\"（即首尾帧使用同一张图或相似构图）确保视频循环播放或片段衔接时的视觉连贯性，避免画面跳切。提示词中需明确标注首尾细节对应关系。 |
| [[20_domain_models/props_costume_makeup_hair/props/高分辨率皮肤纹理还原|高分辨率皮肤纹理还原]] | props | technique | verified | 通过在提示词中施加'8K超写实、100MP、哈苏一亿像素拍摄'等专业器材参数，强制AI保留皮肤纹理、毛孔、绒毛等微观细节，避免过度磨皮导致的塑料假人感。 |
| [[20_domain_models/props_costume_makeup_hair/props/高规格设备模拟真实皮肤纹理|高规格设备模拟真实皮肤纹理]] | props | technique | verified | 针对AI常见的磨皮过度、塑料脸问题，在提示词中植入'8K超写实、100MP、哈苏1亿像素拍摄'等高端摄影设备参数，强制AI渲染微观细节。核心目标是让皮肤纹理、毛孔、绒毛清晰可见，以摄影级的锐度对抗数字平滑。 |
| [[20_domain_models/props_costume_makeup_hair/schema/props_costume_makeup_hair_schema|道具服装妆发 Schema：身份、状态、连续性、动作功能]] | schema | technique | verified | 把道具、服装、妆发写成角色身份和镜头动作的约束，而不是只写外观形容词。 |
