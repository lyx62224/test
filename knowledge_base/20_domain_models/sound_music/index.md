# sound_music

声音、音乐、音效、环境声、声画关系

## Source Queue

- [[20_domain_models/sound_music/sources|本领域来源归属]]

## Cards

| Card | Subdomain | Type | Status | Description |
| --- | --- | --- | --- | --- |
| [[20_domain_models/sound_music/horror/blackout_sound_aftermath|黑场声音收束结局]] | horror | technique | verified | 不直接拍摄暴力结果，而用尖叫、无人接听电话和黑场把行动后的意义交给声音完成。 |
| [[20_domain_models/sound_music/horror/jump_scare_sound_cut|恐怖片声音与剪辑回报]] | horror | technique | verified | 用声音、音乐和剪辑把普通素材组织成恐怖体验，尤其适合低成本悬疑恐怖短片。 |
| [[20_domain_models/sound_music/horror/offscreen_whistle_sound_cue|画外口哨悬疑声源]] | horror | technique | verified | 先让口哨、草丛穿行声等画外声音出现，再用角色寻找和空镜错位制造不确定恐惧。 |
| [[20_domain_models/sound_music/prompting/audio_timeline_sync_prompting|声画时间轴同步提示]] | prompting | technique | draft | 把对白、动作音效、环境声和音乐写到时间轴上，并明确它们与画面动作的同步关系。 |
| [[20_domain_models/sound_music/prompting/music_rhythm_scene_acceleration|音乐节奏推动场面变速]] | prompting | technique | verified | 在人物开始奔跑或场面进入行动段时，让音乐突然变奏，和快速剪辑共同改变观众生理节奏。 |
| [[20_domain_models/sound_music/prompting/native_audio_prompt_layers|原生音频提示：环境音、定向音效、对白、完整音景分层]] | prompting | technique | verified | Veo、Kling、HappyHorse、Wan 等支持音频或口型能力的模型，需要把声音写成独立层，而不是附在画面描述末尾。 |
| [[20_domain_models/sound_music/prompting/punctuation_prosody_control|配音标点韵律控制]] | prompting | technique | verified | 用逗号、句号、问号、感叹号、省略号、波浪号和破折号控制 AI 配音的停顿、收束、重音、尾音和语气转折。 |
| [[20_domain_models/sound_music/prompting/sound_design_narrative_context|声音设计改变叙事语境]] | prompting | technique | verified | 同一画面更换环境声、音效或静默策略，会改变观众对场景类型、危险程度和情绪方向的判断。 |
| [[20_domain_models/sound_music/prompting/voice_emotion_symbol_combo|配音情绪符号组合]] | prompting | technique | verified | 把停顿、尾音、重音、疑问和转折组合起来，让 AI 配音表达撒娇、警告、思考、愤怒、难过、紧张等复杂情绪。 |
| [[20_domain_models/sound_music/prompting/voice_prompt_rewrite_formula|配音真实感改写公式]] | prompting | technique | verified | 把原始台词改写成“情绪目标 + 标点韵律 + 发声提示 + 台词文本”的结构，让 AI 配音更像真人表达。 |
| [[20_domain_models/sound_music/schema/sound_music_prompt_schema|声音音乐 Schema：环境声、定向音效、对白、音乐、声画关系]] | schema | technique | verified | 把声音写成可分层的生成约束，明确哪些声音来自环境、动作、角色和情绪。 |
