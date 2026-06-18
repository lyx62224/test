# cinematography

景别、镜头、焦段、构图、机位、景深、对焦、曝光

## Source Queue

- [[20_domain_models/cinematography/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/cinematography/animation/cinematic_space_for_animation|动画画面的电影空间感]] | animation | technique | verified | 动画风格不等于平面卡通，仍需要可信空间、镜头透视、体积光和场景深度。 |
| [[20_domain_models/cinematography/camera_movement/action_intensity_camera_stability_rule|动作强度决定镜头稳定度]] | camera_movement | technique | verified | 主体动作越强，镜头越要稳定；主体动作越弱，镜头才可以承担情绪推进。 |
| [[20_domain_models/cinematography/camera_movement/ai_video_camera_movement_failure_checklist|AI视频运镜失败检查表]] | camera_movement | technique | verified | 检查运镜是否缺少目的、运动过载、空间锚点丢失、动作不可读或与情绪方向冲突。 |
| [[20_domain_models/cinematography/camera_movement/back_follow_side_face_reveal|背面跟拍侧脸揭示]] | camera_movement | technique | verified | 先跟随人物背影穿过环境，再缓慢上升或横向扫描到侧脸，用不露脸的时间制造神秘感。 |
| [[20_domain_models/cinematography/camera_movement/back_to_face_three_stage_reveal|背影到正面三段式揭示]] | camera_movement | technique | verified | 先用背影或遮挡藏住身份，再通过环绕、位移或上摇释放正脸，最后用眼神或姿态完成观众连接。 |
| [[20_domain_models/cinematography/camera_movement/camera_movement_decision_matrix|运镜选择矩阵]] | camera_movement | technique | verified | 按情绪目标、空间关系、权力关系和动作强度选择推、拉、环绕、手持、固定或跟拍，避免运镜只凭感觉。 |
| [[20_domain_models/cinematography/camera_movement/camera_movement_motion_budget|AI视频运镜运动量预算]] | camera_movement | technique | verified | 每个短镜头只保留一个主运镜，并根据主体动作复杂度控制镜头运动量，避免 AI 视频运动意图混乱。 |
| [[20_domain_models/cinematography/camera_movement/dolly_out_environment_reveal|拉远揭示环境关系]] | camera_movement | technique | verified | 让摄像机从主体后退，逐渐暴露环境、处境和人物与世界的关系。 |
| [[20_domain_models/cinematography/camera_movement/dolly_zoom_psychological_distortion|希区柯克变焦制造心理扭曲]] | camera_movement | technique | verified | 用摄像机移动和变焦反向变化，制造空间被拉扯的恐慌、震惊或现实错位。 |
| [[20_domain_models/cinematography/camera_movement/drone_scale_reveal|航拍揭示空间尺度]] | camera_movement | technique | verified | 用无人机飞越、升起或大范围环绕，突出环境规模和人物的渺小处境。 |
| [[20_domain_models/cinematography/camera_movement/flashlight_pan_hidden_silhouette_suspense|手电扫视保留危险空间]] | camera_movement | technique | verified | 让角色手电和镜头一起扫视，却故意保留角色没看到的空间，在暗处留下模糊人影制造悬疑。 |
| [[20_domain_models/cinematography/camera_movement/fpv穿越机式复合运镜|FPV穿越机式复合运镜]] | camera_movement | technique | verified | 模拟无人机FPV（第一人称视角）的激进飞行动线，结合螺旋上升+环绕+俯冲的复合运动，创造传统航拍难以实现的动态视觉冲击力 |
| [[20_domain_models/cinematography/camera_movement/ground_level_rising_reveal_entrance|贴地仰拍上升式登场]] | camera_movement | technique | verified | 从脚部或地面低机位缓慢上升到面部，用逐步揭示强化人物登场气场，并避免超广角比例畸变。 |
| [[20_domain_models/cinematography/camera_movement/handheld_documentary_realism|手持纪录片感运镜]] | camera_movement | technique | verified | 用轻微不稳定的手持摄影，让画面像真实摄影师在现场拍摄。 |
| [[20_domain_models/cinematography/camera_movement/handheld_fast_follow_chase|手持快速跟随追逐]] | camera_movement | technique | verified | 在追逐或高速动作中使用手持跟随和快速推进，让镜头贴近脚步、转角和目标，制造紧张和方向牵引。 |
| [[20_domain_models/cinematography/camera_movement/high_angle_subjective_pressure|高位主观俯拍压迫感]] | camera_movement | technique | verified | 用第一人称或强势方视角从高处向下俯拍，借高度差表现压迫、无助和权力差。 |
| [[20_domain_models/cinematography/camera_movement/lateral_tracking_spatial_relation|横移跟拍保持空间关系]] | camera_movement | technique | verified | 用轻微横移或侧向跟拍陪伴人物移动，同时保留门、桌、对手、道具等空间锚点。 |
| [[20_domain_models/cinematography/camera_movement/lateral_tracking_speed_state_contrast|横移速度对比表现角色状态]] | camera_movement | technique | verified | 用相同方向和速度的横移镜头，对比角色被摄影机超过或追上摄影机，表现角色前后状态变化。 |
| [[20_domain_models/cinematography/camera_movement/low_angle_ground_rush_time_compression|低机位贴地滑行压缩时间感]] | camera_movement | technique | verified | 把镜头压到接近地面并高速滑行，用地面纹理后退、边缘动态模糊和空间透视畸变制造诺兰式时间压缩。 |
| [[20_domain_models/cinematography/camera_movement/orbit_around_subject|环绕镜头强化主体中心感]] | camera_movement | technique | verified | 围绕主体旋转，让观众感到主体处在事件、权力或混乱的中心。 |
| [[20_domain_models/cinematography/camera_movement/orbit_rise_hero_shot_power|环绕抬升英雄镜头]] | camera_movement | technique | verified | 以人物为轴心环绕，同时从低角度抬升，用主体锁定、背景流转和逆光轮廓建立英雄化权力感。 |
| [[20_domain_models/cinematography/camera_movement/pov_fpv_immersion_action|POV/FPV 行动代入视角]] | camera_movement | technique | verified | 把镜头绑定到角色、载具或行动主体的视角，让观众进入移动过程，强化临场感、速度感和危险感。 |
| [[20_domain_models/cinematography/camera_movement/rack_focus_attention_shift|焦点切换转移叙事注意力]] | camera_movement | technique | verified | 在同一画面内把焦点从前景切到背景，或从人物切到线索，完成信息释放。 |
| [[20_domain_models/cinematography/camera_movement/slow_dolly_in_focus|慢速推近建立情绪焦点]] | camera_movement | technique | verified | 用缓慢向主体推进的镜头，把观众注意力从环境压缩到人物或关键物件上。 |
| [[20_domain_models/cinematography/camera_movement/spatial_relationship_camera_movement_rule|空间关系决定运镜方向]] | camera_movement | technique | verified | 运镜方向应服务人物与环境的关系：靠近代表心理进入，后退代表处境揭示，横移代表关系保持。 |
| [[20_domain_models/cinematography/camera_movement/subject_follow_camera_lock|主体跟随式镜头锁定]] | camera_movement | technique | verified | 镜头运动围绕主体展开，保持同速、同向、焦距稳定或渐进慢推，让主体始终是画面执行中心。 |
| [[20_domain_models/cinematography/camera_movement/subject_locked_camera_follow_logic|主体锁定镜头跟随逻辑]] | camera_movement | technique | verified | 让镜头运动始终围绕主体和核心动作展开，明确跟拍、同速移动、焦距和构图位置，避免镜头乱飘。 |
| [[20_domain_models/cinematography/camera_movement/subjective_follow_camera|主观跟随镜头增强代入感]] | camera_movement | technique | verified | 把镜头改成第一视角、跟随视角或甩镜头，让观众进入角色行动而不是旁观摆拍。 |
| [[20_domain_models/cinematography/camera_movement/伦勃朗光-明暗对照法-chiaroscuro|伦勃朗光/明暗对照法（Chiaroscuro）]] | camera_movement | technique | verified | 利用单一强光源从侧后方高位打入，在人物面部形成明显的明暗分界线，将画面分割为极强对比的明暗两部分。暗部并非死黑，而是保留轮廓与材质细节，营造戏剧张力与心理深度。 |
| [[20_domain_models/cinematography/camera_movement/低角度仰拍强化权威感|低角度仰拍强化权威感]] | camera_movement | technique | verified | 在登场关键时刻采用低角度仰拍，从物理视角上强化角色的权威感、压迫性和不可轻易接近的地位。 |
| [[20_domain_models/cinematography/camera_movement/低角度仰拍摇臂-low-angle-crane-shot|低角度仰拍摇臂（Low-angle Crane Shot）]] | camera_movement | technique | verified | 从极低地面视角启动，伴随摇臂上升与后拉，逐步揭示主体全貌与环境尺度，营造崇高感、压迫感或史诗感。适用于巨型主体与废墟场景的对比呈现。 |
| [[20_domain_models/cinematography/camera_movement/体积光-丁达尔效应营造|体积光/丁达尔效应营造]] | camera_movement | technique | verified | 利用光线穿过空气中的尘埃、烟雾或微粒，形成可见的光束体积感，增强空间深度与氛围质感，使抽象的光线获得物质性的存在。 |
| [[20_domain_models/cinematography/camera_movement/分段式变速航拍|分段式变速航拍]] | camera_movement | technique | verified | 在同一张参考图上用多种颜色绘制分段轨迹，实现单镜头内速度节奏变化：高速接近→减速环绕→快速撤离的复合运镜，模拟专业无人机飞手的复杂操作。 |
| [[20_domain_models/cinematography/camera_movement/前景遮挡框架构图|前景遮挡框架构图]] | camera_movement | technique | verified | 利用人物背影或手臂作为前景遮挡，形成画框内的画框，增强画面层次感和戏剧张力，同时掩盖AI生成中可能出现的背景细节缺陷 |
| [[20_domain_models/cinematography/camera_movement/动作目的感-定格瞬间捕捉|动作目的感——定格瞬间捕捉]] | camera_movement | technique | verified | 避免简单描述'跑步'或'走路'等泛化动作，而是在提示词中补充'行走中的定格瞬间'，让画面产生流动感和叙事张力，模拟真实摄影中抓拍的自然动态。 |
| [[20_domain_models/cinematography/camera_movement/动态模糊与运动伪装|动态模糊与运动伪装]] | camera_movement | technique | verified | 通过轻微运动或景深效果，将AI生成中的细节变化伪装为自然动态，使观众归因于运动而非生成错误。 |
| [[20_domain_models/cinematography/camera_movement/动态模糊转场|动态模糊转场]] | camera_movement | technique | verified | 视频开场使用快速甩镜头配合径向模糊效果，制造急促的节奏感与视觉冲击，迅速将观众注意力从日常场景拉入教学情境。 |
| [[20_domain_models/cinematography/camera_movement/升降镜头-crane-jib|升降镜头（Crane/Jib）]] | camera_movement | technique | verified | 摄像机垂直上下运动，用于营造史诗感或揭示垂直空间层次 |
| [[20_domain_models/cinematography/camera_movement/呼吸感手持微推进|呼吸感手持微推进]] | camera_movement | technique | verified | 模拟真实摄影师手持拍摄的轻微不规则晃动，配合极缓慢的镜头推进，营造沉浸式的情绪压迫感或亲密感。推进速度需与角色呼吸节奏同步，避免机械感。 |
| [[20_domain_models/cinematography/camera_movement/固定中景对话构图|固定中景对话构图]] | camera_movement | technique | verified | 采用传统影视拍摄中的固定机位中景镜头，保持轴线清晰的双人对话构图，模拟真实影视制作的镜头语言，避免AI生成视频常见的过度运动感和不稳定感 |
| [[20_domain_models/cinematography/camera_movement/固定机位叙事|固定机位叙事]] | camera_movement | technique | verified | 保持摄像机位置不变，通过画面内部元素的变化（如焦点转移、光影流动、人物动作）推动视觉叙事。这种克制的手法避免了过度运镜带来的干扰，让观众的注意力集中于内容本身，是艺术电影常见的美学选择。 |
| [[20_domain_models/cinematography/camera_movement/固定镜头与微动结合|固定镜头与微动结合]] | camera_movement | technique | verified | 关键 reveal 时刻用固定镜头维持仪式感，过渡段落用轻微跟随或横移保持视觉流动。运动幅度越克制，角色越显得有控制力。 |
| [[20_domain_models/cinematography/camera_movement/固定镜头聚焦分析|固定镜头聚焦分析]] | camera_movement | technique | verified | 教学主体部分采用固定镜头，去除运镜干扰，让观众专注于光影本身的分析。画面叠加文字标注与黄色轮廓线，将抽象的视觉感受转化为可读取的信息。 |
| [[20_domain_models/cinematography/camera_movement/多机位正反打切换|多机位正反打切换]] | camera_movement | technique | verified | 通过模拟多机位拍摄的视角切换（过肩镜头、正反打、侧拍），构建完整的对话场景空间关系，增强叙事连贯性和专业影视感 |
| [[20_domain_models/cinematography/camera_movement/密闭空间暗示-confined-space-implication|密闭空间暗示（Confined Space Implication）]] | camera_movement | technique | verified | 通过朦胧的室内光效和压抑的影调，暗示人物处于封闭或受限空间，强化情绪的压抑感和无处可逃的心理状态。不直接展示空间边界，而是通过光线质量和空气感暗示。 |
| [[20_domain_models/cinematography/camera_movement/希区柯克变焦-dolly-zoom-vertigo-effect|希区柯克变焦（Dolly Zoom/Vertigo Effect）]] | camera_movement | technique | verified | 镜头前推同时后拉（或反向），制造背景拉伸变形、主体相对大小不变的空间扭曲效果，产生强烈心理压迫感。仅写'推进'会导致AI生成普通推轨镜头，必须明确'推拉变焦'的对抗性运动。 |
| [[20_domain_models/cinematography/camera_movement/弧形环绕慢速运镜-slow-arc-movement|弧形环绕慢速运镜（Slow Arc Movement）]] | camera_movement | technique | verified | 摄影机以主体为中心进行极小半径的水平弧线运动，在静态构图中引入微妙的空间变化，既保持画面稳定感又赋予潜在的心理张力。AI视频生成中通过提示词'极缓慢弧形环绕'实现。 |
| [[20_domain_models/cinematography/camera_movement/情绪匹配式景别控制|情绪匹配式景别控制]] | camera_movement | technique | verified | 根据情绪强度动态调整景别范围：压抑情绪用近景压缩空间，爆发情绪用特写放大细节，释放情绪用后退或拉远提供喘息空间。 |
| [[20_domain_models/cinematography/camera_movement/手持抖动-handheld-shake|手持抖动（Handheld Shake）]] | camera_movement | technique | verified | 模拟手持摄像机的不稳定感，增强纪实风格或紧张氛围 |
| [[20_domain_models/cinematography/camera_movement/手绘路径规划法|手绘路径规划法]] | camera_movement | technique | verified | 在参考图片上手动绘制运动轨迹线（如红色箭头、圆圈标注），为AI提供直观的视觉运动指令，替代抽象的文字描述，降低意图传达的失真率 |
| [[20_domain_models/cinematography/camera_movement/拉镜头-dolly-out-pull-back-揭示真相|拉镜头（Dolly Out / Pull Back）揭示真相]] | camera_movement | technique | verified | 与推镜头相反，拉镜头通过扩展视野完成从局部到整体的认知重构，制造'恍然大悟'（Revelation）的叙事效果。常用于悲剧场景：先聚焦情绪反应，再揭示导致该反应的外部原因。 |
| [[20_domain_models/cinematography/camera_movement/拉镜头-pull-out|拉镜头（Pull Out）]] | camera_movement | technique | verified | 摄像机向后拉远，扩展视野范围，用于揭示环境全貌或制造疏离感 |
| [[20_domain_models/cinematography/camera_movement/拉镜头-航拍拉升-pull-out-crane-up|拉镜头/航拍拉升（Pull Out / Crane Up）]] | camera_movement | technique | verified | 摄影机沿光轴向后撤离，同时配合垂直上升运动，景别由近景扩展至大全景。双重维度的空间拓展能强烈对比主体与环境的尺度关系，营造'揭示'与'渺小化'的哲学意味。提示词核心：'快速后拉并上升'、'pull back and crane up to aerial view'。 |
| [[20_domain_models/cinematography/camera_movement/推镜头-dolly-in-push-in-强化情绪|推镜头（Dolly In / Push In）强化情绪]] | camera_movement | technique | verified | 通过提示词指定'镜头缓慢推向人物面部'，将观众注意力从环境信息强制收缩至情绪核心。推镜头在心理层面模拟'靠近'、'发现'或'压迫'的动态过程，比静态特写更具情感冲击力。 |
| [[20_domain_models/cinematography/camera_movement/推镜头-dolly-in|推镜头（Dolly In）]] | camera_movement | technique | verified | 摄影机沿光轴方向向前推进，景别由远及近，空间纵深被压缩，视觉焦点集中于画面中心点。快速推镜可制造紧张感或揭示感，适用于强调核心目标物。提示词核心：'快速推近'、'dolly in'、'zoom in'。 |
| [[20_domain_models/cinematography/camera_movement/推镜头-push-in|推镜头（Push In）]] | camera_movement | technique | verified | 摄像机向前推进，逐渐靠近主体，用于强调情绪或揭示细节，营造紧张感或亲密感 |
| [[20_domain_models/cinematography/camera_movement/摇镜头-pan|摇镜头（Pan）]] | camera_movement | technique | verified | 摄像机固定位置水平旋转，用于跟随移动主体或展示横向空间关系 |
| [[20_domain_models/cinematography/camera_movement/时间滞留式镜头节奏|时间滞留式镜头节奏]] | camera_movement | technique | verified | 摒弃快速推进叙事的剪辑逻辑，通过刻意的时间延宕强化'凝视'的仪式感。镜头不急于揭示信息，而是让画面在时间中'发酵'，迫使观众从被动接受转为主动沉浸，进入一种带有主观性的静默观察状态。 |
| [[20_domain_models/cinematography/camera_movement/昆汀式后备箱低角度视角-trunk-shot|昆汀式后备箱低角度视角（Trunk Shot）]] | camera_movement | technique | verified | 从狭窄封闭空间（后备箱）向外仰视的极端低角度，配合广角镜头制造权力关系的压迫感。仅写'低角度'会导致AI生成普通仰拍，必须明确'后备箱视角''第一人称''人物低头看向镜头'等空间关系。 |
| [[20_domain_models/cinematography/camera_movement/极端低角度临场视角|极端低角度临场视角]] | camera_movement | technique | verified | 采用紧贴地面的仰拍/第一人称视角，配合广角畸变营造身临其境的临场感，同时利用强烈透视压缩场景深度，降低AI对复杂空间关系的处理难度。 |
| [[20_domain_models/cinematography/camera_movement/极端视角固定法|极端视角固定法]] | camera_movement | technique | verified | 采用低角度、鱼眼、贴地等非正常视角，利用非常规透视的'陌生感'掩盖AI透视不准确的问题。极端视角下观众对空间比例的判断标准被重置，降低对一致性的敏感度。 |
| [[20_domain_models/cinematography/camera_movement/极简暗调背景-minimalist-dark-background|极简暗调背景（Minimalist Dark Background）]] | camera_movement | technique | verified | 将背景处理为近乎纯黑或极低照度的朦胧空间，消除环境信息干扰，强制观众注意力集中于人物面部。这种'无场景'场景具有高度抽象性，使情绪成为唯一叙事内容。 |
| [[20_domain_models/cinematography/camera_movement/焦段信息植入法|焦段信息植入法]] | camera_movement | technique | verified | 将专业摄影焦段知识转化为AI提示词，控制画面空间压缩感。24mm广角透视夸张，35mm标准纪实，50mm自然，75mm中长焦压缩背景、突出人物。 |
| [[20_domain_models/cinematography/camera_movement/王家卫式慢镜头-抽帧慢门摄影|王家卫式慢镜头（抽帧慢门摄影）]] | camera_movement | technique | verified | 低速快门+手持摄影制造动态拖影与抽帧效果，配合霓虹灯光与雨夜街道，营造迷离孤独的情绪氛围。仅写'慢镜头'会被AI理解为卡顿或掉帧，必须强调'手持摄影''动态拖影''抽帧'等物理摄影特性。 |
| [[20_domain_models/cinematography/camera_movement/环绕运镜-orbit-shot|环绕运镜（Orbit Shot）]] | camera_movement | technique | verified | 摄影机以主体为中心做180度或360度弧形运动，从中景正面缓缓移至侧面，创造三维空间感和审视感，强化人物内心情绪的暴露感。在微表情场景中，环绕运镜让观众从不同角度观察面部细节变化，增强情绪张力。 |
| [[20_domain_models/cinematography/camera_movement/环绕镜头-360度快速旋转|环绕镜头/360度快速旋转]] | camera_movement | technique | verified | 摄影机以主体为中心进行圆周运动，保持主体在画面中央，同时背景产生动态环绕效果。适用于展示主体与环境的立体关系，增强视觉沉浸感和史诗感。提示词核心：'360度旋转'、'环绕'、'orbiting shot'。 |
| [[20_domain_models/cinematography/camera_movement/环绕镜头-orbit|环绕镜头（Orbit）]] | camera_movement | technique | verified | 摄像机围绕主体做圆周运动，用于360度展示主体或制造眩晕张力 |
| [[20_domain_models/cinematography/camera_movement/眼部特写推进-eye-dolly-to-full-face|眼部特写推进（Eye Dolly to Full Face）]] | camera_movement | technique | verified | 从眼部极端特写开始，摄影机缓慢后拉或下移，逐步揭示完整面部表情。这种运镜制造悬念感，先让观众聚焦于眼神细节，再扩展至整体情绪状态，形成情绪释放的层次。 |
| [[20_domain_models/cinematography/camera_movement/移焦-拉焦-rack-focus-pull-focus|移焦/拉焦（Rack Focus / Pull Focus）]] | camera_movement | technique | verified | 通过改变镜头焦点位置，使画面清晰区域从前景转移至后景（或反向），引导观众注意力切换叙事重点。这是电影语言中常用的主观视角转换手法，能建立人物间的情感联系或揭示隐藏信息。 |
| [[20_domain_models/cinematography/camera_movement/移镜头-truck-dolly|移镜头（Truck/Dolly）]] | camera_movement | technique | verified | 摄像机整体平移位置，不改变朝向，用于平行跟随主体或侧向展现场景 |
| [[20_domain_models/cinematography/camera_movement/空间侵入式机位设计|空间侵入式机位设计]] | camera_movement | technique | verified | 核心原理在于将摄影机放置于场景内部的非规训位置，而非单纯追求低角度或仰拍等角度变化。通过破坏常规的观看秩序，制造一种'被嵌入场景'的临场感与窥视感，使观众被迫成为场景中的隐性参与者。 |
| [[20_domain_models/cinematography/camera_movement/第一人称视角-pov|第一人称视角（POV）]] | camera_movement | technique | verified | 以角色主观视角呈现画面，增强代入感和沉浸体验 |
| [[20_domain_models/cinematography/camera_movement/藏露式亮相-渐进式-reveal|藏露式亮相（渐进式 Reveal）]] | camera_movement | technique | verified | 不要一上来就拍全身正面。将出场动作拆解为多个层次：先用鞋、手、领带等身体局部铺垫，再扩展至半身、全身，最后正面 reveal。通过信息的有节奏释放制造悬念与仪式感。 |
| [[20_domain_models/cinematography/camera_movement/语素节奏适配法|语素节奏适配法]] | camera_movement | technique | verified | 接受合并生成带来的语速加快副作用，将其转化为叙事节奏优势——紧张对峙场景加速语速可增强压迫感，抒情段落则可通过后期调速或选择较慢的生成模型补偿。 |
| [[20_domain_models/cinematography/camera_movement/象征性光影叙事|象征性光影叙事]] | camera_movement | technique | verified | 布光不仅是技术，更是叙事工具。让关键人物处于光与暗的交界处，光线照亮部分元素（审判桌、正义女神雕像）却未完全照亮决策者本人，暗示主题的复杂性——法律既光明又模糊，决策者身处道德灰色地带。 |
| [[20_domain_models/cinematography/camera_movement/跟随镜头-tracking-shot-follow-保持动态沉浸|跟随镜头（Tracking Shot / Follow）保持动态沉浸]] | camera_movement | technique | verified | 让摄影机与主体保持相对静止的跟随关系，消除固定机位的'监控感'。适用于运动场景，通过匹配主体的速度感减少机械停顿，增强'在场'体验。 |
| [[20_domain_models/cinematography/camera_movement/跟随镜头-tracking-shot-follow|跟随镜头（Tracking Shot / Follow）]] | camera_movement | technique | verified | 摄影机与运动主体保持相对固定的空间关系同步移动，主体在画框中位置稳定，背景产生反向运动。垂直方向跟随（上移/下移）适用于攀爬、升降等纵向动作。提示词核心：'跟随主体上移'、'track up with subject'。 |
| [[20_domain_models/cinematography/camera_movement/车道线秒数分层描述法|车道线秒数分层描述法]] | camera_movement | technique | verified | 将完整运动路径拆解为时间轴上的分段指令（类似车道线标记），按秒数精确描述每段的运动方式、速度和方向，实现复杂复合运镜的精细化控制 |
| [[20_domain_models/cinematography/camera_movement/轻微运动模糊法|轻微运动模糊法]] | camera_movement | technique | verified | 在画面中添加轻微运动或动态模糊，利用人眼对运动画面的信息压缩效应，使细节变化不易被察觉。 |
| [[20_domain_models/cinematography/camera_movement/镜头叙事文字化|镜头叙事文字化]] | camera_movement | technique | verified | 将原本实拍的镜头语言（机位、角度、运动）转化为精确的文字描述给AI，需要创作者具备摄影基础知识。 |
| [[20_domain_models/cinematography/camera_movement/隐性分镜内嵌法|隐性分镜内嵌法]] | camera_movement | technique | verified | 在单段长镜头生成中，通过提示词预设多机位切换逻辑（特写-中景-近景），利用AI对文本描述的景别理解实现'伪剪辑'效果，避免后期硬切导致的穿帮。 |
| [[20_domain_models/cinematography/camera_movement/颜色轨迹控速法|颜色轨迹控速法]] | camera_movement | technique | verified | 在静态航拍图片上用不同颜色手绘路径轨迹，AI根据颜色识别运动方向与速度：红色通常表示快速俯冲/推进，绿色表示慢速环绕/特写，黄色/橙色表示过渡变速。实现'一张图+涂鸦=动态航拍'的效果，替代传统关键帧动画设置。 |
| [[20_domain_models/cinematography/camera_position/back_view_loneliness_unknown|背面视角表现孤独与未知]] | camera_position | technique | verified | 从角色背后拍摄，让观众看不到完整表情，而是通过背影、前方空间和行进方向感受孤独、抗争或未知。 |
| [[20_domain_models/cinematography/camera_position/bird_eye_aerial_scale_pressure|鸟瞰航拍尺度压迫]] | camera_position | technique | verified | 从上方俯视人物或环境，用尺度对比、空间关系和宏观运动制造环境压迫、对峙冲击或奇观感。 |
| [[20_domain_models/cinematography/camera_position/danger_victim_reverse_angle_pair|危险视角与受害者视角对拍]] | camera_position | technique | verified | 用低角度从危险环境看受害者，再用高角度从受害者看危险环境，建立主客体互相压迫的悬疑张力。 |
| [[20_domain_models/cinematography/camera_position/distant_wide_observer_camera|远景观察机位]] | camera_position | technique | verified | 用远距离宽画面呈现环境尺度和主体位置，强调人物与世界的空间关系。 |
| [[20_domain_models/cinematography/camera_position/dutch_angle_camera|荷兰角机位]] | camera_position | technique | verified | 通过倾斜地平线和画面轴线制造心理失衡，表达秩序崩坏和危机感。 |
| [[20_domain_models/cinematography/camera_position/extreme_close_up_camera|极近特写机位]] | camera_position | technique | verified | 将视野锁定在局部细节，切断环境干扰，用近距离视觉制造心理紧迫感。 |
| [[20_domain_models/cinematography/camera_position/ground_level_camera|贴地机位]] | camera_position | technique | verified | 把相机放到接近地面的高度，通过放大前景和延伸纵深制造紧迫的空间压迫感。 |
| [[20_domain_models/cinematography/camera_position/over_shoulder_reverse_dialogue|过肩反打对话视角]] | camera_position | technique | verified | 当对话进入具体交流时，用过肩和反打镜头把观众放到角色关系内部，强化视线、情绪和互动张力。 |
| [[20_domain_models/cinematography/camera_position/side_angle_restrained_emotion|侧面视角克制情绪]] | camera_position | technique | verified | 用侧面角度隐藏部分表情，把情绪从直接展示改成留白和压抑，让画面更有张力。 |
| [[20_domain_models/cinematography/camera_position/voyeuristic_hidden_camera|偷窥视机位]] | camera_position | technique | verified | 借由前景遮挡和隐蔽观察角度，把观众放在局外暗处，制造神秘、不安和悬念。 |
| [[20_domain_models/cinematography/composition/asymmetric_visual_balance|非对称视觉平衡]] | composition | technique | verified | 通过色彩、明暗、体量、虚实和光量分配，让非中心构图在不对称中保持稳定。 |
| [[20_domain_models/cinematography/composition/center_composition|中心构图]] | composition | technique | verified | 把主体放在画面中心，让观众注意力集中在主体上，适合强调情绪、压迫或气势。 |
| [[20_domain_models/cinematography/composition/composition_position_prompt_explicit_control|构图位置显性化提示词]] | composition | technique | verified | 把主体位置写成明确的三分之一、三分之二、左侧、右侧、留白等构图指令，打破 AI 默认中心构图。 |
| [[20_domain_models/cinematography/composition/composition_subject_space_relation_control|构图控制主体与空间关系]] | composition | concept | verified | 电影级构图不是描述画面里有什么，而是控制主体和空间之间的关系，让每个元素为情绪服务。 |
| [[20_domain_models/cinematography/composition/cropped_body_line_force_composition|身体裁切线条力量构图]] | composition | technique | verified | 通过拿掉脸部信息和强化身体、肢体、道具线条，让画面集中到力量关系和戏剧张力上。 |
| [[20_domain_models/cinematography/composition/depth_of_field_spatial_embedding|景深虚化空间嵌入]] | composition | technique | verified | 用前景虚化、中景主体清晰、背景柔焦和空气透视，让人物真正站进空间里，而不是贴在背景上。 |
| [[20_domain_models/cinematography/composition/diagonal_composition|对角线构图]] | composition | technique | verified | 用斜向视觉线切开画面，增强运动、力量、速度和故事推进感。 |
| [[20_domain_models/cinematography/composition/dutch_angle_psychological_instability|荷兰角心理失衡构图]] | composition | technique | verified | 通过相机 roll 轴倾斜让水平线失衡，表达压抑、悬疑、危险或人物心理不稳定。 |
| [[20_domain_models/cinematography/composition/foreground_obstruction_subject_framing|前景遮挡主体框取]] | composition | technique | verified | 用虚化前景和环境障碍从画面边缘伸向主体，让镜头像隔着环境观察人物。 |
| [[20_domain_models/cinematography/composition/foreground_occlusion_dirty_frame|前景构图 / 脏构图]] | composition | technique | verified | 在主体前方加入遮挡物，制造第三者视角、沉浸感、空间层次和真实感。 |
| [[20_domain_models/cinematography/composition/frame_within_frame|框架式构图]] | composition | technique | verified | 用窗户、门框、车窗、树枝或洞口框住主体，强化人物与环境关系或制造窥视感。 |
| [[20_domain_models/cinematography/composition/leading_lines|引导线构图]] | composition | technique | verified | 用道路、栏杆、建筑线条等把观众视线引向主体，制造纵深和视觉导向。 |
| [[20_domain_models/cinematography/composition/negative_space_dual_subject_balance|负空间双主体平衡]] | composition | technique | verified | 让人物与树、建筑或巨大物体形成双主体关系，用大面积留白塑造孤独、静止和重量对比。 |
| [[20_domain_models/cinematography/composition/radial_center_dynamic_balance|中心放射动态平衡]] | composition | technique | verified | 利用接近圆形或放射状主体与中心轴构图建立仪式感，同时预判动作后视觉重心变化。 |
| [[20_domain_models/cinematography/composition/rule_of_thirds|三分法构图]] | composition | technique | verified | 把主体放在三分线或交叉点上，让画面比中心构图更自然、有呼吸感，并给视线或运动方向留下空间。 |
| [[20_domain_models/cinematography/composition/symmetrical_composition|对称构图]] | composition | technique | verified | 通过左右或上下秩序制造庄严、权力、压迫和仪式感。 |
| [[20_domain_models/cinematography/composition/unified_spatial_logic_realism|统一空间逻辑制造真实感]] | composition | technique | verified | 画面假往往不是细节少，而是景别、焦段、前景深度和构图目标互相冲突。 |
| [[20_domain_models/cinematography/composition/visual_flow_guided_composition|视觉动线引导构图]] | composition | technique | verified | 用人物视线、光源方向、道路延伸、烟雾走向等动线控制观众观看顺序，避免 AI 元素平均铺开。 |
| [[20_domain_models/cinematography/composition/前景虚化纵深法|前景虚化纵深法]] | composition | technique | verified | 通过前景元素的刻意虚化（训化者/装饰性遮挡物），与清晰的人物主体、柔焦的背景形成三重空间层次，压缩画面信息密度，引导视觉焦点。 |
| [[20_domain_models/cinematography/composition/背景柔焦分离法|背景柔焦分离法]] | composition | technique | verified | 背景采用柔焦（soft focus）处理而非简单模糊，保持环境氛围可辨识的同时，避免与主体争夺注意力。 |
| [[20_domain_models/cinematography/focal_length/focal_length_spatial_pressure|用焦段控制空间压迫]] | focal_length | technique | verified | 焦段改变的不是清晰度，而是透视结构；广角拉扯空间，长焦统一空间。 |
| [[20_domain_models/cinematography/focal_length/telephoto_spatial_unification|长焦削弱纵深统一空间]] | focal_length | technique | verified | 长焦会削弱前后距离，让空间更统一，很多高级电影画面使用中长焦建立秩序感。 |
| [[20_domain_models/cinematography/focal_length/wide_angle_confrontation_pressure|广角突出对峙压迫和侵略感]] | focal_length | technique | verified | 广角会夸张近大远小，画面比例被拉扯后会让观众感到不安，适合对峙和压迫。 |
| [[20_domain_models/cinematography/horror/background_focus_fear_expectation|背景焦点制造恐惧期待]] | horror | technique | verified | 把观众注意力悄悄引到主体身后的暗角、浴帘或走廊，让恐惧在真正出现前先发生。 |
| [[20_domain_models/cinematography/horror/long_take_live_horror_pressure|一镜到底直播感恐怖压力]] | horror | technique | verified | 用不切开的持续运动和实录视角，让观众跟着角色进入空间，压力随镜头移动不断累积。 |
| [[20_domain_models/cinematography/horror/subjective_view_horror_transfer|恐怖视角转移]] | horror | technique | verified | 在第二人称跟随、第一人称进入和第三人称揭示之间切换，让观众先代入再直面恐惧。 |
| [[20_domain_models/cinematography/lens_texture/lens_defect_realism_signal|镜头缺陷真实感信号]] | lens_texture | technique | verified | 用色散紫边、局部失焦、暗角和焦外光斑等真实镜头缺陷，降低 AI 画面过度完美的塑料感。 |
| [[20_domain_models/cinematography/lens_texture/optical_imperfection_layer|光学缺陷层]] | lens_texture | technique | verified | 用色散、色差、漏光、轻微动态模糊等镜头缺陷，降低 AI 画面的过锐和过净。 |
| [[20_domain_models/cinematography/lens_texture/wide_angle_edge_distortion_realism|广角边缘畸变真实感]] | lens_texture | technique | verified | 用轻微广角边缘拉伸和透视畸变，降低 AI 画面过度规整的无机感。 |
| [[20_domain_models/cinematography/schema/cinematography_prompt_schema|摄影镜头 Schema：景别、机位、焦段、构图、运镜目的]] | schema | technique | verified | 把镜头语言拆成可组合字段，并要求每个镜头参数服务明确的叙事或情绪目的。 |
| [[20_domain_models/cinematography/shot_size/action_driven_shot_scale_tightening|动作推动景别收紧]] | shot_size | technique | verified | 让演员向前移动自然把中景压缩到近景或特写，用动作本身强化信息和情绪，而不是机械切小景别。 |
| [[20_domain_models/cinematography/shot_size/close_up_emotion_amplifier|特写作为情绪放大器]] | shot_size | technique | verified | 特写能制造强烈共情、紧张或压迫感，但需要远景或中景铺垫，否则会显得生硬。 |
| [[20_domain_models/cinematography/shot_size/delayed_close_up_after_suspense_build|悬疑建立后的延迟特写]] | shot_size | technique | verified | 先用环境、声音和中远景建立危险，再让第一个特写出现，使特写在观众已代入时产生冲击。 |
| [[20_domain_models/cinematography/shot_size/long_shot_emotional_departicipation|远景表达情绪去参与化]] | shot_size | technique | verified | 当人物占比小、环境占比大时，人物会从主角变成空间元素，适合表达孤独、渺小、无力和宿命感。 |
| [[20_domain_models/cinematography/shot_size/medium_shot_social_narrative|中景建立叙事和社交关系]] | shot_size | technique | verified | 中景接近真实社交距离，既能看到动作，也能感知人物与环境的关系。 |
| [[20_domain_models/cinematography/shot_size/multi_shot_coverage|多景别覆盖]] | shot_size | technique | verified | 用全景、中景、特写分别承担空间、动作和情绪任务，避免 AI 视频停留在单一镜头。 |
| [[20_domain_models/cinematography/shot_size/shot_size_psychological_distance|用景别控制心理距离]] | shot_size | technique | verified | 根据观众需要感受到的心理距离选择远景、中景或特写，而不是一味追求特写。 |
| [[20_domain_models/cinematography/shot_size/shot_size_rhythm_motion_intensity|用景别控制节奏和动势]] | shot_size | technique | verified | 景别越大，主体动势越弱、节奏越疏离；景别越小，主体占比越大、速度感和冲击力越强。 |
| [[20_domain_models/cinematography/storyboard/multi_shot_timeline_prompting|多镜头时序 Prompt：复杂剧情拆 3-5 个镜头]] | storyboard | technique | verified | 复杂剧情不要塞进一段 prose，拆为按事件顺序排列的 3-5 个镜头，每镜头写运镜、动作表情、空间变化和音频。 |
