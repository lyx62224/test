# lighting_color

光影、光源、光比、阴影、色温、色彩、调色

## Source Queue

- [[20_domain_models/lighting_color/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/lighting_color/color/palette_ratio_control|调色盘比例控制]] | color | technique | verified | 用 HEX 色号和占比约束画面主色、辅色和点缀色，让 AI 生图从色彩盲盒转向可控配色。 |
| [[20_domain_models/lighting_color/color/subject_centered_lighting_color_emotion|主体中心光影色彩情绪]] | color | technique | verified | 让光影和色彩围绕主体情绪设计，主体成为视觉中心，背景光色只做氛围支撑。 |
| [[20_domain_models/lighting_color/continuity/emotion_directed_lighting_focus|情绪导向的光影主体聚焦]] | continuity | technique | verified | 光影和色彩必须服务主体情绪，通过主体暖光、背景弱化和冷暖对比避免环境光抢走注意力。 |
| [[20_domain_models/lighting_color/continuity/lighting_inconsistency_check|光影不统一检查]] | continuity | technique | verified | 检查主光方向、阴影、光色和主体背景是否处在同一个光环境中。 |
| [[20_domain_models/lighting_color/continuity/光影一致性控制|光影一致性控制]] | continuity | technique | verified | 将光的方向作为核心锚点之一，确保不同镜头间光源位置、色温、强度的一致性，这是观众判断空间同一性的关键潜在线索。 |
| [[20_domain_models/lighting_color/light_direction/backlight_silhouette_hero_mystery|逆光剪影的英雄与神秘感]] | light_direction | technique | verified | 把光源放在主体身后形成边缘轮廓，让人物从背景中跳出，同时保留身份和情绪悬念。 |
| [[20_domain_models/lighting_color/light_direction/directional_hard_light_for_realism|方向硬光压掉 AI 柔光感]] | light_direction | technique | verified | 用侧光、局部光、方向光或直闪替代全局柔光，让人物和空间重新出现立体阴影。 |
| [[20_domain_models/lighting_color/light_direction/directional_split_light_emotional_order|方向性分割光建立明暗秩序]] | light_direction | technique | verified | 用侧后上方强主光把人物和空间切成明确明暗两区，暗部保留轮廓材质，形成戏剧张力和心理深度。 |
| [[20_domain_models/lighting_color/light_direction/hard_shadow_noir_projection|硬光长影黑色电影投射]] | light_direction | technique | verified | 用边缘锋利的硬光把人物影子拉长投到墙面或地面，制造黑色电影式危险感和心理压迫。 |
| [[20_domain_models/lighting_color/light_direction/low_angle_uplight_authority|低角度仰射光制造威严]] | light_direction | technique | verified | 让光从下方或低处打向人物，配合低机位和巨大投影，制造不可直视的压迫。 |
| [[20_domain_models/lighting_color/light_direction/rembrandt_character_depth|伦勃朗光塑造复杂角色]] | light_direction | technique | verified | 用暗侧三角亮区和克制明暗对比，让人物显得有经历、有谋略、有心理层次。 |
| [[20_domain_models/lighting_color/light_direction/rim_light_mastermind|轮廓光塑造幕后操盘者]] | light_direction | technique | verified | 只勾亮肩部和脸部边缘，把主体大部分留在黑暗中，制造隐藏信息和控制感。 |
| [[20_domain_models/lighting_color/light_direction/side_light_inner_conflict|侧光表现内心冲突]] | light_direction | technique | verified | 用一半脸入光、一半脸入影的明暗分割，表达选择、对立、秘密和心理拉扯。 |
| [[20_domain_models/lighting_color/light_direction/skin_specular_realism|皮肤非均匀高光真实感]] | light_direction | technique | verified | 让皮肤高光受油脂、毛孔、骨骼和光源方向影响，避免脸部像均匀塑料面。 |
| [[20_domain_models/lighting_color/light_direction/slit_light_hidden_control|窄缝切割光制造暗处掌控]] | light_direction | technique | verified | 只让一条光切过眼睛或半张脸，其他部分隐藏在阴影里，制造不安、监视和控制感。 |
| [[20_domain_models/lighting_color/light_direction/symbolic_chiaroscuro_storytelling|象征性明暗叙事]] | light_direction | technique | verified | 让人物处在光与暗的交界处，用受光对象和阴影比例表达主题立场、道德模糊和情绪重量。 |
| [[20_domain_models/lighting_color/light_direction/top_light_authority|顶光塑造权力压迫]] | light_direction | technique | verified | 用头顶硬光和深眼窝阴影隐藏表情，让人物显得冷峻、危险、掌控全局。 |
| [[20_domain_models/lighting_color/light_direction/translucent_natural_light_prompting|通透自然光与发丝边缘高光]] | light_direction | technique | verified | 把笼统阳光拆成光源性质、方向、边缘高光、眼部细节和柔和明暗过渡，建立商业摄影式通透真人感。 |
| [[20_domain_models/lighting_color/light_direction/underlighting_horror_abnormality|底光制造反常恐怖感]] | light_direction | technique | verified | 让光从下往上照人物，打破日常光线经验，制造怪异、失控和威胁。 |
| [[20_domain_models/lighting_color/light_direction/volumetric_tyndall_scale|丁达尔光强化空间尺度]] | light_direction | technique | verified | 用可见光束、尘埃和雾气让空间有体积，适合神殿、教堂、废墟和森林的史诗感。 |
| [[20_domain_models/lighting_color/light_direction/伦勃朗布光-rembrandt-lighting|伦勃朗布光（Rembrandt Lighting）]] | light_direction | technique | verified | 单侧主光以约45度角照射人物面部，在阴影侧脸颊形成标志性三角形光斑，创造戏剧性明暗对比与心理深度。AI生成时需精确控制光源方向与强度参数。 |
| [[20_domain_models/lighting_color/light_direction/伦勃朗式布光-rembrandt-lighting|伦勃朗式布光（Rembrandt Lighting）]] | light_direction | technique | verified | 采用单一方向性强光源从人物侧上方45度角照射，在面部背光侧形成标志性的三角形光斑。通过首帧到尾帧的光线扫动变化，制造时间流动感与戏剧张力。适用于营造沉静、专注、内省的情绪氛围。 |
| [[20_domain_models/lighting_color/light_direction/体积光与烟雾氛围-volumetric-lighting-with-haze|体积光与烟雾氛围（Volumetric Lighting with Haze）]] | light_direction | technique | verified | 在光束路径中引入烟雾或尘埃粒子，使不可见光变为可见的'实体'，强化空间深度与神秘氛围。AI生成需叠加大气散射（atmospheric scattering）参数。 |
| [[20_domain_models/lighting_color/light_direction/侧逆光轮廓勾勒-rim-lighting-kicker-light|侧逆光轮廓勾勒（Rim Lighting / Kicker Light）]] | light_direction | technique | verified | 光源置于人物侧后方，形成强烈的明暗对比，在深色背景中勾勒出面部轮廓线。这种布光分离主体与背景，强调面部立体感和肤质纹理，同时隐藏部分面部细节制造神秘感，是电影级人物特写的经典手法。 |
| [[20_domain_models/lighting_color/light_direction/冷色调情绪光-cool-color-temperature-for-mood|冷色调情绪光（Cool Color Temperature for Mood）]] | light_direction | technique | verified | 采用青灰色调的冷光源营造压抑、疏离或心理惊悚的氛围。低色温光与人物情绪状态形成呼应，增强画面的情绪传达力，常见于文艺片和心理惊悚片的视觉风格。 |
| [[20_domain_models/lighting_color/light_direction/动态光影扫动-light-sweep|动态光影扫动（Light Sweep）]] | light_direction | technique | verified | 利用AI视频生成的首尾帧功能，设定光源位置的变化轨迹，使光线在画面中产生扫动效果。这种方法模拟了自然光随时间变化或人工光源移动的效果，增强画面的时间维度与电影叙事感。 |
| [[20_domain_models/lighting_color/light_direction/动态光源变化法|动态光源变化法]] | light_direction | technique | verified | 光源并非静止不变，而是随画面叙事产生连续变化，增强时间流动感和情绪张力。 |
| [[20_domain_models/lighting_color/light_direction/多光源叠加法|多光源叠加法]] | light_direction | technique | verified | 画面光源要有连续变化，叠加三种以上光源：头顶光（勾勒轮廓）、发丝光（分离主体与背景）、侧光（塑造体积感），避免单一平衡的冷峻光造成的平面感。 |
| [[20_domain_models/lighting_color/light_direction/大光比模拟自然光-发丝与轮廓高光|大光比模拟自然光——发丝与轮廓高光]] | light_direction | technique | verified | 摒弃简单的'sunlight/阳光'关键词，明确光源性质为'大光比自然光从侧上方照射'。重点控制三个区域：发丝边缘的透光高光、面部轮廓的亮边、以及眼神光的保留。避免暗部死黑，通过柔和的明暗过渡塑造商业大片的立体感。 |
| [[20_domain_models/lighting_color/light_direction/百叶窗投影光影-venetian-blind-lighting|百叶窗投影光影（Venetian Blind Lighting）]] | light_direction | technique | verified | 利用百叶窗作为物理遮光器，将连续光源切割为平行条纹状光束，投射于人物与环境表面，营造囚禁感、监视感与黑色电影特有的宿命氛围。 |
| [[20_domain_models/lighting_color/light_direction/硬光-hard-light-应用|硬光（Hard Light）应用]] | light_direction | technique | verified | 通过提示词指定强烈的直射光源，产生边缘锐利的深黑色阴影，适用于营造硬汉、悬疑、紧张等戏剧张力氛围。AI默认输出的大平光缺乏质感，必须明确指令光质。 |
| [[20_domain_models/lighting_color/light_direction/软光-soft-light-应用|软光（Soft Light）应用]] | light_direction | technique | verified | 通过提示词指定巨大的柔光箱或漫射光源，使光影边缘如奶油般丝滑过渡，模糊真假界限，适用于美人像、温馨、梦幻等柔和氛围。 |
| [[20_domain_models/lighting_color/light_formula/backlight_soft_rim_glow_formula|柔逆光发丝轮廓公式]] | light_formula | technique | draft | 用暖色柔逆光在发丝、肩膀和侧脸边缘形成发光轮廓，制造梦幻、温柔、浪漫的人像氛围。 |
| [[20_domain_models/lighting_color/light_formula/bottom_cold_horror_light_formula|冷色底光恐怖人像公式]] | light_formula | technique | draft | 用从下往上的冷色光打破自然受光经验，扭曲面部结构，制造怪异、惊悚和不安。 |
| [[20_domain_models/lighting_color/light_formula/golden_hour_backlight_formula|黄金时刻逆光轮廓公式]] | light_formula | technique | draft | 用夕阳逆光、剪影和金色边缘光制造梦幻、怀旧、浪漫的人物或麦田氛围。 |
| [[20_domain_models/lighting_color/light_formula/hard_overhead_cold_noir_formula|冷峻硬顶光夜街公式]] | light_formula | technique | draft | 用雨夜街头的硬顶光制造肩部高光、深面部阴影和冷色黑色电影质感。 |
| [[20_domain_models/lighting_color/light_formula/rembrandt_chiaroscuro_formula|伦勃朗明暗法肖像公式]] | light_formula | technique | draft | 用侧上方主光、暗侧三角光和明暗对照塑造古典、深沉、有故事的人物肖像。 |
| [[20_domain_models/lighting_color/light_formula/side_hard_split_light_formula|侧硬光分割人像公式]] | light_formula | technique | draft | 用刺眼侧硬光切开人物面部明暗，突出粗粝皮肤、坚毅状态和戏剧冲突。 |
| [[20_domain_models/lighting_color/light_formula/top_lighting_noir_formula|顶光黑色电影布光公式]] | light_formula | technique | draft | 用窄束顶光、强硬阴影和黑色背景制造压抑、神秘、难以读懂的人物气氛。 |
| [[20_domain_models/lighting_color/light_formula/tyndall_volumetric_god_rays_formula|丁达尔体积光束公式]] | light_formula | technique | draft | 用尘埃、雾气和可见光束把空间变成有体积的叙事场，制造神秘、压迫或神圣感。 |
| [[20_domain_models/lighting_color/light_formula/venetian_blind_hard_light_formula|百叶窗硬光条纹公式]] | light_formula | technique | draft | 用百叶窗或狭缝切割硬光，在人物脸上形成条纹阴影，制造黑色电影、悬疑和幽闭感。 |
| [[20_domain_models/lighting_color/light_formula/window_side_light_formula|窗边侧光立体人像公式]] | light_formula | technique | draft | 用自然窗光从侧面照亮半张脸，形成清晰明暗交界和立体人像层次。 |
| [[20_domain_models/lighting_color/light_quality/hard_light_aggression|硬光增加攻击性]] | light_quality | technique | verified | 用锐利阴影和高对比强调肌肉、轮廓和压力，适合对抗、竞技、危险人物。 |
| [[20_domain_models/lighting_color/light_quality/soft_light_emotional_warmth|柔光营造情感温度]] | light_quality | technique | verified | 用大面积扩散光和浅阴影降低攻击性，塑造陪伴、疗愈、回忆和亲密关系。 |
| [[20_domain_models/lighting_color/portrait/butterfly_light_protagonist_aura|蝴蝶光塑造主角光环]] | portrait | technique | verified | 用正前上方光源和鼻下蝴蝶阴影，让人物显得精致、贵气、被聚光灯选中。 |
| [[20_domain_models/lighting_color/schema/lighting_color_prompt_schema|光影色彩 Schema：光源、方向、光质、光比、色温、叙事功能]] | schema | technique | verified | 把光影从“电影感”拆成可生成字段，并明确它如何改变空间、人物和情绪。 |
