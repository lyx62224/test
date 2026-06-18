#!/usr/bin/env python3
"""
Standalone continuity-aware prompt builder with 15-second unit output.

This is the primary, generic script entry for screenplay-to-generation prompt
compilation in the post-KB workflow. It parses screenplay fragments, retrieves
relevant knowledge cards, builds continuity constraints, and emits a structured
prompt package without depending on earlier versioned builders.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

from hybrid_prompt_knowledge_retriever_v1 import HybridPromptKnowledgeRetriever


ANCHOR_PREFIXES = ("尾帧锚定：", "全局状态更新：", "道具状态：", "音效：")
SPLIT_SHOT_PREFIX = "镜头1（0-"
SCENE_LINE_PREFIXES = ("内景", "外景", "INT", "EXT")
SEGMENT_HEADER_RE = re.compile(r"^第\d+段（[^）]+）[:：]")
SHOT_ACTION_HINTS = (
    "站在", "坐在", "站定", "看向", "看着", "低头", "抬头", "抬眼", "点头", "后退", "转身",
    "走到", "走向", "伸向", "拿起", "递给", "接过", "攥成拳", "推开", "跨出", "敬礼", "开口",
    "说道", "问道", "答道", "喊道", "沉默", "靠近", "停顿", "望向", "盯着",
)
START_STATE_TOKENS = (
    "站在", "坐在", "蹲在", "半蹲", "站姿", "坐姿", "原地", "门口", "桌旁", "桌后", "墙边", "墙角",
    "身后", "前方", "旁边", "左前侧", "右后侧", "靠右墙", "正上方", "手中", "腰间", "桌面上", "桌角",
    "地上", "边缘", "被绑", "绑在", "固定在", "位于", "在场", "已离场", "死亡", "全身湿透", "低垂着头",
)
TRANSITION_ACTION_TOKENS = (
    "站起身", "起身", "直起身", "缓缓站起", "转身", "回身", "后退", "退回", "走回", "走向", "迈步",
    "跨出", "松开", "放下", "抽出", "举起", "抬臂", "推开", "绕过", "靠近",
)
COMMON_SURNAMES = (
    "赵钱孙李周吴郑王冯陈褚卫蒋沈韩杨朱秦尤许何吕施张孔曹严华金魏陶姜"
    "戚谢邹喻柏水窦章云苏潘葛奚范彭郎鲁韦昌马苗凤花方俞任袁柳鲍史唐费"
    "廉岑薛雷贺倪汤滕殷罗毕郝邬安常乐于时傅皮卞齐康伍余元卜顾孟平黄和"
    "穆萧尹姚邵湛汪祁毛禹狄米贝明臧计伏成戴谈宋茅庞熊纪舒屈项祝董梁杜"
    "阮蓝闵席季麻强贾路娄危江童颜郭梅盛林刁钟徐邱骆高夏蔡田樊胡凌霍虞"
    "万支柯昝管卢莫经房裘缪干解应宗丁宣贲邓郁单杭洪包诸左石崔吉龚程嵇"
    "邢滑裴陆荣翁荀羊於惠甄曲家封芮羿储靳汲邴糜松井段富巫乌焦巴弓牧隗"
    "山谷车侯宓蓬全郗班仰秋仲伊宫宁仇栾暴甘钭厉戎祖武符刘景詹束龙叶幸"
    "司韶郜黎蓟薄印宿白怀蒲台从鄂索咸籍赖卓蔺屠蒙池乔阴鬱胥能苍双闻莘"
    "党翟谭贡劳逄姬申扶堵冉宰郦雍却璩桑桂濮牛寿通边扈燕冀郏浦尚农温别"
    "庄晏柴瞿阎充慕连茹习宦艾鱼容向古易慎戈廖庾终暨居衡步都耿满弘匡国"
    "文寇广禄阙东欧殳沃利蔚越夔隆师巩厍聂晁勾敖融冷訾辛阚简饶空曾沙乜"
    "养鞠须丰巢关蒯相查后荆红游竺权逯盖益桓公"
)
GENERIC_NAME_BLACKLIST = {
    "摄影机", "背景", "门口", "桌面", "场景", "镜头", "全景", "中景", "近景", "特写", "固定",
    "前景", "后景", "环境", "人物", "关系", "位置", "参考图", "动作链", "空间锚点", "画面基底",
    "声音环境", "连续性", "状态更新", "尾帧锚定", "光线约束", "镜头语言", "主体动作",
    "门被", "音效", "说到", "然后", "右手", "左手", "场景图", "关系图", "站姿", "坐姿",
    "他的", "她的", "他们", "两人", "男人", "女人", "自己", "一只", "一名", "整个", "然后他",
}
ROLE_SUFFIXES = (
    "队长", "同志", "先生", "女士", "老师", "主任", "老板", "医生", "大夫", "小姐", "长官",
    "师傅", "教官", "组长", "处长", "局长", "营长", "连长",
)
GENERIC_ROLE_NAMES = {
    "凶手", "杀手", "保镖", "司机", "门童", "引路员", "侍者", "侍女", "服务员", "店员", "伙计",
    "观众", "路人", "秘书", "助理", "护士", "警察", "军官", "官员", "老板娘", "舞女", "演员",
}
PERSON_EXCLUDE_SUBSTRINGS = {
    "场景", "环境", "位置", "关系", "站位", "墙面", "墙壁", "桌面", "桌子", "门口", "门前", "门外",
    "雨声", "雷声", "音效", "画面", "镜头", "背景", "前景", "后景", "光线", "状态", "动作", "声音",
    "嗓音", "语气", "目光", "视线", "胸膛", "眉骨", "嘴角", "手指", "右手", "左手", "下巴", "喉结",
    "拳头", "肩膀", "衣角", "服装", "发型", "表情", "道具", "物件", "字幕", "旁白", "机位", "运镜",
}
OBJECT_CASE_PREFIXES = ("在", "向", "朝", "对", "给", "和", "与", "跟", "把", "被", "从")
OBJECT_CASE_SUFFIXES = ("脸上", "脸", "方向", "身后", "拳头", "肩上", "肩胛骨", "胸口", "桌面", "门口", "桌旁")
SPEECH_HINTS = ("说", "说道", "问", "问道", "答", "答道", "喊", "喊道", "嗓音", "声音", "语气", "语速", "开口")
SUBJECT_ACTION_HINTS = (
    "站", "坐", "抬", "低", "点", "走", "看", "盯", "望", "转", "接", "拿", "递", "推", "握", "松",
    "攥", "挺", "咬", "呼", "沉", "眉", "嘴", "喉", "视线", "目光", "嗓音", "语速",
)
KEY_PROP_TOKENS = (
    "枪", "刀", "匕首", "文件", "信件", "纸张", "钥匙", "包", "公文包", "箱", "酒杯", "茶杯", "茶壶",
    "折扇", "团扇", "帽", "汽车", "门", "门帘", "灯", "灯笼", "绳", "电话", "药", "烟", "打火机",
)
NAME_MIDDLE_BLACKLIST_CHARS = {"在", "向", "对", "给", "和", "与", "把", "被", "从", "往", "朝", "于"}
SCENE_ENVIRONMENT_TOKENS = (
    "地窖", "地下室", "审讯室", "牢房", "铁椅", "吊灯", "青砖墙", "砖墙", "渗水", "旧木桌",
    "农房", "主屋", "屋内", "木门", "门口", "门板", "门轴", "夯土地", "油灯", "桌后", "桌旁",
    "巷口", "街道", "石板路", "舞台", "观众席", "大厅", "包间", "茶馆", "银行", "柜台",
    "房间", "走廊", "墙面", "墙壁", "窗边", "雨幕",
)
STRONG_SCENE_TOKENS = ("地窖", "地下室", "街道", "巷口", "大厅", "包间", "舞台", "观众席", "银行", "茶馆", "农房", "主屋")


@dataclass
class ShotBlock:
    index: int
    header: str
    text: str


@dataclass
class DialogueLine:
    speaker: str
    text: str


@dataclass
class Unit:
    index: int
    raw: str
    scene: str
    references: List[str]
    shots: List[ShotBlock]
    anchors: List[str]
    present_names: List[str]
    dialogues: List[DialogueLine]
    text_for_retrieval: str


@dataclass
class StateSnapshot:
    scene: str = ""
    props: Dict[str, str] = field(default_factory=dict)
    characters: Dict[str, str] = field(default_factory=dict)


def normalize_text(text: str) -> str:
    return (
        str(text or "")
        .replace("\r\n", "\n")
        .replace("\u00a0", " ")
        .replace("[", " [")
        .strip()
    )


def unique_preserve_order(items: Iterable[str]) -> List[str]:
    seen: Set[str] = set()
    result: List[str] = []
    for item in items:
        value = str(item).strip()
        if not value or value in seen:
            continue
        seen.add(value)
        result.append(value)
    return result


def sentence_list(text: str) -> List[str]:
    return [
        item.replace("\u3000", " ").strip()
        for item in re.split(r"[。；\n]+", str(text or ""))
        if item.strip()
    ]


def clean_dialogue_text(text: str) -> str:
    return str(text or "").replace("\u3000", " ").strip().strip("“”\"")


def format_dialogue_line(dialogue: DialogueLine) -> str:
    if not dialogue.speaker or not dialogue.text:
        return ""
    return f"{dialogue.speaker}：{dialogue.text}"


def normalize_scene_label(scene: str) -> str:
    cleaned = str(scene or "").strip().lstrip("@")
    cleaned = re.sub(r"^(?:场景|地点)\s*[：:]\s*", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip("，。； ")
    if not cleaned:
        return "未显式标注场景"
    return cleaned


def infer_scene_name(raw: str) -> str:
    explicit = re.search(r"(?:场景|地点)：([^\n]+)", raw)
    if explicit:
        return normalize_scene_label(explicit.group(1))

    segment_header = re.search(r"第\d+段，15秒，人物：[^，\n]+，场景：([^\n]+)", raw)
    if segment_header:
        return normalize_scene_label(segment_header.group(1))

    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(SCENE_LINE_PREFIXES):
            scene_header = re.sub(r"\s*\[\d.*$", "", stripped).strip()
            return normalize_scene_label(scene_header)

    inline_scene = re.search(r"((?:内景|外景)\s*[.．:：]?\s*[^\n\[]+)", raw)
    if inline_scene:
        return normalize_scene_label(inline_scene.group(1))

    return normalize_scene_label("未显式标注场景")


def build_text_for_retrieval(scene: str, references: Sequence[str], shots: Sequence[ShotBlock], anchors: Sequence[str]) -> str:
    return "\n".join(unique_preserve_order([scene] + list(references) + [shot.text for shot in shots] + list(anchors)))


def extract_scene_cues(raw: str) -> List[str]:
    cues: List[str] = []
    normalized = normalize_text(raw)

    for match in re.finditer(r"(?:背景是|背景为|场景是|位于|来到|进入)([^\n，。；]{1,18})", normalized):
        cue = match.group(1).strip("，。； []")
        if cue:
            cues.append(cue)

    for token in SCENE_ENVIRONMENT_TOKENS:
        if token in normalized:
            cues.append(token)

    return unique_preserve_order(cues)


def infer_scene_family(cues: Sequence[str], raw: str) -> str:
    text = " ".join(list(cues) + [raw])
    if any(token in text for token in ("地窖", "地下室", "审讯室", "铁椅", "吊灯", "青砖墙")):
        return "cellar"
    if any(token in text for token in ("街道", "巷口", "石板路")):
        return "street"
    if any(token in text for token in ("大厅", "舞台", "观众席", "包间")):
        return "performance_interior"
    if any(token in text for token in ("银行", "柜台")):
        return "bank"
    if any(token in text for token in ("农房", "主屋", "屋内", "油灯", "夯土地", "木门", "桌后", "桌旁")):
        return "main_room"
    return "generic_interior"


def hard_scene_reset(previous_family: str, current_family: str, current_cues: Sequence[str]) -> bool:
    if previous_family == current_family:
        return False
    if any(token in " ".join(current_cues) for token in STRONG_SCENE_TOKENS):
        return True
    return False


def aggregate_cluster_scene_label(cues: Sequence[str], family: str) -> str:
    if family == "cellar":
        return normalize_scene_label("内景. 地窖审讯室")

    if family == "street":
        return normalize_scene_label("外景. 街道路段")

    if family == "performance_interior":
        return normalize_scene_label("内景. 表演场所")

    if family == "bank":
        return normalize_scene_label("内景. 银行大厅")

    if family == "main_room":
        return normalize_scene_label("内景. 主屋房间")

    cue_set = set(cues)
    visible = "、".join(unique_preserve_order(cues)[:4])
    if cue_set:
        return normalize_scene_label(f"内景. 室内空间（{visible}）")
    return normalize_scene_label("未显式标注场景")


def parse_shot_blocks(raw: str) -> List[ShotBlock]:
    pattern = re.compile(
        r"(镜头\d（[^）]+）[:：][\s\S]*?)(?=(?:\n镜头\d（|\n尾帧锚定：|\n全局状态更新：|\n道具状态：|\n音效：|\n无BGM|\n@参考图|$))"
    )
    blocks: List[ShotBlock] = []
    for idx, match in enumerate(pattern.finditer(raw), start=1):
        block = match.group(1)
        header_match = re.match(r"(镜头\d（[^）]+）)[:：]\s*", block)
        header = header_match.group(1) if header_match else f"镜头{idx}"
        text = re.sub(r"^镜头\d（[^）]+）[:：]\s*", "", block).strip()
        blocks.append(ShotBlock(index=idx, header=header, text=text))
    return blocks


def collect_anchor_lines(raw: str) -> List[str]:
    lines = []
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith(ANCHOR_PREFIXES) or stripped.startswith("无BGM"):
            lines.append(stripped)
    return lines


def extract_reference_lines(raw: str) -> List[str]:
    return [
        line.strip()
        for line in raw.splitlines()
        if line.strip().startswith("@参考图") or "参考图" in line
    ]


def strip_dialogue_quotes(text: str) -> str:
    return re.sub(r"“[^”]{0,220}”", "", text)


def is_narrative_quote(prefix: str, quote: str, suffix: str) -> bool:
    before = clean_dialogue_text(prefix[-24:])
    after = clean_dialogue_text(suffix[:24])
    if not quote:
        return True
    if len(quote) <= 4 and ("说到" in before or "提到" in before or after.startswith("时")):
        return True
    if re.fullmatch(r"[啪嗒砰咚锵嗒嗯啊哦呀]{1,4}", quote):
        return True
    if quote.startswith(("镜头", "尾帧锚定", "全局状态更新", "道具状态", "音效")):
        return True
    if before.endswith(("这是一个", "这是种", "像是", "仿佛", "话尾")):
        return True
    if after.startswith(("的动作", "的手势", "两字", "二字", "三个字", "四个字", "时")):
        return True
    return False


def looks_like_person_name(value: str) -> bool:
    if not value or len(value) < 2 or len(value) > 5:
        return False
    if len(value) >= 2 and value[1] in NAME_MIDDLE_BLACKLIST_CHARS:
        return False
    if value in GENERIC_NAME_BLACKLIST or value in PERSON_EXCLUDE_SUBSTRINGS:
        return False
    if value[0] in {"他", "她", "它", "这", "那", "其", "某", "该", "此"}:
        return False
    if any(token in value for token in PERSON_EXCLUDE_SUBSTRINGS):
        return False
    if value in GENERIC_ROLE_NAMES:
        return True
    if any(value.endswith(suffix) and len(value) <= len(suffix) + 3 for suffix in ROLE_SUFFIXES):
        return True
    return bool(re.fullmatch(rf"[{COMMON_SURNAMES}][\u4e00-\u9fff]{{1,2}}(?:大夫|同志|先生|女士)?", value))


def normalize_name_candidate(value: str) -> str:
    cleaned = clean_dialogue_text(value).lstrip("@").strip("，。；：:,.[]（）() ")
    cleaned = re.sub(r"^(?:人物：|人物:)", "", cleaned)
    cleaned = re.sub(r"^(?:一名|一位|一个|那名|这名|那位|这位)", "", cleaned)
    cleaned = re.sub(r"^(?:拿鞭子的|绑在铁椅上的|人物站位关系参考|两人的)", "", cleaned)
    cleaned = cleaned.strip("，。；：:,.[]（）() ")
    if not cleaned:
        return ""
    if looks_like_person_name(cleaned):
        return cleaned

    role_tail = re.search(
        r"((?:[\u4e00-\u9fff]{1,3}(?:"
        + "|".join(map(re.escape, ROLE_SUFFIXES))
        + r"))|"
        + "|".join(map(re.escape, sorted(GENERIC_ROLE_NAMES)))
        + r")$",
        cleaned,
    )
    if role_tail:
        candidate = role_tail.group(1)
        if looks_like_person_name(candidate):
            return candidate

    proper_name = re.search(rf"([{COMMON_SURNAMES}][\u4e00-\u9fff]{{1,2}}(?:大夫|同志|先生|女士)?)", cleaned)
    if proper_name:
        candidate = proper_name.group(1)
        if looks_like_person_name(candidate):
            return candidate
    return ""


def collect_explicit_name_candidates(text: str) -> List[str]:
    names: List[str] = []
    for match in re.finditer(r"人物：([^\n]+?)(?:，场景：|$)", text):
        for item in re.split(r"[、，,]", match.group(1)):
            candidate = normalize_name_candidate(item)
            if candidate:
                names.append(candidate)

    for line in text.splitlines():
        stripped = line.strip()
        match = re.match(r"@参考图\s*\d+\s*(?:是|为)?\s*(.+)$", stripped)
        if not match:
            continue
        candidate = normalize_name_candidate(match.group(1))
        if candidate:
            names.append(candidate)
    return unique_preserve_order(names)


def collect_name_candidates(text: str) -> List[str]:
    names = collect_explicit_name_candidates(text)
    if names:
        return names

    role_pattern = (
        r"(?:[\u4e00-\u9fff]{1,3}(?:"
        + "|".join(map(re.escape, ROLE_SUFFIXES))
        + r")|"
        + "|".join(map(re.escape, sorted(GENERIC_ROLE_NAMES)))
        + r")"
    )
    for match in re.finditer(rf"[{COMMON_SURNAMES}][\u4e00-\u9fff]{{1,2}}(?:大夫|同志|先生|女士)?", text):
        candidate = normalize_name_candidate(match.group(0))
        if candidate:
            names.append(candidate)
    for match in re.finditer(role_pattern, text):
        candidate = normalize_name_candidate(match.group(0))
        if candidate:
            names.append(candidate)
    return unique_preserve_order(names)


def name_is_present_in_unit(name: str, raw: str) -> bool:
    if not name:
        return False
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith("@参考图") and name in stripped:
            return True
        if "人物：" in stripped and name in stripped:
            return True
    return name in strip_dialogue_quotes(raw)


def score_speaker_candidate(prefix: str, candidate: str) -> int:
    best = -10**9
    for match in re.finditer(re.escape(candidate), prefix):
        start, end = match.span()
        score = start
        before = prefix[max(0, start - 2):start]
        after = prefix[end:end + 6]

        if any(before.endswith(marker) for marker in OBJECT_CASE_PREFIXES):
            score -= 120
        if any(after.startswith(marker) for marker in OBJECT_CASE_SUFFIXES):
            score -= 40
        if any(after.startswith(marker) for marker in SPEECH_HINTS):
            score += 120
        if any(after.startswith(marker) for marker in SUBJECT_ACTION_HINTS):
            score += 60
        if len(prefix) - end <= 48:
            score += 25
        best = max(best, score)
    return best


def infer_speaker_from_prefix(prefix: str, shot_candidates: Sequence[str], last_speaker: str) -> str:
    best_name = ""
    best_score = -10**9
    for candidate in shot_candidates:
        score = score_speaker_candidate(prefix, candidate)
        if score > best_score:
            best_name = candidate
            best_score = score

    if best_name and best_score >= 0:
        return best_name
    if len(shot_candidates) == 1:
        return shot_candidates[0]
    if last_speaker:
        return last_speaker
    return ""


def extract_dialogues_from_shot(text: str, known_names: Optional[Sequence[str]] = None) -> List[DialogueLine]:
    dialogues: List[DialogueLine] = []
    last_speaker = ""
    shot_candidates = list(known_names or collect_name_candidates(text))
    for match in re.finditer(r"“([^”]{1,220})”", text):
        quote = clean_dialogue_text(match.group(1))
        prefix = text[: match.start()]
        suffix = text[match.end() :]

        if is_narrative_quote(prefix, quote, suffix):
            continue

        speaker = infer_speaker_from_prefix(prefix, shot_candidates, last_speaker)

        if speaker and speaker not in GENERIC_NAME_BLACKLIST and quote:
            dialogues.append(DialogueLine(speaker=speaker, text=quote))
            last_speaker = speaker
    return dialogues


def extract_dialogues(shots: Sequence[ShotBlock], known_names: Optional[Sequence[str]] = None) -> List[DialogueLine]:
    result: List[DialogueLine] = []
    for shot in shots:
        result.extend(extract_dialogues_from_shot(shot.text, known_names=known_names))
    return result


def parse_units(text: str) -> List[Unit]:
    normalized = normalize_text(text)
    known_names = collect_name_candidates(normalized)
    lines = normalized.split("\n")
    units: List[Unit] = []
    current: List[str] = []
    prelude: List[str] = []

    def has_terminal_marker(block_lines: Sequence[str]) -> bool:
        return any(
            line.strip().startswith(ANCHOR_PREFIXES) or line.strip().startswith("无BGM")
            for line in block_lines
        )

    def flush() -> None:
        nonlocal current
        raw = "\n".join(current).strip()
        if not raw:
            current = []
            return
        index = len(units) + 1
        scene = infer_scene_name(raw)
        shots = parse_shot_blocks(raw)
        anchors = collect_anchor_lines(raw)
        references = extract_reference_lines(raw)
        unit_known_names = unique_preserve_order(known_names + collect_explicit_name_candidates(raw))
        present_names = [name for name in unit_known_names if name_is_present_in_unit(name, raw)]
        dialogues = extract_dialogues(shots, known_names=present_names or unit_known_names)
        units.append(
            Unit(
                index=index,
                raw=raw,
                scene=scene,
                references=references,
                shots=shots,
                anchors=anchors,
                present_names=present_names,
                dialogues=dialogues,
                text_for_retrieval=build_text_for_retrieval(scene, references, shots, anchors),
            )
        )
        current = []

    for raw_line in lines:
        line = raw_line.rstrip()
        trimmed = line.strip()
        is_unit_start = trimmed.startswith(SPLIT_SHOT_PREFIX)
        is_segment_header = bool(SEGMENT_HEADER_RE.match(trimmed))

        if not current:
            if is_segment_header:
                prelude = [line]
                continue
            if is_unit_start:
                current = [item for item in prelude if item.strip()] + [line]
                prelude = []
            else:
                prelude.append(line)
            continue

        if is_segment_header:
            flush()
            prelude = [line]
            continue

        if is_unit_start:
            flush()
            current = [item for item in prelude if item.strip()] + [line]
            prelude = []
            continue

        if trimmed.startswith("@参考图") and has_terminal_marker(current):
            flush()
            prelude = [line]
            continue

        current.append(line)

    if current:
        flush()

    units = backfill_continuous_scenes(units)
    units = infer_implicit_scenes(units)
    return dedupe_carryover_dialogues(units)


def dedupe_carryover_dialogues(units: Sequence[Unit]) -> List[Unit]:
    result: List[Unit] = []
    previous_last = ""
    for unit in units:
        filtered = list(unit.dialogues)
        if filtered:
            first = format_dialogue_line(filtered[0])
            if previous_last and first == previous_last:
                filtered = filtered[1:]
        copied = Unit(
            index=unit.index,
            raw=unit.raw,
            scene=unit.scene,
            references=list(unit.references),
            shots=list(unit.shots),
            anchors=list(unit.anchors),
            present_names=list(unit.present_names),
            dialogues=filtered,
            text_for_retrieval=unit.text_for_retrieval,
        )
        if filtered:
            previous_last = format_dialogue_line(filtered[-1])
        result.append(copied)
    return result


def replace_unit_scene(unit: Unit, scene: str) -> Unit:
    return Unit(
        index=unit.index,
        raw=unit.raw,
        scene=normalize_scene_label(scene),
        references=list(unit.references),
        shots=list(unit.shots),
        anchors=list(unit.anchors),
        present_names=list(unit.present_names),
        dialogues=list(unit.dialogues),
        text_for_retrieval=build_text_for_retrieval(normalize_scene_label(scene), unit.references, unit.shots, unit.anchors),
    )


def scene_overlap_score(left: Unit, right: Unit) -> int:
    return len(set(left.present_names) & set(right.present_names))


def backfill_continuous_scenes(units: Sequence[Unit]) -> List[Unit]:
    result = list(units)
    explicit_indexes = [
        idx for idx, unit in enumerate(result)
        if unit.scene and unit.scene != "未显式标注场景"
    ]
    if not explicit_indexes:
        return result

    first_explicit_idx = explicit_indexes[0]
    first_explicit_scene = result[first_explicit_idx].scene
    for idx in range(first_explicit_idx - 1, -1, -1):
        unit = result[idx]
        if unit.scene != "未显式标注场景":
            break
        if scene_overlap_score(unit, result[first_explicit_idx]) == 0:
            break
        result[idx] = replace_unit_scene(unit, first_explicit_scene)

    for explicit_pos, explicit_idx in enumerate(explicit_indexes[:-1]):
        next_explicit_idx = explicit_indexes[explicit_pos + 1]
        current_scene = result[explicit_idx].scene
        for idx in range(explicit_idx + 1, next_explicit_idx):
            unit = result[idx]
            if unit.scene != "未显式标注场景":
                continue
            if scene_overlap_score(unit, result[explicit_idx]) == 0:
                break
            result[idx] = replace_unit_scene(unit, current_scene)

    return result


def infer_implicit_scenes(units: Sequence[Unit]) -> List[Unit]:
    if not units:
        return []

    result = list(units)
    cluster_ranges: List[Tuple[int, int]] = []
    start = 0

    for index, unit in enumerate(result):
        if unit.scene != "未显式标注场景":
            if start < index:
                cluster_ranges.append((start, index))
            start = index + 1
    if start < len(result):
        cluster_ranges.append((start, len(result)))

    for start_index, end_index in cluster_ranges:
        if start_index >= end_index:
            continue
        unlabeled = result[start_index:end_index]
        groups: List[List[int]] = []

        for offset, unit in enumerate(unlabeled):
            actual_index = start_index + offset
            cues = extract_scene_cues(unit.raw)
            family = infer_scene_family(cues, unit.raw)
            if not groups:
                groups.append([actual_index])
                continue

            previous_group = groups[-1]
            previous_unit = result[previous_group[-1]]
            previous_cues = extract_scene_cues(previous_unit.raw)
            previous_family = infer_scene_family(previous_cues, previous_unit.raw)
            overlap = len(set(cues) & set(previous_cues))
            same_people = scene_overlap_score(previous_unit, unit) > 0

            if hard_scene_reset(previous_family, family, cues):
                groups.append([actual_index])
                continue
            if family == previous_family and (overlap > 0 or same_people or family == "generic_interior"):
                previous_group.append(actual_index)
                continue
            if family == "generic_interior" and same_people:
                previous_group.append(actual_index)
                continue
            groups.append([actual_index])

        for group in groups:
            group_units = [result[idx] for idx in group]
            all_cues = unique_preserve_order([cue for unit in group_units for cue in extract_scene_cues(unit.raw)])
            group_family = infer_scene_family(all_cues, "\n".join(unit.raw for unit in group_units))
            label = aggregate_cluster_scene_label(all_cues, group_family)
            for idx in group:
                result[idx] = replace_unit_scene(result[idx], label)

    return result


def extract_present_names(text: str) -> List[str]:
    return collect_name_candidates(text)


def normalize_state_subject(subject: str) -> str:
    return subject.strip().replace("仍", "").replace("还", "").replace("已", "")


def parse_state_update(line: str, present_names: Sequence[str]) -> Optional[Tuple[str, str, str]]:
    cleaned = line.strip().strip("。；")
    if not cleaned or cleaned.startswith("无BGM"):
        return None

    for name in sorted(present_names, key=len, reverse=True):
        if not cleaned.startswith(name):
            continue
        remainder = cleaned[len(name):].lstrip("，,：: ")
        if remainder.startswith("已离开场景"):
            return ("character", name, "已离场")
        if remainder.startswith("死亡"):
            return ("character", name, "死亡")
        if remainder:
            return ("character", name, remainder)
        return ("character", name, "在场")

    move = re.match(r"^([\u4e00-\u9fff]{1,6}?)(?:仍)?从(.+?)转移至(.+)$", cleaned)
    if move:
        subject = normalize_state_subject(move.group(1))
        if subject and not looks_like_person_name(subject):
            return ("prop", subject, f"转移至{move.group(3).strip()}")

    at = re.match(r"^([\u4e00-\u9fff]{1,6}?)(?:仍)?在(.+)$", cleaned)
    if at:
        subject = normalize_state_subject(at.group(1))
        if subject and not looks_like_person_name(subject):
            return ("prop", subject, f"在{at.group(2).strip()}")

    scattered = re.match(r"^([\u4e00-\u9fff]{1,6}?)(散落.+|放回.+|位于.+)$", cleaned)
    if scattered:
        subject = normalize_state_subject(scattered.group(1))
        if subject and not looks_like_person_name(subject):
            return ("prop", subject, scattered.group(2).strip())

    return None


def filter_retrieved_cards(raw_query: str, retrieved_cards: Sequence[Dict[str, object]], top_k: int) -> List[Dict[str, object]]:
    lowered = raw_query.lower()
    allow_horror = any(term in lowered for term in ("恐怖", "惊悚", "怪物", "鬼", "惊吓"))
    allow_face_templates = any(term in lowered for term in ("微表情", "面部特写", "脸部特写", "眼神特写"))

    filtered: List[Dict[str, object]] = []
    for card in retrieved_cards:
        title = str(card.get("title", ""))
        domain = str(card.get("domain", ""))
        subdomain = str(card.get("subdomain", ""))
        card_id = str(card.get("card_id", ""))

        if not allow_horror and (
            "horror" in subdomain or "恐怖" in title or domain == "story_dramaturgy" and "genre" in subdomain
        ):
            continue
        if not allow_face_templates and (
            title.startswith("AI人物微表情提示词") or title.startswith("AI漫画情绪提示词")
        ):
            continue
        if domain == "ai_generation_vfx" and any(term in title.lower() for term in ("lora", "workflow", "comfy", "control")):
            continue
        if card_id.startswith("ai_character_micro_expression_") or card_id.startswith("ai_manga_emotion_"):
            continue

        filtered.append(card)

    return filtered[:top_k]


def extract_props_from_lines(lines: Sequence[str]) -> List[str]:
    props: List[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("音效："):
            continue
        cleaned = re.sub(r"^(道具状态：|全局状态更新：|尾帧锚定：)", "", stripped).strip()
        for part in re.split(r"[。；]", cleaned):
            value = part.strip()
            if value:
                props.append(value)
    return props


def merge_state(prev_state: StateSnapshot, unit: Unit) -> StateSnapshot:
    next_state = StateSnapshot(
        scene=unit.scene or prev_state.scene,
        props=dict(prev_state.props),
        characters=dict(prev_state.characters),
    )
    present_names = canonical_present_names_from_unit(unit)

    for line in extract_props_from_lines(unit.anchors):
        parsed = parse_state_update(line, present_names)
        if not parsed:
            continue
        kind, subject, value = parsed
        if kind == "prop":
            next_state.props[subject] = value
        elif kind == "character":
            next_state.characters[subject] = value

    for name in present_names:
        next_state.characters.setdefault(name, "在场")

    return next_state


def detect_overlapping_boundary(prev_unit: Optional[Unit], unit: Unit) -> bool:
    if not prev_unit or not prev_unit.shots or not unit.shots:
        return False

    prev_text = normalize_text(prev_unit.shots[-1].text).replace(" ", "")
    current_text = normalize_text(unit.shots[0].text).replace(" ", "")
    if not prev_text or not current_text:
        return False

    prev_clauses = [
        clause.strip()
        for sentence in sentence_list(prev_text)
        for clause in sentence.split("，")
        if len(clause.strip()) >= 6
    ]
    current_clauses = [
        clause.strip()
        for sentence in sentence_list(current_text)
        for clause in sentence.split("，")
        if len(clause.strip()) >= 6
    ]
    if not prev_clauses or not current_clauses:
        return False

    matched = [clause for clause in current_clauses if clause in prev_text]
    ratio = len(matched) / len(current_clauses)

    prev_last = format_dialogue_line(prev_unit.dialogues[-1]) if prev_unit.dialogues else ""
    current_first = format_dialogue_line(unit.dialogues[0]) if unit.dialogues else ""
    repeated_entry = any(token in current_text for token in ("门被推开", "站在门口", "双脚并拢", "敬礼")) and any(
        token in prev_text for token in ("门被推开", "站在门口", "双脚并拢", "敬礼")
    )
    return ratio >= 0.55 or (bool(prev_last) and prev_last == current_first and repeated_entry)


def has_explicit_blocking_override(unit: Unit) -> bool:
    text = " ".join([unit.raw] + unit.anchors + [shot.text for shot in unit.shots])
    return any(
        term in text
        for term in (
            "面对面", "走到", "后退", "绕过", "跨出", "已离开场景", "并肩", "站在门口", "转身面向",
            "距离不足一臂", "推开", "拉开", "坐下", "起身改位",
        )
    )


def default_blocking_constraint(scene_analysis: Dict[str, object], unit: Unit, present_names: Sequence[str]) -> str:
    if not bool(scene_analysis.get("multiple_people")):
        return ""
    if has_explicit_blocking_override(unit):
        return ""
    if len(present_names) >= 2:
        return "若本段无明确改位动作，保持已建立的人物相对站位、视线方向与镜头轴线，不通过偷换机位改变人物关系。"
    return ""


def continuity_rules(retrieved_cards: Sequence[Dict[str, object]], unit_mode: str) -> List[str]:
    domains = {str(card.get("domain", "")) for card in retrieved_cards}
    titles = {str(card.get("title", "")) for card in retrieved_cards}
    rules: List[str] = []

    if unit_mode == "standalone":
        rules.append("每个 15 秒段都必须可单独生成，片段开场先交代稳定空间、人物站位、持物和起始姿态。")
        rules.append("若动作依赖前一姿态，例如起身、转身、松手、回身、迈步，必须把前一姿态改写进本段开场状态，不能让模型自行脑补。")
        rules.append("片段内部保持动作、受力、视线和空间连续，但文本中不要依赖“上一段”“尾帧承接”才能成立。")
    elif "editing_continuity" in domains:
        rules.append("各段必须以前一段尾帧或已完成动作后的稳定状态为下一段起点。")
        rules.append("镜头切换尽量落在动作节点，保持姿态、方向、持物和受力逻辑连续。")
    if "character_performance" in domains:
        rules.append("情绪表达落到眼神、呼吸、停顿、肩颈、重心和手部变化，不只写抽象情绪词。")
    if "scene_space" in domains or "cinematography" in domains:
        rules.append("空间锚点保持稳定可读，关键人物关系不因景别变化而失真。")
    if "lighting_color" in domains:
        rules.append("同一场景内主光方向、亮暗层次和色温关系保持一致，避免无来源跳光。")
    if "props_costume_makeup_hair" in domains or "production_design" in domains:
        rules.append("同一道具、服装和场景材质保持统一称呼、统一材质逻辑和统一位置演变。")
    if "ai_generation_vfx" in domains or "delivery_evaluation_learning" in domains:
        rules.append("真实感依赖镜头、空间、动作、材质和物理反馈共同成立，不靠堆抽象画质词。")
    if "blocking_staging_action" in domains:
        rules.append("动作必须有明确空间路径与接触支点，不能出现无因靠近、无因递接或无因转身。")
    if "真实感提示词堆栈模板" in titles:
        rules.append("生成提示词至少交代主体、场景、主动作、镜头、细节反馈和连续性约束。")

    if not rules:
        rules.append("保持人物、场景、道具和动作链条稳定连续，不引入无来源变化。")
    return unique_preserve_order(rules)


def build_global_bible(units: Sequence[Unit], retrieved_cards: Sequence[Dict[str, object]]) -> Dict[str, object]:
    state = StateSnapshot()
    scenes: List[str] = []
    names: List[str] = []
    prop_hints: List[str] = []

    for unit in units:
        if unit.scene:
            scenes.append(unit.scene)
        names.extend(unit.present_names)
        prop_hints.extend(extract_props_from_lines(unit.anchors))
        state = merge_state(state, unit)

    return {
        "scenes": unique_preserve_order(scenes),
        "names": unique_preserve_order(names),
        "prop_hints": unique_preserve_order(prop_hints),
        "prop_summary": [f"{key}{value}" for key, value in state.props.items()],
        "character_summary": [f"{key}：{value}" for key, value in state.characters.items()],
        "rules": [],
    }


def summarize_shot(shot: ShotBlock) -> Tuple[str, str]:
    sentences = sentence_list(shot.text)
    framing = sentences[0] if sentences else shot.header
    action = "；".join(sentences[1:5]) if len(sentences) > 1 else shot.text
    return framing, action


def extract_tail_clauses(text: str, limit: int = 2) -> List[str]:
    clauses: List[str] = []
    for sentence in sentence_list(text):
        for clause in sentence.split("，"):
            cleaned = clause.strip("。；， ")
            if cleaned:
                clauses.append(cleaned)
    return clauses[-limit:]


def clause_is_anchor_worthy(clause: str, present_names: Sequence[str]) -> bool:
    if any(name in clause for name in present_names):
        return True
    if any(token in clause for token in KEY_PROP_TOKENS):
        return True
    if any(token in clause for token in ("已离开场景", "死亡", "站姿", "坐姿", "站在", "坐在", "门口", "桌旁", "桌后", "原地")):
        return True
    return False


def split_visual_bit(bit: str, present_names: Sequence[str]) -> List[str]:
    stripped = bit.strip("。；， ")
    if not stripped:
        return []
    parts = [part.strip("。；， ") for part in stripped.split("；") if part.strip("。；， ")]
    result: List[str] = []
    for part in parts:
        matched_names = [name for name in present_names if name in part]
        if len(matched_names) >= 2 and "，" in part:
            comma_parts = [item.strip("。；， ") for item in part.split("，") if item.strip("。；， ")]
            result.extend(comma_parts)
        else:
            result.append(part)
    return result


def canonical_present_names_from_unit(unit: Unit) -> List[str]:
    explicit = set(collect_explicit_name_candidates(unit.raw))
    speakers = {dialogue.speaker for dialogue in unit.dialogues if looks_like_person_name(dialogue.speaker)}
    generic_roles = {name for name in GENERIC_ROLE_NAMES if name in unit.raw}
    filtered: List[str] = []
    for name in unit.present_names:
        if not looks_like_person_name(name):
            continue
        if (
            name in explicit
            or name in speakers
            or name in generic_roles
            or any(name.endswith(suffix) for suffix in ROLE_SUFFIXES)
            or unit.raw.count(name) >= 2
        ):
            filtered.append(name)
    return unique_preserve_order(filtered) or [name for name in unit.present_names if looks_like_person_name(name)] or list(unit.present_names)


def extract_visual_end_state(unit: Unit) -> List[str]:
    present_names = canonical_present_names_from_unit(unit)
    person_bits: List[str] = []
    prop_bits: List[str] = []
    current_props = extract_props_from_lines(unit.anchors)

    for item in current_props:
        if any(marker in item for marker in ("无BGM", "无字幕")):
            continue
        if any(token in item for token in ("已离开场景", "死亡", "站在", "坐在", "位置在", "转移至", "桌面边缘", "腰间枪套", "右手中", "散落")):
            target = person_bits if any(name in item for name in present_names) or any(token in item for token in ("已离开场景", "死亡", "站在", "坐在", "位置在")) else prop_bits
            target.extend(split_visual_bit(item, present_names))

    if unit.shots:
        for shot in reversed(unit.shots):
            shot_text = shot.text
            for name in present_names:
                pattern = re.compile(
                    re.escape(name)
                    + r"[^。；\n]{0,42}(?:站在[^。；\n]*|坐在[^。；\n]*|站定|站姿|坐姿|蹲下|已离开场景|转身面向[^。；\n]*|走进雨幕|走到[^。；\n]*|站在原地[^。；\n]*)"
                )
                matches = [m.group(0).strip("。；， ") for m in pattern.finditer(shot_text)]
                if matches:
                    person_bits.extend(split_visual_bit(matches[-1], present_names))
            if person_bits:
                break

        if not person_bits and not prop_bits:
            clauses = [clause for clause in extract_tail_clauses(unit.shots[-1].text, limit=4) if clause_is_anchor_worthy(clause, present_names)]
            person_bits.extend(clauses[-2:])

    person_bits = unique_preserve_order(person_bits)
    prop_bits = unique_preserve_order(prop_bits)
    if person_bits:
        return unique_preserve_order(person_bits[:3] + prop_bits[:1])
    if prop_bits and present_names:
        return [f"{'、'.join(present_names)}站位保持稳定", prop_bits[0]]
    return prop_bits[:2]


def build_tail_anchor(unit: Unit, next_state: StateSnapshot) -> str:
    explicit = next((line for line in unit.anchors if line.startswith("尾帧锚定：")), "")
    if explicit:
        return explicit.replace("尾帧锚定：", "", 1).strip()

    state_bits = extract_visual_end_state(unit)
    if state_bits:
        return "；".join(state_bits[:4])

    fallback_bits: List[str] = []
    for key, value in next_state.characters.items():
        if value in {"已离场", "死亡"}:
            fallback_bits.append(f"{key}：{value}")
    if fallback_bits:
        return "；".join(fallback_bits[:2])
    return "延续本段最后一个明确动作节点和人物站位。"


def snapshot_opening_bits(snapshot: StateSnapshot, present_names: Sequence[str]) -> List[str]:
    bits: List[str] = []
    for name in present_names:
        value = snapshot.characters.get(name, "").strip()
        if not value or value == "在场":
            continue
        if value.startswith(("站", "坐", "蹲", "位于", "在", "已", "仍", "转身", "面对", "背对")):
            bits.append(f"{name}{value}")
        else:
            bits.append(f"{name}：{value}")
    for key, value in snapshot.props.items():
        cleaned = f"{key}{value}".strip()
        if cleaned:
            bits.append(cleaned)
    return unique_preserve_order(bits)


def clause_looks_like_opening_state(clause: str, present_names: Sequence[str]) -> bool:
    stripped = clause.strip("。；， ")
    if len(stripped) < 4:
        return False
    mentions_person = any(name in stripped for name in present_names)
    mentions_prop = any(token in stripped for token in KEY_PROP_TOKENS)
    has_state_token = any(token in stripped for token in START_STATE_TOKENS)
    if mentions_person and has_state_token:
        return True
    if mentions_prop and has_state_token:
        return True
    if mentions_person and any(token in stripped for token in ("被绑", "绑在", "低垂着头", "全身湿透")):
        return True
    return False


def extract_opening_state_from_shot(unit: Unit) -> List[str]:
    present_names = canonical_present_names_from_unit(unit)
    if not unit.shots:
        return []
    opening_shot = unit.shots[0].text
    sentences = sentence_list(opening_shot[:300])[:3]
    bits: List[str] = []
    for sentence in sentences:
        for clause in sentence.split("，"):
            stripped = clause.strip("。；， ")
            if not stripped:
                continue
            if clause_looks_like_opening_state(stripped, present_names):
                bits.extend(split_visual_bit(stripped, present_names))
    return unique_preserve_order(bits)


def opening_requires_prior_pose(unit: Unit) -> bool:
    if not unit.shots:
        return False
    opening_text = unit.shots[0].text[:180]
    return any(token in opening_text for token in TRANSITION_ACTION_TOKENS)


def build_standalone_start_anchor(
    unit: Unit,
    prev_state: StateSnapshot,
    prev_tail_anchor: str,
    same_scene_as_previous: bool,
) -> str:
    present_names = canonical_present_names_from_unit(unit)
    bits: List[str] = []
    if same_scene_as_previous and prev_tail_anchor:
        bits.extend(split_visual_bit(prev_tail_anchor, present_names))
    if same_scene_as_previous:
        bits.extend(snapshot_opening_bits(prev_state, present_names))
    bits.extend(extract_opening_state_from_shot(unit))

    deduped = [
        item
        for item in unique_preserve_order(bits)
        if "延续上一段" not in item and "延续本段最后一个明确动作节点" not in item
    ]
    if opening_requires_prior_pose(unit) and same_scene_as_previous and deduped:
        return f"本段按独立片段生成处理，开场先明确当前稳定状态：{'；'.join(deduped[:6])}。"
    if deduped:
        return f"本段按独立片段生成处理，开场先明确空间、人物、持物与起始姿态：{'；'.join(deduped[:6])}。"
    return "本段按独立片段生成处理，开场先明确当前空间锚点、在场人物、关键道具和起始姿态，再进入动作。"


def build_opening_key_props(
    unit: Unit,
    prev_state: StateSnapshot,
    same_scene_as_previous: bool,
) -> str:
    if same_scene_as_previous and prev_state.props:
        bits = [f"{key}{value}" for key, value in prev_state.props.items() if f"{key}{value}".strip()]
        if bits:
            return "；".join(unique_preserve_order(bits))
    current_props = extract_props_from_lines(unit.anchors)
    if current_props:
        return "；".join(current_props)
    return "按本段镜头中实际出现的关键道具建立。"


def build_unit_markdown(
    unit: Unit,
    prev_state: StateSnapshot,
    next_state: StateSnapshot,
    global_bible: Dict[str, object],
    retriever: HybridPromptKnowledgeRetriever,
    prev_tail_anchor: str,
    overlapping_boundary: bool,
    unit_mode: str,
) -> str:
    profile = retriever.analyze_query(unit.text_for_retrieval)
    scene_analysis = profile.scene_analysis.to_dict()

    present_names = list(unit.present_names)
    dialogue_lines = [format_dialogue_line(item) for item in unit.dialogues if format_dialogue_line(item)]
    current_props = extract_props_from_lines(unit.anchors)
    same_scene_as_previous = bool(prev_state.scene) and bool(unit.scene) and unit.scene == prev_state.scene
    usable_prev_tail_anchor = prev_tail_anchor if same_scene_as_previous else ""
    stable_items = current_props[:3]
    if scene_analysis.get("lighting_constraints"):
        stable_items = unique_preserve_order(
            stable_items
            + (["主光方向、亮暗层次和色温关系在本段内保持稳定"] if unit_mode == "standalone" else ["光线关系沿用上一段的主光逻辑"])
        )
    blocking_constraint = default_blocking_constraint(scene_analysis, unit, present_names)
    if blocking_constraint:
        stable_items = unique_preserve_order(stable_items + ["人物相对站位与机位轴线保持稳定"])

    if unit_mode == "standalone":
        start_anchor = build_standalone_start_anchor(unit, prev_state, prev_tail_anchor, same_scene_as_previous)
    else:
        start_anchor = usable_prev_tail_anchor or "同一场景、同一站位轴线开场，人物相对位置沿用上一段常态。"
        if not prev_state.scene:
            start_anchor = "按原段开场执行，先建立本段的初始人物关系、空间锚点和道具状态。"
        elif not same_scene_as_previous:
            start_anchor = "切入新场景，先重新建立空间、人物站位、主光方向和关键道具，再进入动作。"
        if overlapping_boundary:
            start_anchor = usable_prev_tail_anchor or "承接上一段已完成动作后的稳定站位，不重复上一段已完成的边界动作。"

    key_props_text = (
        build_opening_key_props(unit, prev_state, same_scene_as_previous)
        if unit_mode == "standalone"
        else "；".join(current_props) if current_props else ("按本段镜头中实际出现的关键道具建立。" if not same_scene_as_previous and prev_state.scene else "沿用上一段仍在画面中的关键道具状态。")
    )

    shot_summaries = [summarize_shot(shot) for shot in (unit.shots if unit_mode == "standalone" else (unit.shots[1:] if overlapping_boundary else unit.shots))]
    scene_goal_parts = list(scene_analysis.get("visual_goals", [])) + list(scene_analysis.get("continuity_constraints", []))
    scene_goal = "；".join(unique_preserve_order(scene_goal_parts[:3])) or ("建立本段独立可生成的稳定开场，并完成本段主要动作和状态更新。" if unit_mode == "standalone" else "承接上一段节奏，完成本段主要动作和状态更新。")

    lines = [
        f"## 第{unit.index}段（15秒单元）",
        "",
        f"【连续性场景】{unit.scene or prev_state.scene or '未标注场景'}",
        f"【场景目标】{scene_goal}",
        f"【在场角色】{'、'.join(present_names) if present_names else '按原文角色执行'}",
        f"【起始状态锚点】{start_anchor}",
        (
            f"【稳定不变项】{'；'.join(stable_items)}；除本段明确写出变化外，人物不换边，道具不跳位，机位轴线不变。"
            if stable_items
            else "【稳定不变项】除本段明确写出变化外，人物不换边，道具不跳位，机位轴线不变。"
        ),
        f"【本段状态更新】{'；'.join(current_props) if current_props else ('若本段无显式更新，则保持本段开场已建立的角色与道具状态。' if unit_mode == 'standalone' else '若本段无显式更新，则默认沿用上一段状态。')}",
        "【对白保留】",
    ]

    if dialogue_lines:
        lines.extend([f"- {line}" for line in dialogue_lines])
    else:
        lines.append("- 无新增对白，沿用原段沉默或环境音结构。")

    lines.extend(
        [
            "",
            "【结构化场景模板】",
            f"- 时间/地点：{unit.scene or prev_state.scene or '按原文场景执行'}。",
            f"- 人物初始状态：{start_anchor}",
            f"- 空间锚点：{'；'.join(scene_analysis.get('spatial_constraints', [])) or '保持关键空间参照物和人物相对位置稳定可读。'}",
            f"- 光线与环境：{'；'.join(scene_analysis.get('lighting_constraints', [])) or '光线必须由场内可见光源或明确方向光驱动。'}",
            f"- 动作链：{'；'.join(scene_analysis.get('continuity_constraints', [])) or '动作变化先有视线或重心变化，再有手部和身体动作。'}",
            f"- 关键道具：{key_props_text}",
            f"- 表演重点：{'；'.join(scene_analysis.get('physical_state_constraints', []) + scene_analysis.get('visual_goals', [])[:1]) or '情绪与动作通过眼神、呼吸、停顿和手部变化体现。'}",
            f"- 镜头任务：{'；'.join([f'{framing} -> {action}' for framing, action in shot_summaries]) if shot_summaries else '按原镜头任务执行。'}",
            f"- 连续性承接：{('本段作为独立片段生成，必须在片段开场先交代稳定空间、人物站位、持物和起始姿态。' if unit_mode == 'standalone' else (usable_prev_tail_anchor or ('切入新场景后先建立空间和人物关系。' if not same_scene_as_previous and prev_state.scene else '承接上一段尾帧或稳定状态。')))}",
            f"- 负向约束：{'；'.join(scene_analysis.get('negative_constraints', [])) or '不要瞬移、不要跳轴、不要道具无因换位、不要无来源跳光。'}",
            "",
            "【本段知识库约束】",
        ]
    )

    for rule in global_bible.get("rules", []):
        lines.append(f"- {rule}")
    if blocking_constraint:
        lines.append(f"- {blocking_constraint}")

    lines.extend(["", "【镜头重设计】"])
    if overlapping_boundary and unit_mode != "standalone":
        lines.append("- 本段起始不重复上一段已经完成的动作节点，直接从承接后的稳定状态开始。")
    for framing, action in shot_summaries:
        lines.append(f"- {framing}。动作链：{action}。")

    lines.extend(
        [
            "",
            "【输出用提示词】",
            f"【画面基底】：{unit.scene or prev_state.scene or '原场景'}，写实电影摄影质感，{'作为可单独生成的视频片段处理，先建立本段稳定开场' if unit_mode == 'standalone' else '节奏与情绪承接上一段'}，不改变人物身份与叙事目标。",
            f"【场景空间】：{'；'.join(scene_analysis.get('spatial_constraints', [])) or '关键空间锚点位置清楚，前中后景关系明确。'}",
            f"【人物与道具一致性】：{'、'.join(present_names) if present_names else '角色'}的服装、外观、持物与状态保持连续；当前道具重点：{key_props_text.rstrip('。')}。",
            f"【光线约束】：{'；'.join(scene_analysis.get('lighting_constraints', [])) or '禁止无来源的均匀铺光，保持同一光环境。'}",
            f"【镜头语言】：{('；'.join(scene_analysis.get('visual_goals', [])) if scene_analysis.get('visual_goals') else '镜头服务动作节点和空间关系，不做无因甩镜。')}",
            f"【主体动作】：{'；'.join(scene_analysis.get('continuity_constraints', [])) or '严格按照原事件顺序执行，动作需要符合受力与接触逻辑。'}",
            f"【对白与口型】：{'；'.join(dialogue_lines) if dialogue_lines else '无新增对白'}，若有台词则口型、停顿和情绪与动作同步。",
            ("【连续性约束】：本段必须可单独成立；若动作依赖前一姿态，必须把起始姿态直接写进本段开场；人物朝向、持物、关键道具、灯光方向和可见状态在本段内部保持连续。"
             if unit_mode == "standalone"
             else "【连续性约束】：下一段起始必须承接本段尾帧；人物朝向、持物、关键道具、灯光方向和可见状态保持连续。"),
            "【声音与环境】：保留原段环境音、动作音和对白信息，无BGM，无字幕，声画同步。",
            f"【负向约束】：{'；'.join(scene_analysis.get('negative_constraints', [])) or '不要人物瞬移、不要道具凭空换位、不要服装漂移、不要空间错位、不要光线跳变。'}",
            "",
            f"【本段尾帧承接】{build_tail_anchor(unit, next_state)}",
            "",
        ]
    )

    return "\n".join(lines)


def build_markdown(
    units: Sequence[Unit],
    retrieval_result: Dict[str, object],
    retriever: HybridPromptKnowledgeRetriever,
    unit_mode: str,
) -> str:
    retrieved_cards = retrieval_result.get("retrieved", [])
    assert isinstance(retrieved_cards, list)
    retrieved_cards = filter_retrieved_cards(str(retrieval_result.get("query", "")), retrieved_cards, top_k=len(retrieved_cards))
    bible = build_global_bible(units, retrieved_cards)
    bible["rules"] = continuity_rules(retrieved_cards, unit_mode)

    lines = [
        "# Continuity-Aware Prompt Result",
        "",
        "## Retrieved Knowledge Cards",
        "",
    ]
    for card in retrieved_cards:
        if not isinstance(card, dict):
            continue
        lines.append(
            f"- {card.get('title')} [{card.get('domain')}/{card.get('subdomain')}] score={card.get('score')}"
        )
        lines.append(f"  {card.get('description', '')}")

    lines.extend(["", "## Global Continuity Bible", ""])
    lines.append(f"- 场景线：{' / '.join(bible.get('scenes', [])) or '未识别'}")
    lines.append(f"- 角色线：{'、'.join(bible.get('names', [])) or '未识别'}")
    if bible.get("prop_summary"):
        lines.append(f"- 道具线：{'；'.join(bible.get('prop_summary', []))}")
    if bible.get("character_summary"):
        lines.append(f"- 状态线：{'；'.join(bible.get('character_summary', []))}")
    lines.append("- 全局规则：")
    for rule in bible.get("rules", []):
        lines.append(f"  - {rule}")

    prev_state = StateSnapshot()
    prev_unit: Optional[Unit] = None
    prev_tail_anchor = ""
    lines.extend(["", "## Continuity Redesign Output", ""])
    for unit in units:
        next_state = merge_state(prev_state, unit)
        overlapping_boundary = detect_overlapping_boundary(prev_unit, unit)
        lines.append(
            build_unit_markdown(
                unit=unit,
                prev_state=prev_state,
                next_state=next_state,
                global_bible=bible,
                retriever=retriever,
                prev_tail_anchor=prev_tail_anchor,
                overlapping_boundary=overlapping_boundary,
                unit_mode=unit_mode,
            )
        )
        prev_tail_anchor = build_tail_anchor(unit, next_state)
        prev_state = next_state
        prev_unit = unit

    return "\n".join(lines).strip() + "\n"


def build_json_payload(markdown: str, retrieval_result: Dict[str, object], units: Sequence[Unit]) -> Dict[str, object]:
    retrieved = retrieval_result.get("retrieved", [])
    assert isinstance(retrieved, list)
    retrieved = filter_retrieved_cards(str(retrieval_result.get("query", "")), retrieved, top_k=len(retrieved))
    return {
        "units": len(units),
        "retrieved_cards": [
            {
                "title": card.get("title"),
                "domain": card.get("domain"),
                "subdomain": card.get("subdomain"),
                "score": card.get("score"),
                "path": card.get("path"),
            }
            for card in retrieved
            if isinstance(card, dict)
        ],
        "markdown": markdown,
    }


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Continuity-aware 15s prompt builder")
    parser.add_argument("--input", required=True, help="Input script fragment file")
    parser.add_argument("--output", help="Output file path")
    parser.add_argument("--top-k", type=int, default=40, help="Retrieved knowledge cards count")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument(
        "--unit-mode",
        choices=("standalone", "continuity"),
        default="standalone",
        help="Whether each 15s unit should be independently generatable or tightly chained to adjacent units",
    )
    return parser


def main() -> None:
    args = build_arg_parser().parse_args()
    raw = Path(args.input).read_text(encoding="utf-8")
    retriever = HybridPromptKnowledgeRetriever()
    units = parse_units(raw)
    retrieval_result = retriever.retrieve(raw, top_k=max(80, args.top_k * 2))
    if isinstance(retrieval_result.get("retrieved"), list):
        retrieval_result["retrieved"] = filter_retrieved_cards(raw, retrieval_result["retrieved"], top_k=max(1, args.top_k))
    markdown = build_markdown(units, retrieval_result, retriever, unit_mode=args.unit_mode)

    if args.format == "json":
        payload = build_json_payload(markdown, retrieval_result, units)
        output = json.dumps(payload, ensure_ascii=False, indent=2)
    else:
        output = markdown

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output, encoding="utf-8")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
