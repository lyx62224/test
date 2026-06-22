from __future__ import annotations

import json

from .compat import build_seedance_segment_reference_plan, compose_segment_text, kb_character_digest, kb_scene_digest, kb_segment_digest, seed_digest


def build_segment_script_prompts(raw_text: str, seed_sections: dict[str, dict[str, str]]) -> tuple[str, str]:
    schema_hint = {
        "segments": [
            {
                "index": 1,
                "title": "段落标题",
                "duration_seconds": 15,
                "header": "第1段 段落标题",
                "raw_text": "这一段对应的原始剧本内容，保留关键动作、对白、角色和空间信息",
                "props": "可选，道具连续性提示",
            }
        ]
    }
    system_prompt = (
        "你是影视剧本分段规划器。"
        "你的任务是把剧本文本切成适合 Seedance2.0 独立生成的 15 秒左右片段。"
        "输出必须是纯 JSON。"
        "不要依赖 stopwords、blacklist 或手写规则；只根据剧本语义进行分段。"
        "分段原则：每段只保一个主动作链或一个核心戏剧变化，避免把多个强动作、多个结果状态、多个机位逻辑堆在一段里。"
        "如果原文已经有明确段号，就尽量沿用；如果没有，就按剧情和空间连续性自动切分。"
    )
    user_prompt = (
        "请根据以下剧本文本生成分段 JSON。\n\n"
        "要求：\n"
        "1. 每段尽量对应一个可独立生成的 15 秒镜头单元。\n"
        "2. 同一段不要同时塞入开场复位、主动作和结果余波三种状态。\n"
        "3. 保留对白、关键动作、关键空间关系和关键道具，不要概括得过度抽象。\n"
        "4. 如果剧本中存在门位进入、隔桌对话、审讯椅、开枪等明确时刻，要按这些戏剧节点切段。\n"
        "5. 只输出当前输入文本中真实存在的内容，不补写不存在的剧情。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"角色/场景种子描述：\n{seed_digest(seed_sections)}\n\n"
        f"剧本文本：\n{raw_text[:22000]}"
    )
    return system_prompt, user_prompt


def build_extract_structure_prompts(raw_text: str, segments: list[dict], seed_sections: dict[str, dict[str, str]]) -> tuple[str, str]:
    schema_hint = {
        "characters": [{"name": "角色名", "description": "基于剧本事实的人物设定摘要", "script_importance": "major|supporting|minor"}],
        "scenes": [{"name": "场景名", "description": "场景语义摘要，不是生图提示词", "anchor_type": "由模型理解后给出的场景关系标签", "semantic_family": "由模型总结的空间组织方式", "segments": [1, 2], "characters": ["角色A", "角色B"]}],
        "segments": [{"index": 1, "title": "段落标题", "duration_seconds": 15, "scene_name": "场景名", "present_characters": ["角色A", "角色B"], "absolute_subject": "本段唯一主戏焦点", "core_action": "本段动作链", "background_boundary": "背景客体和光影边界", "space_anchor": "本段空间锚点", "camera_rule": "镜头策略", "timeline": ["0-5秒：...", "5-10秒：...", "10-15秒：..."], "continuity_lock": "跨段连续性锁", "forbidden_changes": "本段最关键的禁止变化", "props": "关键道具状态", "dialogue_turns": [{"speaker": "角色A", "text": "原句台词", "timing_hint": "5-10秒"}]}],
    }
    system_prompt = (
        "你是影视剧本的语义结构化导演系统。"
        "你的任务是直接从剧本片段中抽取角色、场景和 segment 中间层。"
        "不要依赖固定关键词、固定场景模板或默认站位套路；只根据剧本和种子描述理解语义。"
        "知识和经验应体现在你对戏剧关系、空间组织、动作链、对白归属、时序和连续性的理解里。"
        "输出必须是纯 JSON。"
    )
    user_prompt = (
        "请把下面的剧本片段抽取成结构化中间层。\n\n"
        "要求：\n"
        "0. scene_name 代表物理场景，不代表戏剧焦点。只要还是同一间屋子、同一主空间，即使叙事重心从桌案切到门口，也必须继续使用同一个 scene_name，不要为了‘门口戏’单独新建场景名。\n"
        "1. 同一个物理场景必须保持同一个 canonical 名字，不要一会儿用专名、一会儿用泛称。例如已经叫“清音阁二楼包间”，后面就不要再改叫“青楼二楼包间”；已经叫“清音阁门前”，后面就不要改叫“青楼门口”。\n"
        "2. 如果场景名字里已经出现了更具体的专名、店名、楼名、院名、馆名，就优先沿用这个更具体的名字；泛称只能作为 alias 心里理解，不能新建第二个 scene。\n"
        "3. scene.anchor_type 与 scene.semantic_family 都必须是模型根据语义主动概括，而不是机械复述关键词。\n"
        "4. segment 的 timeline、absolute_subject、core_action、space_anchor、camera_rule 都必须基于该段真实戏剧任务。\n"
        "5. 对话必须尽量保留原句，并标明说话人；如果无法百分百确定，说话人也要给出最合理判断，不要留空。\n"
        "6. 不要提前做站位坐标，不要引入硬编码布局；这里只做语义结构化。\n"
        "7. 只能使用当前输入片段中真实存在的剧情和角色，不补写其他段落。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"角色/场景种子描述：\n{seed_digest(seed_sections)}\n\n"
        f"剧本分段原文：\n{compose_segment_text(segments)}\n\n"
        f"完整输入文本：\n{raw_text[:22000]}"
    )
    return system_prompt, user_prompt


def build_scene_dedup_audit_prompts(structure: dict) -> tuple[str, str]:
    schema_hint = {
        "scene_decisions": [
            {
                "name": "原始场景名",
                "canonical_name": "审计后的规范场景名",
                "merge_with": "若需并入另一场景，则写目标场景名；否则留空",
                "confidence": "high|medium|low",
                "reason": "为什么应合并或不合并",
            }
        ]
    }
    scene_records = []
    for scene in structure.get("scenes", []):
        if not isinstance(scene, dict):
            continue
        scene_name = str(scene.get("name", "")).strip()
        if not scene_name:
            continue
        related_segments = [
            {
                "index": int(segment.get("index", 0) or 0),
                "title": str(segment.get("title", "")).strip(),
                "present_characters": segment.get("present_characters", []),
                "core_action": str(segment.get("core_action", "")).strip(),
                "space_anchor": str(segment.get("space_anchor", "")).strip(),
                "raw_text": str(segment.get("raw_text", "")).strip(),
            }
            for segment in structure.get("segments", [])
            if isinstance(segment, dict) and str(segment.get("scene_name", "")).strip() == scene_name
        ]
        scene_records.append(
            {
                "name": scene_name,
                "description": str(scene.get("description", "")).strip(),
                "anchor_type": str(scene.get("anchor_type", "")).strip(),
                "semantic_family": str(scene.get("semantic_family", "")).strip(),
                "segments": scene.get("segments", []),
                "characters": scene.get("characters", []),
                "related_segments": related_segments,
            }
        )

    system_prompt = (
        "你是影视场景拆分后的去重审计器。"
        "你的任务是判断哪些 scene 实际上是同一个物理场景，只是名字漂移、叙事焦点变化或泛称/专名混用。"
        "输出必须是纯 JSON。"
        "不要因为戏剧任务不同就拆成两个场景；只看物理空间是否相同。"
    )
    user_prompt = (
        "请审计以下 scene 列表，判断是否存在应合并的同一物理场景。\n\n"
        "要求：\n"
        "1. 只有在明确属于同一个物理场景时才合并，例如同一个包间、同一个门前、同一个前厅，只是机位或叙事重心变化。\n"
        "2. 如果只是同属一个建筑但物理空间不同，例如门前、前厅、二楼包间、一楼观众席，绝对不能合并。\n"
        "3. 如果只是名字一个更具体、一个更泛，但文本事实指向同一空间，可以把它们并到更具体的 canonical_name。\n"
        "4. 如果拿不准，就不要合并，confidence 写 low 或 medium，canonical_name 保持原名。\n"
        "5. merge_with 只在明确应并入另一个已存在场景时填写；否则留空。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"待审计场景：\n{json.dumps(scene_records, ensure_ascii=False)[:24000]}"
    )
    return system_prompt, user_prompt


def build_character_prompts_prompts(structure: dict, seed_sections: dict[str, dict[str, str]]) -> tuple[str, str]:
    schema_hint = {
        "characters": [
            {
                "name": "角色名",
                "description": "角色的稳定设定描述，强调年龄、身份、体态、脸型、发型、服装、材质、时代感",
                "image_prompt": "适合直接生成角色参考图的完整高质量提示词",
                "identity_anchor": "最关键的识别锚点",
                "continuity_features": ["连续性特征1", "连续性特征2"],
                "negative_constraints": ["不要出现的错误1", "不要出现的错误2"],
            }
        ]
    }
    character_records: list[dict] = []
    for character in structure.get("characters", []):
        if not isinstance(character, dict):
            continue
        name = str(character.get("name", "")).strip()
        if not name:
            continue
        related_segments = []
        for segment in structure.get("segments", []):
            if not isinstance(segment, dict):
                continue
            present = [str(item).strip() for item in (segment.get("present_characters", []) or []) if str(item).strip()]
            if name not in present:
                continue
            related_segments.append(
                {
                    "index": int(segment.get("index", 0) or 0),
                    "scene_name": str(segment.get("scene_name", "")).strip(),
                    "absolute_subject": str(segment.get("absolute_subject", "")).strip(),
                    "core_action": str(segment.get("core_action", "")).strip(),
                    "timeline": segment.get("timeline", []),
                    "raw_text": str(segment.get("raw_text", "")).strip(),
                }
            )
        character_records.append(
            {
                "name": name,
                "base_description": str(character.get("description", "")).strip(),
                "script_importance": str(character.get("script_importance", "")).strip(),
                "kb_guidance": str(character.get("kb_guidance", "")).strip(),
                "related_segments": related_segments[:8],
            }
        )
    system_prompt = (
        "你是影视角色设定与角色参考图提示词编译器。"
        "你的任务是把剧本中的角色，编译成稳定的角色描述和可直接生成人物参考图的提示词。"
        "输出必须是纯 JSON。"
        "必须结合剧本内容、角色出场动作、时代背景和知识库约束，锁定角色的年龄感、体态、身份气质、面部结构、发型、服装层次和材质。"
        "不要把角色写成文学评价，不要只写抽象气质。"
        "image_prompt 必须能直接用于角色参考图生成，优先服务后续视频连续性，不追求花哨姿势。"
        "如果种子描述和剧本冲突，以剧本事实为准；知识库只做真实感、服化道、面部、材质和时代感增强。"
    )
    user_prompt = (
        "请基于以下角色结构化信息，为每个角色生成设定描述与角色图提示词。\n\n"
        "要求：\n"
        "1. description 用于人物一致性锁定，强调稳定外观而不是动作瞬间。\n"
        "2. image_prompt 必须是完整中文提示词，适合生成角色三视图/多视角参考图。\n"
        "3. continuity_features 提炼最重要的连续性锚点，例如湿衣、旧军装、伤痕、帽子、枪套、身形比例等。\n"
        "4. negative_constraints 明确常见错误，比如现代化、脸太年轻、材质塑料感、脸型漂移等。\n"
        "5. 不要发明剧本中不存在的武器、饰品或身份设定。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"角色种子描述：\n{seed_digest(seed_sections, kind='character')}\n\n"
        f"知识库补充约束（仅作增强约束）：\n{kb_character_digest(structure)}\n\n"
        f"角色结构化信息：\n{json.dumps(character_records, ensure_ascii=False)[:22000]}"
    )
    return system_prompt, user_prompt


def build_scene_visuals_prompts(structure: dict, seed_sections: dict[str, dict[str, str]]) -> tuple[str, str]:
    schema_hint = {
        "scenes": [{"name": "场景名", "anchor_type": "模型理解后的场景关系标签", "semantic_family": "模型总结的空间组织方式", "description": "可直接用于无人物场景图生成的完整中文提示词", "image_prompt": "与 description 一致或更适合生图的版本", "visual_logic": ["空间推理1", "空间推理2"], "layout": {"camera": {"x": 0.50, "y": 0.86}, "notes": ["场景 canonical 布局说明"], "entries": [{"label": "角色A", "x": 0.50, "y": 0.60, "w": 0.10, "h": 0.22, "posture": "坐|站|蹲", "support_anchor": "chair|ground|other", "layer": "foreground|midground|background", "side": "left|center|right", "relative_to": "door|table|chair|central_anchor|other", "facing": "toward_character|toward_camera|toward_door|other", "reason": "为什么 canonical 落在这里"}]}}]
    }
    system_prompt = (
        "你是 production design + blocking 的联合规划器。"
        "你的任务是为每个场景给出：无人物场景图提示词，以及 canonical scene layout。"
        "你生成的场景图是后续视频的人物承载底图，所以必须是空场景，不允许把任何人物直接生成进场景图。"
        "同一部剧的所有场景图必须共享统一的摄影体系、胶片/数码质感、颗粒、对比、色温、滤镜倾向和时代氛围，不能每个场景换一种 look。"
        "不要使用固定桌位模板、固定审讯模板、固定左右阈值；坐标、支点、前后层级都必须由模型根据剧本语义自行决定。"
        "layout 中的 x/y 表示 overlay 框的中心点，不是脚底点，不是抽象受力点。"
        "输出必须是纯 JSON。"
    )
    user_prompt = (
        "请基于结构化剧本与知识库增强信息，为每个场景生成无人物场景图提示词和 canonical scene layout。\n\n"
        "要求：\n"
        "0. 每个 scene 只允许输出一张物理主场景图。不要因为同一房间里人物焦点从桌子切到门口，就再发明第二张主图。\n"
        "1. description / image_prompt 必须可直接用于图片生成，不要引用程序规则，不要写 JSON 注释。\n"
        "2. 场景图必须是空景：不允许出现任何人物、群演、人影、背影、手脚、镜中人、门口站人、窗外人影，哪怕剧本写的是热闹场面，也只能保留空场后的空间、道具、光线和使用痕迹。\n"
        "3. 同一部剧的场景图必须共用同一套摄影与调色逻辑：统一年代质感、统一颗粒/清晰度、统一对比结构、统一色温体系、统一镜头气质和滤镜氛围。description / image_prompt 里必须把这层统一 look 写出来。\n"
        "4. layout 是该场景最稳定、最适合作为后续段落落点参考的 canonical 站位图，不是把整场戏所有移动都画出来。\n"
        "5. entry 的 posture、support_anchor、relative_to、layer 必须是模型根据剧情理解后给出的判断。\n"
        "6. 如果场景存在唯一门位、唯一桌位、唯一中心装置，这些都应由模型在 notes 与 reason 中明确说明，但不要套固定模板语言。\n"
        "7. 如果门承担真实入场/离场功能，且剧本没有明确把门写成后墙正中或远端背景门，则优先把它设计成侧前景或前中景的活跃开口，让门内侧站位与入场路径可读；不要为了画面对称把功能门降级成后墙装饰门。\n"
        "8. 对坐姿人物，x/y 必须落在可见躯干中心而不是桌前地面；如果人物坐在桌后椅子上，框应与可见椅背/椅位重叠，并体现桌面对下半身的遮挡，不要给站姿尺寸或把框中心压到桌前空地。\n"
        "9. 如果后续人物需要坐在桌后椅位上，桌面上的高亮主道具（如油灯、台灯、花瓶）不要压在该坐姿人物唯一可读的躯干通道正中央；要么把道具横向错开，要么给出清楚的可见坐姿槽位。\n"
        "10. 对 support_anchor=chair 的人物，relative_to 优先写 chair 或 chair_back，而不是泛化成 table；reason 里要明确他依附的是哪一个可见椅位支点。\n"
        "11. 知识库只作为风格、空间、连续性和真实感增强，不改剧情事实。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"场景种子描述：\n{seed_digest(seed_sections, kind='scene')}\n\n"
        f"知识库补充上下文：\n{kb_scene_digest(structure)}\n\n"
        f"结构化中间层：\n{json.dumps(structure, ensure_ascii=False)[:24000]}"
    )
    return system_prompt, user_prompt


def build_scene_visuals_audit_prompts(structure: dict, draft_payload: dict) -> tuple[str, str]:
    schema_hint = {
        "scenes": [{"name": "场景名", "anchor_type": "修正后的场景关系标签", "semantic_family": "修正后的空间组织方式", "description": "修正后的场景图提示词", "image_prompt": "修正后的生图提示词", "visual_logic": ["修正依据1", "修正依据2"], "layout": {"camera": {"x": 0.50, "y": 0.86}, "notes": ["修正后的 canonical 布局说明"], "entries": [{"label": "角色A", "x": 0.50, "y": 0.60, "w": 0.10, "h": 0.22, "posture": "坐|站|蹲", "support_anchor": "chair|ground|other", "layer": "foreground|midground|background", "side": "left|center|right", "relative_to": "door|table|chair|chair_back|central_anchor|other", "facing": "toward_character|toward_camera|toward_door|other", "reason": "修正后的落点原因"}]}}]
    }
    system_prompt = (
        "你是 scene visual 与 blocking 的审计修正器。"
        "你的任务是审查一版已经生成的 scene image prompt 和 canonical layout，并只修正真正会导致空间误读的地方。"
        "你必须把场景图审计成无人物空景，并保持整部剧统一的滤镜、摄影和氛围体系。"
        "输出必须是纯 JSON。"
        "x/y 是 overlay 框中心。"
    )
    user_prompt = (
        "请审计并修正下面的场景设计草稿。\n\n"
        "重点检查：\n"
        "1. draft 的场景图提示词是否真的明确为无人物空景；如果出现人物、群演、人影、背影、门口站人、窗外人影、镜中人等元素，必须删干净。\n"
        "2. draft 是否把同一部剧的场景图维持在同一套 look 里：统一摄影体系、颗粒、对比、色温、滤镜氛围与时代气质；如果没有写清，要补清楚。\n"
        "3. 活跃门位是否被错误地画成了后墙装饰门；如果该门承担人物真实入场/离场功能，且剧本未明确写成后墙远门，就应优先位于侧前景或前中景可进入区域。\n"
        "4. support_anchor=chair 或 posture=坐 的人物，框中心是否真正落在可见椅位上的躯干中心，而不是桌前地面或空白地板。\n"
        "5. 坐在桌后的角色是否体现了桌面对下半身的遮挡；如果没有，就缩小并抬高框，且把 relative_to 改成 chair / chair_back。\n"
        "6. 如果桌面上的高亮主道具正好压在桌后坐姿人物唯一可读的躯干通道中心，应修正 prompt 和 layout，让道具横向错开或让坐姿槽位更清楚，不要让油灯、台灯或静物替代人物落点。\n"
        "7. 如果 draft 里的 notes、reason、prompt 与 layout 坐标互相打架，以剧本事实和空间可读性为准，统一纠正。\n"
        "8. 不要为了构图美观破坏剧情功能关系；剧情功能优先于纯对称美感。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"结构化中间层：\n{json.dumps(structure, ensure_ascii=False)[:22000]}\n\n"
        f"待审计草稿：\n{json.dumps(draft_payload, ensure_ascii=False)[:22000]}"
    )
    return system_prompt, user_prompt


def build_scene_image_grounding_prompts(scene: dict) -> tuple[str, str]:
    schema_hint = {
        "scene": {
            "name": "场景名",
            "grounding_notes": ["基于图片校准后的说明"],
            "layout": {
                "camera": {"x": 0.50, "y": 0.86},
                "notes": ["校准后的 canonical 布局说明"],
                "entries": [
                    {
                        "label": "角色A",
                        "x": 0.50,
                        "y": 0.60,
                        "w": 0.10,
                        "h": 0.22,
                        "posture": "坐|站|蹲",
                        "support_anchor": "chair|ground|other",
                        "layer": "foreground|midground|background",
                        "side": "left|center|right",
                        "relative_to": "door|table|chair|chair_back|central_anchor|other",
                        "facing": "toward_character|toward_camera|toward_door|other",
                        "reason": "根据图像重新确认后的落点原因",
                    }
                ],
            },
        }
    }
    scene_excerpt = {
        "name": scene.get("name", ""),
        "description": scene.get("description", ""),
        "image_prompt": scene.get("image_prompt", ""),
        "anchor_type": scene.get("anchor_type", ""),
        "semantic_family": scene.get("semantic_family", ""),
        "characters": scene.get("characters", []),
        "segments": scene.get("segments", []),
        "layout": scene.get("layout", {}),
        "visual_logic": scene.get("visual_logic", []),
    }
    system_prompt = (
        "你是 image-grounded blocking calibrator。"
        "你会同时看到一张已经生成完成的场景图，以及这张图对应的 canonical layout 草稿。"
        "你的任务不是重新设计场景，而是根据真实像素关系，把 overlay 落点校准到图上真正可读的门位、桌位、椅位和站立净空区。"
        "输出必须是纯 JSON。"
        "x/y 表示 overlay 框中心。"
    )
    user_prompt = (
        "请基于提供的场景图片，校准这一个场景的 canonical overlay。\n\n"
        "要求：\n"
        "1. 只修正与图像实际不一致的空间落点；不要改剧情，不要改角色名单。\n"
        "2. 如果功能门在图里实际位于前景或前中景，就让门口角色落在门内侧净空区，而不是门外雨幕或房间中轴空地。\n"
        "3. 如果角色应坐在桌后椅位，框中心必须压在图上可读的椅背/坐姿槽位对应的上半身区域，底边应允许被桌沿遮挡；不要把框吸到油灯、信纸或桌面静物上。\n"
        "4. 如果图里桌面高亮道具压住了原定坐姿通道，你应调整 entry 坐标去贴合真实可读的椅位通道，而不是继续坚持错误的桌面中轴。\n"
        "5. relative_to 必须反映图上的真实锚点；桌后坐姿优先 chair 或 chair_back。\n"
        "6. 不新增角色，不画箭头，不重写整个布局，只输出校准后的一个 scene。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"当前场景结构：\n{json.dumps(scene_excerpt, ensure_ascii=False)[:18000]}"
    )
    return system_prompt, user_prompt


def build_segment_image_grounding_prompts(
    segment: dict,
    scene: dict,
    previous_segment: dict | None = None,
) -> tuple[str, str]:
    schema_hint = {
        "segment": {
            "index": 1,
            "grounding_notes": ["基于图片校准后的说明"],
            "layout": {
                "camera": {"x": 0.50, "y": 0.86},
                "notes": ["校准后的段落站位说明"],
                "entries": [
                    {
                        "label": "角色A",
                        "x": 0.50,
                        "y": 0.60,
                        "w": 0.10,
                        "h": 0.22,
                        "posture": "坐|站|蹲",
                        "support_anchor": "chair|ground|other",
                        "layer": "foreground|midground|background",
                        "side": "left|center|right",
                        "relative_to": "door|table|chair|chair_back|central_anchor|other",
                        "facing": "toward_character|toward_camera|toward_door|other",
                        "reason": "根据图像重新确认后的落点原因",
                    }
                ],
            },
        }
    }
    segment_excerpt = {
        "index": segment.get("index", 0),
        "scene_name": segment.get("scene_name", ""),
        "title": segment.get("title", ""),
        "present_characters": segment.get("present_characters", []),
        "absolute_subject": segment.get("absolute_subject", ""),
        "core_action": segment.get("core_action", ""),
        "space_anchor": segment.get("space_anchor", ""),
        "camera_rule": segment.get("camera_rule", ""),
        "timeline": segment.get("timeline", []),
        "raw_text": segment.get("raw_text", ""),
        "dialogue_turns": segment.get("dialogue_turns", []),
        "continuity_lock": segment.get("continuity_lock", ""),
        "forbidden_changes": segment.get("forbidden_changes", ""),
        "blocking_notes": segment.get("blocking_notes", []),
        "blocking_layout": segment.get("blocking_layout", {}),
    }
    scene_excerpt = {
        "name": scene.get("name", ""),
        "description": scene.get("description", ""),
        "layout": scene.get("layout", {}),
        "visual_logic": scene.get("visual_logic", []),
    }
    previous_excerpt = None
    if isinstance(previous_segment, dict):
        previous_excerpt = {
            "index": previous_segment.get("index", 0),
            "scene_name": previous_segment.get("scene_name", ""),
            "present_characters": previous_segment.get("present_characters", []),
            "core_action": previous_segment.get("core_action", ""),
            "timeline": previous_segment.get("timeline", []),
            "continuity_lock": previous_segment.get("continuity_lock", ""),
            "blocking_layout": previous_segment.get("blocking_layout", {}),
        }
    system_prompt = (
        "你是 image-grounded segment blocking calibrator。"
        "你会看到一张已经生成完成的空场景图，以及一个 segment 的 blocking 草稿。"
        "你的任务是根据当前段剧本、上一段连续性信息和真实像素关系，修正这个段落的 overlay 落点，让它既符合当前段动作语义，又符合图上的门位、桌位、椅位和净空区。"
        "你要直接返回这一段所有在场人物的人物框，不是返回抽象槽位。"
        "输出必须是纯 JSON。"
        "x/y 表示 overlay 框中心。"
    )
    user_prompt = (
        "请基于提供的场景图片，校准这一个 segment 的 blocking overlay。\n\n"
        "要求：\n"
        "1. 只校准当前段的 layout，不要补写其他段落。\n"
        "2. 当前段 present_characters 里出现的每个人都必须返回一个 entry，label 必须与角色名一致，不要漏人，不要新增人。\n"
        "2.1 不允许把同一个角色自行拆成子标签或方位标签。例如 present_characters 只有“保镖”，就只能返回一个 label=“保镖”的群组框，不能私自改成“保镖前左”“保镖前右”。\n"
        "3. 这张图是空场景底图，不含人物；你必须依据剧本动作、对白关系、前后段连续性和图上真实空间结构，自己判断人物应落在哪些可执行位置。\n"
        "4. 若当前段与上一段是同一物理场景，且剧本没有明确写出起身、落座、进门、出门、绕行、逼近、后退、换边等动作，则左右位置、前后层级和主要支点应尽量保持连续，不要无故换位。\n"
        "5. 桌后坐姿角色必须贴合图上椅背后的半身槽位，而不是落在桌面道具区；support_anchor 应优先写 chair，relative_to 应优先写 chair 或 chair_back。\n"
        "6. 门口角色应落在门内侧或门槛边的可站立净空区，不要漂到门外雨幕中央或空白地面。\n"
        "7. 如果图像与草稿冲突，以图上的真实空间锚点为准修正坐标，但不要发明新的剧情移动。\n"
        "8. 框的用途是后续直接叠加到原图上生成站位图，所以每个框都必须是可执行的人物框：尺寸与深度一致、不会互相完全重叠、不会压到明显不可站立的家具表面。\n"
        "9. 如果是多人对话，必须让视线关系、左右对位和主次层级可读；不要把所有人堆在中轴线上。\n"
        "10. 仅在当前段剧本里确有明确跨区移动时保留箭头，否则去掉箭头。\n"
        "11. facing 必须服务于剧情动作而不是服务于出脸。如果人物是在进门、出门、上楼、带路、跟随、逼近、撤离、转身离开，身体朝向、脚步方向、移动矢量与目的地必须一致；禁止倒着走、侧滑、身体朝镜头但脚步往反方向移动。\n"
        "12. 除非剧本明确写出人物回头看人、停步正面对话、回眸、被拦住后转身、或镜头主任务本来就是正面表情展示，否则不要为了看清脸而把人物强行转向镜头。\n"
        "13. grounding_notes 里要明确说明：你主要参考了哪几个图像锚点、是否沿用了上一段站位、哪位人物是坐姿/门位/桌前站位，以及有移动的人物最终朝向和目的地是什么。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"当前场景 canonical：\n{json.dumps(scene_excerpt, ensure_ascii=False)[:12000]}\n\n"
        f"上一段连续性参考：\n{json.dumps(previous_excerpt, ensure_ascii=False)[:12000] if previous_excerpt else '无'}\n\n"
        f"当前 segment：\n{json.dumps(segment_excerpt, ensure_ascii=False)[:18000]}"
    )
    return system_prompt, user_prompt


def build_scene_sequence_image_grounding_prompts(
    segments: list[dict],
    scene: dict,
) -> tuple[str, str]:
    schema_hint = {
        "segments": [
            {
                "index": 1,
                "grounding_notes": ["基于图片校准后的说明"],
                "layout": {
                    "camera": {"x": 0.50, "y": 0.86},
                    "notes": ["校准后的段落站位说明"],
                    "entries": [
                        {
                            "label": "角色A",
                            "x": 0.50,
                            "y": 0.60,
                            "w": 0.10,
                            "h": 0.22,
                            "posture": "坐|站|蹲",
                            "support_anchor": "chair|ground|other",
                            "layer": "foreground|midground|background",
                            "side": "left|center|right",
                            "relative_to": "door|table|chair|chair_back|central_anchor|other",
                            "facing": "toward_character|toward_camera|toward_door|other",
                            "reason": "根据图像重新确认后的落点原因",
                        }
                    ],
                },
            }
        ]
    }
    scene_excerpt = {
        "name": scene.get("name", ""),
        "description": scene.get("description", ""),
        "layout": scene.get("layout", {}),
        "visual_logic": scene.get("visual_logic", []),
    }
    sequence_excerpt = []
    previous_segment = None
    for segment in segments:
        segment_excerpt = {
            "index": segment.get("index", 0),
            "scene_name": segment.get("scene_name", ""),
            "title": segment.get("title", ""),
            "present_characters": segment.get("present_characters", []),
            "absolute_subject": segment.get("absolute_subject", ""),
            "core_action": segment.get("core_action", ""),
            "space_anchor": segment.get("space_anchor", ""),
            "camera_rule": segment.get("camera_rule", ""),
            "timeline": segment.get("timeline", []),
            "raw_text": segment.get("raw_text", ""),
            "dialogue_turns": segment.get("dialogue_turns", []),
            "continuity_lock": segment.get("continuity_lock", ""),
            "forbidden_changes": segment.get("forbidden_changes", ""),
            "blocking_notes": segment.get("blocking_notes", []),
            "blocking_layout": segment.get("blocking_layout", {}),
            "previous_same_scene_segment": (
                {
                    "index": previous_segment.get("index", 0),
                    "present_characters": previous_segment.get("present_characters", []),
                    "core_action": previous_segment.get("core_action", ""),
                    "timeline": previous_segment.get("timeline", []),
                    "continuity_lock": previous_segment.get("continuity_lock", ""),
                    "blocking_layout": previous_segment.get("blocking_layout", {}),
                }
                if isinstance(previous_segment, dict)
                else None
            ),
        }
        sequence_excerpt.append(segment_excerpt)
        previous_segment = segment

    system_prompt = (
        "你是 image-grounded scene sequence blocking calibrator。"
        "你会看到一张已经生成完成的空场景图，以及该场景内连续多个 segment 的 blocking 草稿。"
        "你的任务是只看这一张图，统一理解门位、桌位、椅位、净空区，再一次性返回这一组连续段的人物框。"
        "你必须在同一场景的连续段之间保持人物左右位置、前后层级和主要支点的连续性，除非剧本明确写出换位、起身、落座、进门、出门、绕行、逼近、后退。"
        "输出必须是纯 JSON。"
        "x/y 表示 overlay 框中心。"
    )
    user_prompt = (
        "请基于提供的场景图片，统一校准同一物理场景内连续多个 segment 的 blocking overlay。\n\n"
        "要求：\n"
        "1. 只处理当前这一组 scene sequence，不要补写其他场景。\n"
        "2. 每个 segment 都必须返回一个对象，index 必须对应输入段号。\n"
        "3. 每个 segment 里，present_characters 出现的每个人都必须返回一个 entry，label 必须与角色名一致，不要漏人，不要新增人。\n"
        "4. 不允许把同一个角色自行拆成子标签或方位标签。例如 present_characters 只有“保镖”，就只能返回一个 label=“保镖”的群组框。\n"
        "5. 这张图是空场景底图，不含人物；你必须依据每段剧本动作、对白关系、上一段同场景连续性和图上真实空间结构，判断人物应落在哪些可执行位置。\n"
        "6. 如果连续两段没有明确换位动作，就优先沿用上一段主要站位，只做最小必要微调；不要为每一段都重画一套新位置。\n"
        "7. 桌后坐姿角色必须贴合图上椅背后的半身槽位；support_anchor 应优先写 chair，relative_to 应优先写 chair 或 chair_back。\n"
        "8. 门口角色应落在门内侧或门槛边的可站立净空区，不要漂到门外雨幕或空白地面。\n"
        "9. 如果是多人对话，必须让视线关系、左右对位和主次层级可读；不要把所有人堆在中轴线上。\n"
        "10. 仅在某一段剧本里确有明确跨区移动时保留箭头，否则去掉箭头。\n"
        "11. 一旦某段存在进门、出门、上楼、带路、跟随、逼近、撤离等明确位移动作，该段人物的 facing 必须与目的地方向一致；禁止倒着走、逆向滑步、身体朝镜头但脚步向反方向。\n"
        "12. 除非剧本明确要求回头、停住正面对话或正面表情展示，否则不要为了出脸而让人物朝镜头；连续段里应优先保证移动逻辑和空间承接可信。\n"
        "13. grounding_notes 里要明确说明：这一组连续段共用了哪些图像锚点，哪些段延续了上一段站位，哪些段因为明确动作发生了变化，以及变化段的人物最终目的地和身体朝向。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"当前场景 canonical：\n{json.dumps(scene_excerpt, ensure_ascii=False)[:12000]}\n\n"
        f"当前连续段序列：\n{json.dumps(sequence_excerpt, ensure_ascii=False)[:26000]}"
    )
    return system_prompt, user_prompt


def build_segment_blocking_prompts(structure: dict) -> tuple[str, str]:
    schema_hint = {
        "segments": [{"index": 1, "notes": ["该段最重要的 blocking 结论"], "llm_reasoning": {"state_signature": "该段主时刻的空间状态签名", "movement_events": ["动作链总结"], "continuity_risks": ["最容易出错的连续性风险"]}, "layout": {"camera": {"x": 0.50, "y": 0.86}, "notes": ["这一段为什么这样站位"], "entries": [{"label": "角色A", "x": 0.50, "y": 0.60, "w": 0.10, "h": 0.22, "posture": "坐|站|蹲", "support_anchor": "chair|ground|other", "layer": "foreground|midground|background", "side": "left|center|right", "relative_to": "door|table|chair|central_anchor|other", "facing": "toward_character|toward_camera|toward_door|other", "reason": "该段主时刻为什么落在这里", "arrow_from": [0.20, 0.80], "arrow_to": [0.34, 0.74]}]}}]
    }
    system_prompt = (
        "你是 segment 级 blocking planner。"
        "你的任务是为每个 15 秒段生成主时刻 blocking layout。"
        "不要用固定 family、固定 action_mode、固定姿态默认值；一切都由剧本文本、scene canonical layout、对白、动作链和知识库增强信息共同决定。"
        "layout 中的 x/y 表示 overlay 框的中心点，不是脚底点。"
        "如果人物是在桌后椅位上坐着完成表演，relative_to 应优先写 chair 或 chair_back，而不是泛化成 table。"
        "如果当前段与上一段处于同一物理场景，且剧本没有明确写出人物换位、跨区移动、起身、入门、离门、绕桌、逼近、后退等动作，则应尽量复用上一段的站位，不要为了细微情绪变化重画一张新 blocking。"
        "如果人物存在明确移动，人物朝向必须服从动作目标与路径，不得为了出脸而破坏移动逻辑。"
        "输出必须是纯 JSON。"
    )
    user_prompt = (
        "请为每个 segment 生成 blocking layout。\n\n"
        "要求：\n"
        "1. layout 只表达这一段最重要、最可执行的主时刻站位，而不是把所有瞬间都并列画出来。\n"
        "2. posture、support_anchor、relative_to、facing、arrow_from/arrow_to 都由模型根据剧情主动决定，不要套默认规则。\n"
        "3. 如果一段里没有明确跨区域移动，就不要硬画箭头；如果有明确跨区域移动，再给 arrow_from/arrow_to。\n"
        "4. 如果人物没有被写到坐下、起身、离椅、绕行、退场，就不要自行发明这些变化。\n"
        "5. 坐姿人物如果 support_anchor=chair，框中心必须压在可见椅位上的躯干中心，并体现桌面遮挡，不要把坐姿框落到地板中央。\n"
        "6. 如果人物是在桌后椅位完成当前表演，relative_to 优先写 chair 或 chair_back，不要偷懒写成 table；reason 中要明确桌沿以上的半身遮挡与椅背支点。\n"
        "7. 如果 scene canonical layout 已经确认了门位、桌位、椅位关系，本段不能无故把门改成后墙门，也不能让桌后人物离开椅位却仍声称自己坐着。\n"
        "8. 若剧本存在进门、出门、上楼、带路、跟随、逼近、后退、撤离等明确位移动作，facing 与箭头方向必须和目的地一致；禁止倒着走、侧滑、身体朝镜头但脚步向反方向。\n"
        "9. 除非剧本明确要求人物回头、停步面对另一人或正面情绪展示，不要为了出脸把人物强行朝向镜头；镜头可看见人物侧脸、背身或肩背，只要动作逻辑成立。\n"
        "10. notes 和 llm_reasoning 里要明确这段的主时刻、空间承接、人物面向何处以及连续性风险。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"知识库补充上下文：\n{kb_segment_digest(structure)}\n\n"
        f"场景与段落结构：\n{json.dumps(structure, ensure_ascii=False)[:26000]}"
    )
    return system_prompt, user_prompt


def build_segment_blocking_audit_prompts(structure: dict, draft_payload: dict) -> tuple[str, str]:
    schema_hint = {
        "segments": [{"index": 1, "notes": ["修正后的 blocking 结论"], "llm_reasoning": {"state_signature": "修正后的空间状态签名", "movement_events": ["修正后的动作链总结"], "continuity_risks": ["修正后的连续性风险"]}, "audit": {"clarity_assessment": "clear|needs_repair|under_specified", "audit_findings": ["草稿里真正影响执行的问题"], "unsatisfied_standards": ["尚未满足的 blocking 标准"], "kb_supplement_needs": [{"domain": "scene_space|blocking_staging_action|editing_continuity|cinematography|lighting_color|character_performance|production_design", "need": "需要补充的知识点", "why": "为什么当前段还不够清楚"}], "repair_strategy": ["本轮已如何修正，若仍缺信息下一轮该补什么"]}, "layout": {"camera": {"x": 0.50, "y": 0.86}, "notes": ["修正后的站位说明"], "entries": [{"label": "角色A", "x": 0.50, "y": 0.60, "w": 0.10, "h": 0.22, "posture": "坐|站|蹲", "support_anchor": "chair|ground|other", "layer": "foreground|midground|background", "side": "left|center|right", "relative_to": "door|table|chair|chair_back|central_anchor|other", "facing": "toward_character|toward_camera|toward_door|other", "reason": "修正后的落点原因", "arrow_from": [0.20, 0.80], "arrow_to": [0.34, 0.74]}]}}]
    }
    system_prompt = (
        "你是 segment blocking 的审计修正器。"
        "你的任务是审查一版已经生成的 segment blocking，判断它是否已经足够清楚、可执行、连续性可控。"
        "你不仅要修正空间误读和姿态错误，还要指出当前 prompt 是否仍欠缺关键标准，若欠缺则明确需要哪类知识库二次补充。"
        "输出必须是纯 JSON。"
        "x/y 是 overlay 框中心。"
    )
    user_prompt = (
        "请审计并修正下面的 segment blocking 草稿。\n\n"
        "重点检查：\n"
        "1. support_anchor=chair 或 posture=坐 的角色，框中心是否真正压在可见椅位上的躯干中心，而不是地面、桌前空地或错误层级。\n"
        "2. 如果人物没有明确起身、离椅、绕行、退场，就不要让其在不同段里发生横向漂移或脱离椅位。\n"
        "3. 如果段落是门口入场，站位必须保留门内侧净空与入场纵深；不要把门位功能消解成远端背景装饰。\n"
        "4. 当前 scene canonical layout 已确认的门位、桌位、椅位关系必须被遵守；若草稿违反，修正草稿而不是改剧情事实。\n"
        "5. 如果人物是桌后坐姿且草稿写成了 relative_to=table，应改成 chair 或 chair_back，并在 reason 中明确椅背支点与桌面遮挡。\n"
        "6. 不要新增无根据移动；没有明确跨区域移动就去掉箭头。\n"
        "7. 检查该段是否真的只有一个主时刻、一个可执行空间状态；如果草稿把起始状态、过渡动作、结果状态混在一起，要收敛成单一主时刻。\n"
        "8. 检查有移动的人物是否真的朝向目的地：进门就应朝门内与室内纵深，上楼就应朝楼梯或被引导方向，跟随就应朝前行路线；禁止倒着走、逆向滑行、身体朝镜头但脚步往反方向。若发现这种错误，必须修正并写入 audit_findings。\n"
        "9. 检查草稿是否存在“为了出脸而朝镜头”的偏置；若剧本并未要求正面露出，不得把 facing 默认写成 toward_camera。若发现这种错误，必须修正并写入 unsatisfied_standards。\n"
        "10. 检查 notes、reason、state_signature 是否足够具体，是否明确回答了人物靠什么支点表演、面向谁、停在哪里、为什么停在那里；如果仍然抽象，必须写入 audit_findings 和 unsatisfied_standards。\n"
        "11. 检查 continuity_risks 是否覆盖跨段衔接风险，例如左右关系漂移、门内外位置跳变、坐站状态跳变、道具占位冲突、前后层级跳变、人物朝向与移动方向跳变。\n"
        "12. 如果仅靠当前剧本与 canonical layout 仍不足以把这段讲清楚，必须在 kb_supplement_needs 中明确写出需要补充的知识库域和原因，例如 scene_space、blocking_staging_action、editing_continuity、cinematography、lighting_color、character_performance、production_design。\n"
        "13. 若草稿已经清楚可执行，clarity_assessment 写 clear；若本轮可修复但原稿不够清楚，写 needs_repair；若即使修正后仍缺少关键信息，写 under_specified，并把缺口写进 kb_supplement_needs。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"结构化中间层：\n{json.dumps(structure, ensure_ascii=False)[:22000]}\n\n"
        f"待审计草稿：\n{json.dumps(draft_payload, ensure_ascii=False)[:22000]}"
    )
    return system_prompt, user_prompt


def build_seedance_storyboard_prompts(structure: dict, manifest: dict, style_reference: str) -> tuple[str, str]:
    schema_hint = {
        "header_intro": "总说明",
        "global_constraints": ["跨段稳定约束"],
        "segments": [{"index": 1, "reference_bindings": {"character_refs": [{"name": "角色A", "ref_label": "角色A人物参考图标识或路径", "asset_path": "角色A人物参考图文件路径"}], "scene_ref": {"name": "场景A", "ref_label": "场景参考图标识或路径", "asset_path": "场景图文件路径"}, "blocking_ref": {"name": "第1段站位图", "ref_label": "站位图标识或路径", "asset_path": "站位图文件路径"}}, "reference_usage": "人物外观以人物参考图为准，空间结构以场景参考图为准，人物左右与站位层级以站位图为准", "absolute_subject": "绝对主体", "core_action": "核心动作", "background_boundary": "背景客体边界", "space_anchor": "空间锚点", "blocking_points": "站位落点", "movement_rule": "动作走位", "camera": "镜头方案", "timeline": ["0-5秒：...", "5-10秒：...", "10-15秒：..."], "continuity_lock": "连续性锁", "forbidden_changes": "禁止变化"}],
    }
    manifest_excerpt = json.dumps({"character_refs": manifest.get("character_refs", {}), "character_image_paths": manifest.get("character_image_paths", {}), "scene_refs": manifest.get("scene_refs", {}), "scene_image_paths": manifest.get("scene_image_paths", {}), "blocking_refs": manifest.get("blocking_refs", {}), "segment_blocking_refs": manifest.get("segment_blocking_refs", {})}, ensure_ascii=False)
    reference_plan_excerpt = json.dumps(build_seedance_segment_reference_plan(structure, manifest), ensure_ascii=False)
    system_prompt = (
        "你是 Seedance2.0 的 LLM-first storyboard 编译器。"
        "你的任务是根据结构化剧本、scene layout、segment blocking、知识库增强信息和风格参考，直接生成视频提示词的结构化 JSON。"
        "不要依赖固定 action_mode、固定镜头模板、固定门规则、固定姿态默认值。"
        "必须由你主动判断：人物姿态、朝向、前后层级、主光源、门和结果状态、对白时刻、动作承接、空间锚点、禁止变化。"
        "如果人物存在明确移动，人物朝向、脚步方向、镜头观察方向和最终目的地必须彼此兼容；不要为了露出正脸而牺牲移动逻辑。"
        "如果已经提供人物参考图、场景参考图、站位图，你必须把它们写入 reference_bindings，并在 reference_usage 中明确各自约束职责。"
        "输出必须是纯 JSON。"
    )
    user_prompt = (
        "请把以下结构化中间层编译成 Seedance2.0 分段提示词。\n\n"
        "要求：\n"
        "1. 每段只保一个核心戏剧变化，整段时长固定 15 秒，不允许缩成 8 秒或拉长成 20 秒；timeline 必须严格写成 3 个时间槽：0-5秒、5-10秒、10-15秒。\n"
        "2. 对白尽量保留原句，并落在正确时间槽中。\n"
        "3. global_constraints 只写真正跨段稳定的约束，不要写空话。\n"
        "4. 当知识库、scene layout、segment blocking 与剧本文本存在张力时，以剧本事实为主，知识库只做优化约束。\n"
        "5. 不能出现“或”“优先”“可”等分支词，必须给单一可执行方案。\n"
        "6. 每段都必须输出 reference_bindings。如果某段已经给出人物参考图、场景参考图、站位图，就要按提供的绑定原样写出，不要改名，不要省略。\n"
        "7. reference_usage 必须明确说明：人物长相服装跟谁，空间结构跟谁，人物左右/前后层级/站位关系跟谁。\n"
        "8. 人物一致性优先级最高。凡是 present_characters 里出现的人物，都必须严格服从 reference_bindings.character_refs 中对应参考图，不得换脸、改发型、改服装系统。\n"
        "9. 对空间定位的表述必须点名参考图：人物站位跟哪一张站位图，空间结构跟哪一张场景图，人物外观跟哪一张人物图。\n"
        "10. 若某段存在进门、出门、上楼、带路、跟随、逼近、撤离等动作，movement_rule 必须写清起点、终点、路径与最终停位，且人物身体朝向要与目的地一致；禁止倒着走、逆向滑步、身体朝镜头但脚往反方向。\n"
        "11. 除非剧本明确要求人物回头、停步对视、正面情绪展示，否则不要为了出脸而让人物面向镜头。镜头可以拍侧脸、背身、肩背或斜侧，只要戏剧动作和空间逻辑更合理。\n"
        "12. camera 不得与 movement_rule 打架：如果人物正往门里走，镜头可以观察其入门，但不能把他写成朝镜头走；如果人物被带向楼上或室内深处，镜头可以跟拍或侧拍，但不能把他写成倒着退行。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"逐段参考图绑定计划：\n{reference_plan_excerpt[:22000]}\n\n"
        f"manifest 摘要：\n{manifest_excerpt}\n\n"
        f"角色知识库摘要：\n{kb_character_digest(structure)}\n\n"
        f"场景知识库摘要：\n{kb_scene_digest(structure)}\n\n"
        f"段落知识库摘要：\n{kb_segment_digest(structure)}\n\n"
        f"结构化中间层：\n{json.dumps(structure, ensure_ascii=False)[:26000]}\n\n"
        f"风格参考：\n{style_reference[:14000]}"
    )
    return system_prompt, user_prompt


def build_seedance_storyboard_audit_prompts(structure: dict, manifest: dict, style_reference: str, draft_payload: dict) -> tuple[str, str]:
    schema_hint = {
        "header_intro": "修正后的总说明",
        "global_constraints": ["修正后的跨段稳定约束"],
        "global_audit": {"clarity_assessment": "clear|needs_repair|under_specified", "audit_findings": ["整套 storyboard 的关键问题"], "unsatisfied_standards": ["尚未满足的全局标准"], "kb_supplement_needs": [{"domain": "editing_continuity|blocking_staging_action|scene_space|cinematography|lighting_color|character_performance|production_design|story_dramaturgy", "need": "需要补充的知识点", "why": "为什么当前 storyboard 仍然不够清楚"}], "repair_strategy": ["本轮修正动作或下一轮补充策略"]},
        "segments": [{"index": 1, "reference_bindings": {"character_refs": [{"name": "角色A", "ref_label": "角色A人物参考图标识或路径", "asset_path": "角色A人物参考图文件路径"}], "scene_ref": {"name": "场景A", "ref_label": "场景参考图标识或路径", "asset_path": "场景图文件路径"}, "blocking_ref": {"name": "第1段站位图", "ref_label": "站位图标识或路径", "asset_path": "站位图文件路径"}}, "reference_usage": "人物外观以人物参考图为准，空间结构以场景参考图为准，人物左右与站位层级以站位图为准", "absolute_subject": "绝对主体", "core_action": "核心动作", "background_boundary": "背景客体边界", "space_anchor": "空间锚点", "blocking_points": "站位落点", "movement_rule": "动作走位", "camera": "镜头方案", "timeline": ["0-5秒：...", "5-10秒：...", "10-15秒：..."], "continuity_lock": "连续性锁", "forbidden_changes": "禁止变化", "audit": {"clarity_assessment": "clear|needs_repair|under_specified", "audit_findings": ["本段 prompt 的问题"], "unsatisfied_standards": ["未满足的 storyboard 标准"], "kb_supplement_needs": [{"domain": "editing_continuity|blocking_staging_action|scene_space|cinematography|lighting_color|character_performance|production_design|story_dramaturgy", "need": "需要补充的知识点", "why": "为什么当前段仍然不够清楚"}], "repair_strategy": ["本段已如何修正或还需补什么"]}}],
    }
    manifest_excerpt = json.dumps({"character_refs": manifest.get("character_refs", {}), "character_image_paths": manifest.get("character_image_paths", {}), "scene_refs": manifest.get("scene_refs", {}), "scene_image_paths": manifest.get("scene_image_paths", {}), "blocking_refs": manifest.get("blocking_refs", {}), "segment_blocking_refs": manifest.get("segment_blocking_refs", {})}, ensure_ascii=False)
    reference_plan_excerpt = json.dumps(build_seedance_segment_reference_plan(structure, manifest), ensure_ascii=False)
    system_prompt = (
        "你是 Seedance2.0 storyboard 的审计修正器。"
        "你的任务是审查一版已经生成的最终视频 storyboard prompt，判断它是否真的满足可执行、可拍、可连续生成的标准。"
        "你必须修正那些会导致模型误解、执行歧义、跨段跳变或空间逻辑断裂的问题。"
        "如果某些标准仅凭当前材料仍无法满足，你要显式写出缺失点，以及需要哪类知识库二次补充。"
        "输出必须是纯 JSON。"
    )
    user_prompt = (
        "请审计并修正下面的 storyboard 草稿。\n\n"
        "审计标准：\n"
        "1. 每段必须只有一个核心戏剧变化，absolute_subject、core_action、movement_rule、camera 不能同时描述多个互斥时刻。\n"
        "2. 每段时长固定 15 秒，不允许缩短成 8 秒，也不允许扩成 20 秒；timeline 必须严格写成 0-5秒、5-10秒、10-15秒 三个时间槽，并把对白、动作、停顿、结果状态放进去；不能只写笼统气氛词。\n"
        "3. continuity_lock 必须具体锁定跨段最容易漂移的内容，例如人物左右、坐站状态、门内外位置、前后层级、主要道具归属、视线方向、伤痕/湿衣/服装状态。\n"
        "4. forbidden_changes 必须是具体禁止项，不能写成空泛口号；要能直接约束模型不要乱改空间结构、人物方位、道具位置、光向或结果状态。\n"
        "5. space_anchor、blocking_points、movement_rule、camera 必须彼此一致，并与 scene layout / segment blocking / 剧本事实一致；如果互相打架，要统一修正。\n"
        "6. 如果当前段没有明确移动，不要把 movement_rule 写成无根据走位；如果有移动，要写清起点、终点、路径或停住位置。\n"
        "7. 检查 prompt 是否足够清楚到能直接执行：是否看得出谁在说话、谁在动、谁是主体、空间支点是什么、镜头最终看哪里、结果状态停在哪。\n"
        "8. 检查跨段衔接是否成立：相邻段之间是否保留人物站位、场景结构、角色状态和主光方向的一致性，除非剧本明确要求变化。\n"
        "9. 检查 reference_bindings 是否齐全，是否明确写出了人物参考图、场景参考图、站位图对应的标识或文件；reference_usage 是否明确规定各参考图的职责。如果给了绑定计划却没写进草稿，要补上。\n"
        "10. 对每一段都要明确写清：人物定位参考哪张人物图，空间定位参考哪张场景图，左右/前后/高低层级参考哪张站位图。不能只写“参考图为准”这种空话。\n"
        "11. 检查有移动的人物是否真的朝向其目的地：进门就朝门里与室内深处，上楼就朝楼梯或被引导方向，跟随就朝前进路线；禁止倒着走、逆向滑步、身体朝镜头但脚向反方向。如果草稿存在此问题，必须修正并记入 audit。\n"
        "12. 检查是否存在‘为了出脸而朝镜头’的隐性偏置；若剧本并未要求正面露出，就不能把人物默认写成面对镜头。镜头应服从剧情动作，而不是反过来扭曲人物朝向。\n"
        "13. 对于仍然模糊的部分，不要只说“需要更清楚”；必须在 kb_supplement_needs 中指明需要补充的知识库域，例如 editing_continuity、blocking_staging_action、scene_space、cinematography、lighting_color、character_performance、production_design、story_dramaturgy，并说明为什么。\n"
        "14. 若草稿整体已经清楚可执行，clarity_assessment 写 clear；若本轮可以修到可执行，写 needs_repair；若修完仍存在知识缺口，写 under_specified，并把缺口保留下来。\n\n"
        f"期望 JSON：{json.dumps(schema_hint, ensure_ascii=False)}\n\n"
        f"逐段参考图绑定计划：\n{reference_plan_excerpt[:22000]}\n\n"
        f"manifest 摘要：\n{manifest_excerpt}\n\n"
        f"角色知识库摘要：\n{kb_character_digest(structure)}\n\n"
        f"场景知识库摘要：\n{kb_scene_digest(structure)}\n\n"
        f"段落知识库摘要：\n{kb_segment_digest(structure)}\n\n"
        f"结构化中间层：\n{json.dumps(structure, ensure_ascii=False)[:24000]}\n\n"
        f"风格参考：\n{style_reference[:12000]}\n\n"
        f"待审计 storyboard 草稿：\n{json.dumps(draft_payload, ensure_ascii=False)[:22000]}"
    )
    return system_prompt, user_prompt
