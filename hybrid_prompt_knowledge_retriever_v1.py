#!/usr/bin/env python3
"""
Hybrid scene-to-knowledge retriever for prompt generation.

Design goals:
1. Work directly on the current Markdown knowledge base under `knowledge_base/20_domain_models`.
2. Define "related" as a mix of direct lexical evidence, filmmaking-intent fit, physical/continuity need, and usefulness for downstream prompt writing.
3. Avoid obvious bad recalls such as horror-only cards in non-horror scenes, animation cards in live-action realism tasks, and tool cards when the user is asking for scene knowledge.
4. Preserve coverage across important domains instead of returning a top-k list from one noisy cluster.

This file intentionally uses only the Python standard library by default.
Optional LLM query expansion is supported when OpenAI-compatible env vars are present.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple


def find_project_root(start: Path) -> Path:
    for candidate in [start, *start.parents]:
        if (candidate / "knowledge_base").exists():
            return candidate
    return start.parent


PROJECT_ROOT = find_project_root(Path(__file__).resolve())
DEFAULT_KB_DIR = PROJECT_ROOT / "knowledge_base" / "20_domain_models"

IGNORED_FILENAMES = {"README.md", "index.md", "sources.md"}
IGNORED_DIRS = {".obsidian", "_templates"}

CORE_DOMAINS = [
    "cinematography",
    "scene_space",
    "lighting_color",
    "character_performance",
    "blocking_staging_action",
    "editing_continuity",
    "props_costume_makeup_hair",
    "production_design",
    "ai_generation_vfx",
]

STOPWORDS = {
    "的", "了", "在", "是", "和", "与", "及", "并", "而", "也", "都", "把", "让", "将", "被",
    "从", "向", "对", "着", "里", "上", "下", "中", "后", "前", "一个", "没有", "不要",
    "需要", "进行", "这个", "那个", "因为", "所以", "如果", "已经", "还是", "然后", "但是",
    "不是", "可以", "必须", "保持", "出现", "通过", "还有", "以及", "作为", "只有", "同时",
}

DOMAIN_HINTS: Dict[str, Sequence[str]] = {
    "cinematography": [
        "镜头", "景别", "机位", "构图", "特写", "近景", "中景", "全景", "远景", "俯拍", "仰拍",
        "过肩", "推镜", "拉镜", "运镜", "镜深", "景深", "焦段", "对焦", "虚化", "长焦", "广角",
    ],
    "scene_space": [
        "场景", "空间", "门口", "前景", "背景", "室内", "室外", "走廊", "房间", "街道", "建筑",
        "空间关系", "层次", "站位关系", "入口", "出口", "走位路径",
    ],
    "lighting_color": [
        "光线", "阴影", "色温", "暖光", "冷光", "冷暖", "侧光", "逆光", "顶光", "主光源",
        "光源", "照明", "昏暗", "夜色", "光影", "轮廓光", "局部光", "实用光",
    ],
    "character_performance": [
        "眼神", "视线", "呼吸", "微动作", "微表情", "停顿", "目光", "表情", "重心", "姿态",
        "手势", "肢体", "情绪", "反应", "对视",
    ],
    "blocking_staging_action": [
        "站位", "走位", "动作链", "转身", "靠近", "后退", "递给", "接过", "起身", "绕过",
        "面对面", "路径", "受力", "站定", "跨出", "交接", "入画", "出画",
    ],
    "editing_continuity": [
        "连续", "连贯", "承接", "上一段", "下一段", "切段", "15秒", "尾帧", "起始状态", "状态更新",
        "不重叠", "同一场景", "同一道具", "动作节点", "延续", "逻辑", "前后镜头", "切点",
    ],
    "props_costume_makeup_hair": [
        "服装", "造型", "妆容", "发型", "配饰", "道具", "持物", "衣物", "面料", "材质", "制服",
        "首饰", "包袋", "武器", "手持物",
    ],
    "production_design": [
        "材质", "质地", "环境资产", "墙面", "地面", "陈设", "家具", "布景", "建筑", "装潢",
        "时代感", "空间氛围", "街景", "室内陈设",
    ],
    "ai_generation_vfx": [
        "真实感", "电影感", "写实", "参考图", "一致性", "去ai", "ai感", "塑料感", "高写实", "质感",
        "细节", "纹理", "统一性",
    ],
    "delivery_evaluation_learning": [
        "检查", "分析", "诊断", "问题", "不自然", "错误", "漂移", "杂质", "过于ai", "违和",
    ],
    "sound_music": [
        "雷声", "雨声", "音效", "无bgm", "无音乐", "门轴", "脚步声", "滴水", "环境音",
    ],
    "world_context": [
        "年代", "时代", "历史", "未来", "城市", "乡村", "战场", "学校", "医院", "办公室",
    ],
    "story_dramaturgy": [
        "任务", "冲突", "对峙", "压抑", "命令", "秘密", "危机", "反转", "悬念",
    ],
    "style_genre_reference": [
        "黑色电影", "写实电影摄影", "赛博朋克", "古装", "悬疑", "爱情", "战争", "类型", "风格参考",
    ],
}

DOMAIN_PRIORITY_DEFAULTS: Dict[str, float] = {
    "cinematography": 1.0,
    "scene_space": 1.0,
    "lighting_color": 0.9,
    "character_performance": 0.9,
    "blocking_staging_action": 0.9,
    "editing_continuity": 0.8,
    "props_costume_makeup_hair": 0.75,
    "production_design": 0.7,
    "ai_generation_vfx": 0.7,
}

NEGATIVE_INTENTS = {
    "horror": ["恐怖", "惊悚", "鬼", "怪物", "诡异", "尖叫", "毛骨悚然", "jump scare", "血腥"],
    "animation": ["动漫", "漫画", "二次元", "卡通", "赛璐璐"],
    "tooling": ["lora", "flux", "sdxl", "workflow", "comfy", "controlnet", "tool", "工具流"],
}

SYNONYM_MAP: Dict[str, Sequence[str]] = {
    "转身": ["回身", "侧身", "背身", "转体", "扭身"],
    "冷笑": ["嗤笑", "轻蔑笑", "皮笑肉不笑", "讥笑"],
    "愤怒": ["暴怒", "怒气", "震怒", "恼火"],
    "紧张": ["紧绷", "忐忑", "不安", "焦虑"],
    "对峙": ["对抗", "相持", "僵持", "剑拔弩张"],
    "特写": ["近景", "面部特写", "局部特写"],
    "推镜": ["推进", "缓推", "跟推", "缓慢推进"],
    "拉镜": ["拉远", "后拉", "缓慢拉远"],
    "固定机位": ["定镜", "固定镜头", "静止镜头"],
    "俯拍": ["俯视", "从上往下"],
    "仰拍": ["仰视", "从下往上"],
    "跟拍": ["跟移", "跟随", "追随"],
    "冷色调": ["冷色", "青色", "蓝色调", "阴冷"],
    "暖色调": ["暖色", "金色调", "橙色", "温暖"],
    "主光源": ["主要光源", "单一光源", "实用光源"],
    "对视": ["互看", "相互注视", "目光交锋"],
    "空间锚点": ["关键空间参照", "核心空间物件", "稳定空间坐标"],
    "物理反馈": ["环境反馈", "接触反馈", "受力反馈"],
}


@dataclass
class KnowledgeCard:
    card_id: str
    path: Path
    title: str
    description: str
    domain: str
    subdomain: str
    tags: List[str]
    body: str
    status: str
    confidence: str
    related_cards: List[str] = field(default_factory=list)
    source_refs: List[str] = field(default_factory=list)
    title_lower: str = ""
    description_lower: str = ""
    body_lower: str = ""
    subdomain_lower: str = ""
    title_tokens: Set[str] = field(default_factory=set)
    description_tokens: Set[str] = field(default_factory=set)
    body_tokens: Set[str] = field(default_factory=set)
    tag_tokens: Set[str] = field(default_factory=set)


@dataclass
class QueryProfile:
    query: str
    tokens: Set[str]
    phrases: Set[str]
    domain_weights: Dict[str, float]
    explicit_terms: Dict[str, Set[str]]
    expansions: Set[str]
    active_domains: List[str]
    negative_intents: Set[str]
    multiple_people: bool
    segmentation_mode: bool
    scene_analysis: "SceneAnalysis"


@dataclass
class SceneAnalysis:
    active_domains: List[str] = field(default_factory=list)
    semantic_terms: List[str] = field(default_factory=list)
    retrieval_terms: List[str] = field(default_factory=list)
    spatial_constraints: List[str] = field(default_factory=list)
    lighting_constraints: List[str] = field(default_factory=list)
    continuity_constraints: List[str] = field(default_factory=list)
    physical_state_constraints: List[str] = field(default_factory=list)
    visual_goals: List[str] = field(default_factory=list)
    negative_constraints: List[str] = field(default_factory=list)
    multiple_people: bool = False
    segmentation_mode: bool = False
    realism_focus: bool = False

    def to_dict(self) -> Dict[str, object]:
        return {
            "active_domains": self.active_domains,
            "semantic_terms": self.semantic_terms,
            "retrieval_terms": self.retrieval_terms,
            "spatial_constraints": self.spatial_constraints,
            "lighting_constraints": self.lighting_constraints,
            "continuity_constraints": self.continuity_constraints,
            "physical_state_constraints": self.physical_state_constraints,
            "visual_goals": self.visual_goals,
            "negative_constraints": self.negative_constraints,
            "multiple_people": self.multiple_people,
            "segmentation_mode": self.segmentation_mode,
            "realism_focus": self.realism_focus,
        }


@dataclass
class RetrievalHit:
    card: KnowledgeCard
    score: float
    reasons: List[str]
    matched_terms: List[str]


def normalize_text(text: str) -> str:
    return (
        text.replace("\r\n", "\n")
        .replace("\u00a0", " ")
        .strip()
    )


def parse_frontmatter(content: str) -> Tuple[Dict[str, object], str]:
    if not content.startswith("---\n"):
        return {}, content
    end = content.find("\n---", 4)
    if end == -1:
        return {}, content
    block = content[4:end]
    body = content[end + 4 :].strip()
    meta: Dict[str, object] = {}
    current_key: Optional[str] = None
    for raw_line in block.splitlines():
        line = raw_line.rstrip()
        if not line:
            continue
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if kv:
            current_key = kv.group(1)
            value = kv.group(2).strip()
            if value == "":
                meta[current_key] = []
            elif value.startswith("[") and value.endswith("]"):
                inner = value[1:-1].strip()
                if not inner:
                    meta[current_key] = []
                else:
                    meta[current_key] = [item.strip().strip('"\'') for item in inner.split(",") if item.strip()]
            else:
                meta[current_key] = value.strip('"\'')
            continue
        item = re.match(r'^\s*-\s*"?(.+?)"?\s*$', line)
        if item and current_key:
            if not isinstance(meta.get(current_key), list):
                meta[current_key] = []
            casted = meta[current_key]
            assert isinstance(casted, list)
            casted.append(item.group(1).strip('"\''))
    return meta, body


def walk_cards(kb_dir: Path) -> List[Path]:
    paths: List[Path] = []
    for root, dirs, files in os.walk(kb_dir):
        dirs[:] = [name for name in dirs if name not in IGNORED_DIRS]
        for filename in files:
            if not filename.endswith(".md"):
                continue
            if filename in IGNORED_FILENAMES:
                continue
            paths.append(Path(root) / filename)
    return sorted(paths)


def chinese_runs(text: str) -> List[str]:
    return re.findall(r"[\u4e00-\u9fff]{2,}", text)


def tokenize(text: str) -> Set[str]:
    normalized = normalize_text(text).lower()
    tokens: Set[str] = set()
    for token in re.findall(r"[a-z0-9_+-]{2,}", normalized):
        tokens.add(token)
    for run in chinese_runs(normalized):
        if len(run) <= 10:
            tokens.add(run)
        for size in (2, 3, 4):
            if len(run) < size:
                continue
            for idx in range(len(run) - size + 1):
                piece = run[idx : idx + size]
                if piece not in STOPWORDS:
                    tokens.add(piece)
    return {token for token in tokens if token and token not in STOPWORDS}


def extract_query_phrases(query: str) -> Set[str]:
    phrases: Set[str] = set()
    normalized = normalize_text(query)
    for domain_terms in DOMAIN_HINTS.values():
        for term in domain_terms:
            if term in normalized:
                phrases.add(term)
    for run in chinese_runs(normalized):
        if 2 <= len(run) <= 4:
            phrases.add(run)
    # Keep quoted phrases and scene markers if present.
    for quoted in re.findall(r"[“\"]([^”\"]{2,20})[”\"]", normalized):
        phrases.add(quoted)
    for line in normalized.splitlines():
        if "镜头" in line or "场景" in line:
            stripped = line.strip()
            if 2 <= len(stripped) <= 40:
                phrases.add(stripped)
    return phrases


def unique_preserve_order(items: Iterable[str]) -> List[str]:
    seen: Set[str] = set()
    ordered: List[str] = []
    for item in items:
        if item in seen:
            continue
        seen.add(item)
        ordered.append(item)
    return ordered


class _StdlibChatCompletions:
    def __init__(self, api_key: str, base_url: str, timeout: int = 45) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def create(self, **kwargs):
        url = f"{self.base_url}/chat/completions"
        data = json.dumps(kwargs, ensure_ascii=False).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"HTTP {exc.code}: {body}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Network error: {exc}") from exc
        return _StdlibChatCompletionResponse(payload)


class _StdlibChat:
    def __init__(self, api_key: str, base_url: str, timeout: int = 45) -> None:
        self.completions = _StdlibChatCompletions(api_key=api_key, base_url=base_url, timeout=timeout)


class _StdlibOpenAIClient:
    def __init__(self, api_key: str, base_url: str, timeout: int = 45) -> None:
        self.chat = _StdlibChat(api_key=api_key, base_url=base_url, timeout=timeout)


class _StdlibMessage:
    def __init__(self, payload: Dict[str, object]) -> None:
        self.content = str(payload.get("content", "") or "")


class _StdlibChoice:
    def __init__(self, payload: Dict[str, object]) -> None:
        message = payload.get("message", {})
        self.message = _StdlibMessage(message if isinstance(message, dict) else {})


class _StdlibChatCompletionResponse:
    def __init__(self, payload: Dict[str, object]) -> None:
        raw_choices = payload.get("choices", [])
        choices = raw_choices if isinstance(raw_choices, list) else []
        self.choices = [_StdlibChoice(item) for item in choices if isinstance(item, dict)]


class OptionalLLMExpander:
    def __init__(self) -> None:
        self.client = None
        self.model_name = (
            os.getenv("MODELHUB_MODEL_NAME") or
            os.getenv("OPENAI_MODEL") or
            os.getenv("JIELAN_MODEL") or
            "gpt-5.5-pro"
        )
        base_url = (
            os.getenv("MODELHUB_BASE_URL") or
            os.getenv("OPENAI_BASE_URL") or
            os.getenv("JIELAN_BASE_URL") or
            ""
        )
        api_key = (
            os.getenv("MODELHUB_API_KEY") or
            os.getenv("OPENAI_API_KEY") or
            os.getenv("JIELAN_API_KEY") or
            "not-needed"
        )
        if not base_url:
            return
        try:
            from openai import OpenAI  # type: ignore
            if base_url.endswith("/v1"):
                base_url = base_url[:-3]
            self.client = OpenAI(
                api_key=api_key,
                base_url=f"{base_url}/v1",
                timeout=45,
                max_retries=0,
            )
            return
        except Exception:
            pass

        self.client = _StdlibOpenAIClient(
            api_key=api_key,
            base_url=base_url,
            timeout=45,
        )

    def available(self) -> bool:
        return self.client is not None

    def _extract_json_payload(self, content: str, opening: str) -> Optional[object]:
        pattern = r"\{[\s\S]*\}" if opening == "{" else r"\[[\s\S]*\]"
        match = re.search(pattern, content)
        payload = match.group(0) if match else opening + ("}" if opening == "{" else "]")
        try:
            return json.loads(payload)
        except Exception:
            return None

    def analyze_scene(self, query: str) -> Optional[SceneAnalysis]:
        if not self.client:
            return None
        system_prompt = (
            "你是影视场景语义分析器。目标是理解任意剧本/分镜 query 的可执行约束，"
            "用于知识检索和提示词编译，而不是改写剧情。"
            "只输出 JSON 对象。所有数组项都应是简短、可操作、通用于多种题材的中文短语。"
            "active_domains 只能从给定 domain 列表中选择。不要输出角色专名。"
        )
        user_prompt = json.dumps(
            {
                "query": query,
                "allowed_domains": CORE_DOMAINS + [
                    "delivery_evaluation_learning",
                    "sound_music",
                    "world_context",
                    "story_dramaturgy",
                    "style_genre_reference",
                ],
                "schema": {
                    "active_domains": ["domain"],
                    "semantic_terms": ["用于词汇召回的短语"],
                    "retrieval_terms": ["额外检索标签"],
                    "spatial_constraints": ["空间/站位/镜头覆盖约束"],
                    "lighting_constraints": ["光源/光比/色温约束"],
                    "continuity_constraints": ["动作/状态/持物/时间承接约束"],
                    "physical_state_constraints": ["材质/天气/身体状态/接触反馈约束"],
                    "visual_goals": ["画面目标"],
                    "negative_constraints": ["明确避免的问题"],
                    "multiple_people": True,
                    "segmentation_mode": False,
                    "realism_focus": True,
                },
            },
            ensure_ascii=False,
        )
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.2,
                max_tokens=900,
            )
            content = response.choices[0].message.content or "{}"
            raw = self._extract_json_payload(content, "{")
            if not isinstance(raw, dict):
                return None
            allowed_domains = set(CORE_DOMAINS) | {
                "delivery_evaluation_learning",
                "sound_music",
                "world_context",
                "story_dramaturgy",
                "style_genre_reference",
            }

            def as_list(key: str, max_items: int = 8) -> List[str]:
                value = raw.get(key, [])
                if not isinstance(value, list):
                    return []
                cleaned = [
                    str(item).strip()
                    for item in value
                    if isinstance(item, str) and 1 < len(str(item).strip()) <= 28
                ]
                return unique_preserve_order(cleaned)[:max_items]

            active_domains = [item for item in as_list("active_domains", max_items=12) if item in allowed_domains]
            return SceneAnalysis(
                active_domains=active_domains,
                semantic_terms=as_list("semantic_terms", max_items=16),
                retrieval_terms=as_list("retrieval_terms", max_items=16),
                spatial_constraints=as_list("spatial_constraints"),
                lighting_constraints=as_list("lighting_constraints"),
                continuity_constraints=as_list("continuity_constraints"),
                physical_state_constraints=as_list("physical_state_constraints"),
                visual_goals=as_list("visual_goals"),
                negative_constraints=as_list("negative_constraints"),
                multiple_people=bool(raw.get("multiple_people")),
                segmentation_mode=bool(raw.get("segmentation_mode")),
                realism_focus=bool(raw.get("realism_focus")),
            )
        except Exception:
            return None

    def expand(self, query: str, active_domains: Sequence[str], seed_terms: Sequence[str]) -> List[str]:
        if not self.client:
            return []
        system_prompt = (
            "你是场景知识检索扩展器。目标不是改写剧本，而是补充可检索的短标签。"
            "只输出 JSON 数组，每项是 2 到 8 个字的中文标签。"
            "优先补充镜头、空间、光线、动作、连续性、道具、真实感约束相关标签。"
            "不要输出人物名字，不要输出整句描述。"
        )
        user_prompt = json.dumps(
            {
                "query": query,
                "active_domains": list(active_domains),
                "seed_terms": list(seed_terms)[:25],
            },
            ensure_ascii=False,
        )
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.3,
                max_tokens=300,
            )
            content = response.choices[0].message.content or "[]"
            values = self._extract_json_payload(content, "[")
            if not isinstance(values, list):
                return []
            results = [str(item).strip() for item in values if isinstance(item, str) and 1 < len(str(item).strip()) <= 12]
            return unique_preserve_order(results)[:20]
        except Exception:
            return []

    def rerank_candidates(
        self,
        query: str,
        scene_analysis: SceneAnalysis,
        candidates: Sequence[KnowledgeCard],
    ) -> Dict[str, Dict[str, object]]:
        if not self.client or not candidates:
            return {}
        system_prompt = (
            "你是影视知识卡语义重排器。目标是根据 query 的真实拍摄/生成需求，"
            "判断哪些知识卡最能帮助写出正确的视频提示词。"
            "不要按关键词机械匹配，要按剧情意图、空间关系、光线逻辑、动作连续性、物理状态和真实感目标综合判断。"
            "只输出 JSON 数组，每项包含 card_id, relevance(0-100), reason。"
        )
        candidate_payload = []
        for card in candidates:
            candidate_payload.append(
                {
                    "card_id": card.card_id,
                    "title": card.title,
                    "domain": card.domain,
                    "subdomain": card.subdomain,
                    "description": card.description,
                    "tags": card.tags[:6],
                }
            )
        user_prompt = json.dumps(
            {
                "query": query,
                "scene_analysis": scene_analysis.to_dict(),
                "candidates": candidate_payload,
                "instructions": [
                    "优先选择真正能约束生成结果的卡，不要因为表面词相近就抬高不相关卡。",
                    "工具流、肖像皮肤细节、特定类型片卡片，除非 query 明确需要，否则应降权。",
                    "如果某张卡只是泛泛相关，relevance 要明显低于核心卡。",
                ],
            },
            ensure_ascii=False,
        )
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.1,
                max_tokens=1600,
            )
            content = response.choices[0].message.content or "[]"
            raw = self._extract_json_payload(content, "[")
            if not isinstance(raw, list):
                return {}
            result: Dict[str, Dict[str, object]] = {}
            valid_ids = {card.card_id for card in candidates}
            for item in raw:
                if not isinstance(item, dict):
                    continue
                card_id = str(item.get("card_id", "")).strip()
                if card_id not in valid_ids:
                    continue
                try:
                    relevance = float(item.get("relevance", 0))
                except Exception:
                    relevance = 0.0
                reason = str(item.get("reason", "")).strip()
                result[card_id] = {
                    "relevance": max(0.0, min(100.0, relevance)),
                    "reason": reason[:120],
                }
            return result
        except Exception:
            return {}


class HybridPromptKnowledgeRetriever:
    def __init__(self, kb_dir: Path = DEFAULT_KB_DIR) -> None:
        self.kb_dir = kb_dir
        self.cards: List[KnowledgeCard] = []
        self.domain_to_cards: Dict[str, List[KnowledgeCard]] = defaultdict(list)
        self.tag_frequency_by_domain: Dict[str, Counter[str]] = defaultdict(Counter)
        self.llm_expander = OptionalLLMExpander()
        self._load()

    def _load(self) -> None:
        for card_path in walk_cards(self.kb_dir):
            raw = card_path.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(raw)
            domain = str(meta.get("domain", "")).strip()
            title = str(meta.get("title", card_path.stem)).strip()
            if not domain or not title:
                continue
            tags = meta.get("tags", [])
            related_cards = meta.get("related_cards", [])
            source_refs = meta.get("source_refs", [])
            card = KnowledgeCard(
                card_id=card_path.stem,
                path=card_path,
                title=title,
                description=str(meta.get("description", "")).strip(),
                domain=domain,
                subdomain=str(meta.get("subdomain", "")).strip(),
                tags=[str(tag).strip() for tag in tags] if isinstance(tags, list) else [],
                body=body,
                status=str(meta.get("status", "")).strip(),
                confidence=str(meta.get("confidence", "")).strip(),
                related_cards=[str(item).strip() for item in related_cards] if isinstance(related_cards, list) else [],
                source_refs=[str(item).strip() for item in source_refs] if isinstance(source_refs, list) else [],
            )
            card.title_lower = card.title.lower()
            card.description_lower = card.description.lower()
            card.body_lower = card.body.lower()
            card.subdomain_lower = card.subdomain.lower()
            card.title_tokens = tokenize(card.title)
            card.description_tokens = tokenize(card.description)
            card.body_tokens = tokenize(card.body[:1500])
            tag_tokens: Set[str] = set()
            for tag in card.tags:
                tag_tokens.update(tokenize(tag))
                tag_tokens.add(tag.lower())
            card.tag_tokens = tag_tokens
            self.cards.append(card)
            self.domain_to_cards[card.domain].append(card)
            for tag in card.tags:
                self.tag_frequency_by_domain[card.domain][tag] += 1

    def _heuristic_multiple_people(self, normalized: str) -> bool:
        markers = ("两人", "二人", "双方", "彼此", "互相", "对话", "对视", "争执", "交谈")
        return normalized.count("：") >= 2 or sum(1 for term in markers if term in normalized) >= 1

    def _heuristic_segmentation_mode(self, normalized: str) -> bool:
        markers = ("镜头1", "镜头 1", "15秒", "上一段", "下一段", "承接", "上一镜", "下一镜", "cut to")
        return any(marker in normalized for marker in markers)

    def _fallback_scene_analysis(self, query: str, phrases: Sequence[str]) -> SceneAnalysis:
        normalized = normalize_text(query)
        active_domains: List[str] = []
        semantic_terms = unique_preserve_order(list(phrases))[:16]
        retrieval_terms: List[str] = []
        spatial_constraints: List[str] = []
        lighting_constraints: List[str] = []
        continuity_constraints: List[str] = []
        physical_state_constraints: List[str] = []
        visual_goals: List[str] = []
        negative_constraints: List[str] = []

        if any(term in normalized for term in ("镜头", "景别", "机位", "构图", "焦段", "运镜")):
            active_domains.append("cinematography")
        if any(term in normalized for term in ("空间", "场景", "前景", "背景", "室内", "室外", "门", "窗", "位置")):
            active_domains.append("scene_space")
            spatial_constraints.append("保持关键空间参照物和人物相对位置稳定可读")
        if any(term in normalized for term in ("光", "阴影", "照明", "夜", "色温", "逆光", "侧光")):
            active_domains.append("lighting_color")
            lighting_constraints.append("保持光源方向、亮暗层次和色温关系统一")
        if any(term in normalized for term in ("动作", "站位", "走位", "靠近", "后退", "转身", "交接")):
            active_domains.append("blocking_staging_action")
            continuity_constraints.append("动作变化保持视线、重心和受力逻辑成立")
        if any(term in normalized for term in ("连续", "连贯", "承接", "切换", "上一镜", "下一镜", "状态")):
            active_domains.append("editing_continuity")
            continuity_constraints.append("前后镜头保持姿态、持物和状态承接")
        if any(term in normalized for term in ("服装", "道具", "妆容", "发型", "材质", "持物")):
            active_domains.append("props_costume_makeup_hair")
            physical_state_constraints.append("服装、道具和外观状态保持连续")
        if any(term in normalized for term in ("建筑", "家具", "墙面", "地面", "布景", "陈设", "环境")):
            active_domains.append("production_design")
            physical_state_constraints.append("环境材质和陈设保持统一且避免过度重复")
        if any(term in normalized for term in ("真实感", "电影感", "写实", "去ai", "一致性", "塑料感")):
            active_domains.extend(["ai_generation_vfx", "delivery_evaluation_learning"])
            visual_goals.append("整体画面追求写实摄影质感和统一物理逻辑")
            negative_constraints.append("避免过度平滑、过度均匀和模板化 AI 质感")
        if any(term in normalized for term in ("雨", "雪", "风", "烟", "水", "泥")):
            physical_state_constraints.append("天气、材质和接触反馈需要有可见物理结果")
            retrieval_terms.extend(["环境反馈", "物理反馈"])

        multiple_people = self._heuristic_multiple_people(normalized)
        segmentation_mode = self._heuristic_segmentation_mode(normalized)
        if multiple_people:
            active_domains.extend(["character_performance", "blocking_staging_action", "cinematography"])
            spatial_constraints.append("多人互动时保持视线、站位和镜头轴线关系清楚")
        if segmentation_mode:
            active_domains.append("editing_continuity")
            continuity_constraints.append("分段生成时从稳定状态接续，不重复已完成边界动作")

        realism_focus = any(term in normalized for term in ("真实感", "电影感", "写实", "去ai", "塑料感"))
        return SceneAnalysis(
            active_domains=unique_preserve_order(active_domains),
            semantic_terms=semantic_terms,
            retrieval_terms=unique_preserve_order(retrieval_terms),
            spatial_constraints=unique_preserve_order(spatial_constraints),
            lighting_constraints=unique_preserve_order(lighting_constraints),
            continuity_constraints=unique_preserve_order(continuity_constraints),
            physical_state_constraints=unique_preserve_order(physical_state_constraints),
            visual_goals=unique_preserve_order(visual_goals),
            negative_constraints=unique_preserve_order(negative_constraints),
            multiple_people=multiple_people,
            segmentation_mode=segmentation_mode,
            realism_focus=realism_focus,
        )

    def _merge_scene_analysis(self, base: SceneAnalysis, override: Optional[SceneAnalysis]) -> SceneAnalysis:
        if override is None:
            return base
        return SceneAnalysis(
            active_domains=unique_preserve_order(list(override.active_domains) + list(base.active_domains)),
            semantic_terms=unique_preserve_order(list(override.semantic_terms) + list(base.semantic_terms)),
            retrieval_terms=unique_preserve_order(list(override.retrieval_terms) + list(base.retrieval_terms)),
            spatial_constraints=unique_preserve_order(list(override.spatial_constraints) + list(base.spatial_constraints)),
            lighting_constraints=unique_preserve_order(list(override.lighting_constraints) + list(base.lighting_constraints)),
            continuity_constraints=unique_preserve_order(list(override.continuity_constraints) + list(base.continuity_constraints)),
            physical_state_constraints=unique_preserve_order(list(override.physical_state_constraints) + list(base.physical_state_constraints)),
            visual_goals=unique_preserve_order(list(override.visual_goals) + list(base.visual_goals)),
            negative_constraints=unique_preserve_order(list(override.negative_constraints) + list(base.negative_constraints)),
            multiple_people=override.multiple_people or base.multiple_people,
            segmentation_mode=override.segmentation_mode or base.segmentation_mode,
            realism_focus=override.realism_focus or base.realism_focus,
        )

    def analyze_query(
        self,
        query: str,
        use_llm_expansion: bool = False,
        use_llm_scene_analysis: Optional[bool] = None,
    ) -> QueryProfile:
        tokens = tokenize(query)
        phrases = extract_query_phrases(query)
        domain_weights: Dict[str, float] = defaultdict(float)
        explicit_terms: Dict[str, Set[str]] = defaultdict(set)
        negative_intents = self._detect_negative_intents(query)

        normalized = normalize_text(query)
        for domain, hints in DOMAIN_HINTS.items():
            for hint in hints:
                if hint in normalized:
                    domain_weights[domain] += 1.0
                    explicit_terms[domain].add(hint)

        fallback_analysis = self._fallback_scene_analysis(query, sorted(phrases))
        if use_llm_scene_analysis is None:
            use_llm_scene_analysis = self.llm_expander.available()
        llm_analysis = (
            self.llm_expander.analyze_scene(query)
            if use_llm_scene_analysis and self.llm_expander.available()
            else None
        )
        scene_analysis = self._merge_scene_analysis(fallback_analysis, llm_analysis)

        for domain in scene_analysis.active_domains:
            domain_weights[domain] += 1.2
        for term in scene_analysis.semantic_terms + scene_analysis.retrieval_terms:
            phrases.add(term)
            tokens.update(tokenize(term))
            for domain, hints in DOMAIN_HINTS.items():
                if term in hints:
                    domain_weights[domain] += 0.5
                    explicit_terms[domain].add(term)

        # Latent scene needs.
        multiple_people = scene_analysis.multiple_people
        segmentation_mode = scene_analysis.segmentation_mode
        if multiple_people:
            domain_weights["blocking_staging_action"] += 1.4
            domain_weights["cinematography"] += 1.0
            domain_weights["character_performance"] += 0.8
        if segmentation_mode:
            domain_weights["editing_continuity"] += 1.8
        if scene_analysis.lighting_constraints:
            domain_weights["lighting_color"] += 1.4
            domain_weights["scene_space"] += 0.7
        if scene_analysis.spatial_constraints:
            domain_weights["scene_space"] += 1.2
        if scene_analysis.continuity_constraints:
            domain_weights["blocking_staging_action"] += 1.1
            domain_weights["editing_continuity"] += 0.8
        if scene_analysis.physical_state_constraints:
            domain_weights["props_costume_makeup_hair"] += 1.1
            domain_weights["production_design"] += 0.8
        if scene_analysis.visual_goals or scene_analysis.realism_focus:
            domain_weights["ai_generation_vfx"] += 1.5
            domain_weights["delivery_evaluation_learning"] += 1.0

        expansions: List[str] = []
        for phrase in list(phrases):
            for key, values in SYNONYM_MAP.items():
                if phrase == key or key in phrase:
                    expansions.extend(values)
                if phrase in values:
                    expansions.append(key)
                    expansions.extend(values)

        if use_llm_expansion and self.llm_expander.available():
            seed_terms = unique_preserve_order(list(phrases) + list(tokens))[:30]
            active_guess = [domain for domain, _weight in sorted(domain_weights.items(), key=lambda item: -item[1])[:8]]
            expansions.extend(self.llm_expander.expand(query, active_guess, seed_terms))

        expansions = unique_preserve_order(expansions)
        for term in expansions:
            tokens.update(tokenize(term))
            phrases.add(term)
            for domain, hints in DOMAIN_HINTS.items():
                if term in hints:
                    domain_weights[domain] += 0.35
                    explicit_terms[domain].add(term)

        # Add default core domains so results stay useful even if the query is under-specified.
        for domain, default_weight in DOMAIN_PRIORITY_DEFAULTS.items():
            if domain_weights[domain] == 0.0 and domain in CORE_DOMAINS and domain in {
                "cinematography", "scene_space", "character_performance"
            }:
                domain_weights[domain] = default_weight * 0.35

        active_domains = [
            domain for domain, weight in sorted(domain_weights.items(), key=lambda item: -item[1])
            if weight >= 0.6
        ]
        if not active_domains:
            active_domains = ["cinematography", "scene_space", "character_performance"]
        active_domains = [domain for domain in active_domains if self.domain_to_cards.get(domain)]
        if not active_domains:
            active_domains = [domain for domain in ("cinematography", "scene_space", "character_performance") if self.domain_to_cards.get(domain)]

        return QueryProfile(
            query=query,
            tokens=tokens,
            phrases=phrases,
            domain_weights=dict(domain_weights),
            explicit_terms=explicit_terms,
            expansions=set(expansions),
            active_domains=active_domains,
            negative_intents=negative_intents,
            multiple_people=multiple_people,
            segmentation_mode=segmentation_mode,
            scene_analysis=scene_analysis,
        )

    def retrieve(
        self,
        query: str,
        top_k: int = 40,
        use_llm_expansion: bool = False,
        use_llm_scene_analysis: Optional[bool] = None,
        use_llm_rerank: bool = True,
        max_iterations: int = 2,
    ) -> Dict[str, object]:
        profile = self.analyze_query(
            query,
            use_llm_expansion=use_llm_expansion,
            use_llm_scene_analysis=use_llm_scene_analysis,
        )
        iterations: List[Dict[str, object]] = []
        seen_expansions: Set[str] = set(profile.expansions)
        working_profile = profile

        hits: List[RetrievalHit] = []
        for iteration in range(1, max_iterations + 1):
            scored = self._score_all_cards(working_profile)
            if use_llm_rerank:
                scored = self._rerank_with_llm(scored, working_profile, top_k=top_k)
            selected = self._select_with_coverage(scored, working_profile, top_k)
            summary = self._coverage_summary(selected, working_profile)
            iterations.append(
                {
                    "iteration": iteration,
                    "active_domains": working_profile.active_domains,
                    "coverage": summary,
                    "expansions": sorted(working_profile.expansions),
                }
            )
            hits = selected
            missing = [domain for domain in working_profile.active_domains if summary["domain_counts"].get(domain, 0) == 0]
            if not missing or iteration == max_iterations:
                break
            added_terms = self._suggest_gap_terms(missing, working_profile, seen_expansions)
            if not added_terms:
                break
            seen_expansions.update(added_terms)
            working_profile = self._merge_expansions(working_profile, added_terms)

        context_pack = self._build_context_pack(hits)
        return {
            "query": query,
            "query_profile": {
                "active_domains": working_profile.active_domains,
                "domain_weights": dict(sorted(working_profile.domain_weights.items(), key=lambda item: -item[1])),
                "phrases": sorted(working_profile.phrases),
                "expansions": sorted(working_profile.expansions),
                "negative_intents": sorted(working_profile.negative_intents),
                "multiple_people": working_profile.multiple_people,
                "segmentation_mode": working_profile.segmentation_mode,
                "scene_analysis": working_profile.scene_analysis.to_dict(),
            },
            "iterations": iterations,
            "retrieved": [
                {
                    "rank": idx + 1,
                    "score": round(hit.score, 2),
                    "card_id": hit.card.card_id,
                    "title": hit.card.title,
                    "domain": hit.card.domain,
                    "subdomain": hit.card.subdomain,
                    "description": hit.card.description,
                    "tags": hit.card.tags,
                    "path": str(hit.card.path),
                    "matched_terms": hit.matched_terms,
                    "reasons": hit.reasons,
                }
                for idx, hit in enumerate(hits)
            ],
            "context_pack": context_pack,
        }

    def _merge_expansions(self, profile: QueryProfile, added_terms: Sequence[str]) -> QueryProfile:
        merged_phrases = set(profile.phrases)
        merged_tokens = set(profile.tokens)
        merged_expansions = set(profile.expansions)
        merged_domain_weights = dict(profile.domain_weights)
        merged_explicit = {domain: set(values) for domain, values in profile.explicit_terms.items()}
        for term in added_terms:
            merged_expansions.add(term)
            merged_phrases.add(term)
            merged_tokens.update(tokenize(term))
            for domain, hints in DOMAIN_HINTS.items():
                if term in hints:
                    merged_domain_weights[domain] = merged_domain_weights.get(domain, 0.0) + 0.5
                    merged_explicit.setdefault(domain, set()).add(term)
        active_domains = [
            domain for domain, weight in sorted(merged_domain_weights.items(), key=lambda item: -item[1])
            if weight >= 0.6
        ]
        return QueryProfile(
            query=profile.query,
            tokens=merged_tokens,
            phrases=merged_phrases,
            domain_weights=merged_domain_weights,
            explicit_terms=merged_explicit,
            expansions=merged_expansions,
            active_domains=active_domains or profile.active_domains,
            negative_intents=profile.negative_intents,
            multiple_people=profile.multiple_people,
            segmentation_mode=profile.segmentation_mode,
            scene_analysis=profile.scene_analysis,
        )

    def _rerank_with_llm(
        self,
        hits: Sequence[RetrievalHit],
        profile: QueryProfile,
        top_k: int,
    ) -> List[RetrievalHit]:
        if not self.llm_expander.available() or not hits:
            return list(hits)

        by_domain: Dict[str, List[RetrievalHit]] = defaultdict(list)
        for hit in hits:
            by_domain[hit.card.domain].append(hit)

        candidates: List[RetrievalHit] = []
        seen_ids: Set[str] = set()
        for domain in profile.active_domains:
            for hit in by_domain.get(domain, [])[:2]:
                if hit.card.card_id in seen_ids:
                    continue
                candidates.append(hit)
                seen_ids.add(hit.card.card_id)

        for hit in hits[: max(20, top_k * 4)]:
            if hit.card.card_id in seen_ids:
                continue
            candidates.append(hit)
            seen_ids.add(hit.card.card_id)
            if len(candidates) >= max(24, top_k * 5):
                break

        reranked = self.llm_expander.rerank_candidates(
            query=profile.query,
            scene_analysis=profile.scene_analysis,
            candidates=[hit.card for hit in candidates],
        )
        if not reranked:
            return list(hits)

        max_base_score = max(hit.score for hit in hits) or 1.0
        updated: List[RetrievalHit] = []
        for hit in hits:
            llm_info = reranked.get(hit.card.card_id)
            if not llm_info:
                updated.append(hit)
                continue
            llm_score = float(llm_info.get("relevance", 0.0))
            normalized_base = max(0.0, min(100.0, (hit.score / max_base_score) * 100.0))
            semantic_score = (llm_score * 0.72) + (normalized_base * 0.28)
            reasons = list(hit.reasons)
            llm_reason = str(llm_info.get("reason", "")).strip()
            if llm_reason:
                reasons.append(f"LLM语义重排：{llm_reason}")
            updated.append(
                RetrievalHit(
                    card=hit.card,
                    score=semantic_score,
                    reasons=unique_preserve_order(reasons),
                    matched_terms=hit.matched_terms,
                )
            )
        updated.sort(key=lambda item: item.score, reverse=True)
        return updated

    def _suggest_gap_terms(
        self,
        missing_domains: Sequence[str],
        profile: QueryProfile,
        seen_expansions: Set[str],
    ) -> List[str]:
        suggestions: List[str] = []
        normalized = normalize_text(profile.query)
        for domain in missing_domains:
            # Prefer domain hints that already match the scene context.
            for hint in DOMAIN_HINTS.get(domain, []):
                if hint in normalized and hint not in seen_expansions:
                    suggestions.append(hint)
            # Then fall back to high-frequency domain tags from the knowledge base.
            for tag, _freq in self.tag_frequency_by_domain.get(domain, Counter()).most_common(6):
                if tag not in seen_expansions:
                    suggestions.append(tag)
            # Add known latent constraints for common scene types.
            if domain == "editing_continuity":
                suggestions.extend(["动作节点", "状态承接", "空间锚点"])
            elif domain == "blocking_staging_action":
                suggestions.extend(["人物走位", "重心变化", "接触关系"])
            elif domain == "lighting_color":
                suggestions.extend(["主光方向", "阴影落点", "局部亮区"])
        return unique_preserve_order([term for term in suggestions if term])[:12]

    def _score_all_cards(self, profile: QueryProfile) -> List[RetrievalHit]:
        hits: List[RetrievalHit] = []
        for card in self.cards:
            score, reasons, matched_terms = self._score_card(card, profile)
            if score <= 0:
                continue
            hits.append(RetrievalHit(card=card, score=score, reasons=reasons, matched_terms=matched_terms))
        hits.sort(key=lambda item: item.score, reverse=True)
        return hits

    def _score_card(self, card: KnowledgeCard, profile: QueryProfile) -> Tuple[float, List[str], List[str]]:
        title_text = card.title_lower
        desc_text = card.description_lower
        body_text = card.body_lower
        subdomain_text = card.subdomain_lower
        score = 0.0
        reasons: List[str] = []
        matched_terms: List[str] = []

        def add(points: float, reason: str) -> None:
            nonlocal score
            score += points
            reasons.append(reason)

        for phrase in profile.phrases:
            phrase_norm = phrase.lower()
            if phrase_norm in title_text:
                add(22.0, f"标题直接命中“{phrase}”")
                matched_terms.append(phrase)
            elif any(phrase == tag for tag in card.tags):
                add(18.0, f"标签直接命中“{phrase}”")
                matched_terms.append(phrase)
            elif phrase_norm in desc_text or phrase_norm in body_text:
                add(7.0, f"正文提到“{phrase}”")
                matched_terms.append(phrase)

        query_tokens = profile.tokens
        title_tokens = card.title_tokens
        desc_tokens = card.description_tokens
        body_tokens = card.body_tokens
        tag_tokens = card.tag_tokens

        overlap_title = len(query_tokens & title_tokens)
        overlap_tags = len(query_tokens & tag_tokens)
        overlap_desc = len(query_tokens & desc_tokens)
        overlap_body = len(query_tokens & body_tokens)
        if overlap_title:
            add(min(18.0, overlap_title * 4.5), f"标题词重合 {overlap_title} 项")
        if overlap_tags:
            add(min(16.0, overlap_tags * 4.0), f"标签词重合 {overlap_tags} 项")
        if overlap_desc:
            add(min(10.0, overlap_desc * 2.5), f"描述词重合 {overlap_desc} 项")
        if overlap_body:
            add(min(8.0, overlap_body * 1.2), f"正文词重合 {overlap_body} 项")

        domain_weight = profile.domain_weights.get(card.domain, 0.0)
        if domain_weight > 0:
            add(min(18.0, domain_weight * 9.0), f"查询意图需要领域 {card.domain}")
        if card.subdomain and any(hint.lower() in subdomain_text for hint in profile.phrases):
            add(6.0, f"子领域 {card.subdomain} 与查询短语贴近")

        # Structural fit: this is where "related" goes beyond lexical overlap.
        query_text = profile.query
        scene_analysis = profile.scene_analysis
        if profile.segmentation_mode and card.domain == "editing_continuity":
            add(10.0, "查询是分段生成，连续性知识高度相关")
        if profile.multiple_people and card.domain in {"blocking_staging_action", "cinematography", "character_performance"}:
            add(7.0, "多人物互动需要站位/镜头/表演约束")
        if scene_analysis.physical_state_constraints and card.domain in {"props_costume_makeup_hair", "production_design", "ai_generation_vfx"}:
            add(6.0, "场景含材质/状态/接触反馈约束")
        if scene_analysis.lighting_constraints and card.domain == "lighting_color":
            add(8.0, "查询明确涉及灯光逻辑")
        if scene_analysis.spatial_constraints and card.domain in {"scene_space", "blocking_staging_action"}:
            add(7.0, "查询明确涉及空间和走位")
        if (scene_analysis.visual_goals or scene_analysis.realism_focus) and card.domain in {"ai_generation_vfx", "delivery_evaluation_learning"}:
            add(7.0, "查询包含去 AI 感 / 写实目标")
        if scene_analysis.lighting_constraints:
            if card.domain == "lighting_color" and (
                (
                    "方向" in card.title or
                    "统一" in card.title or
                    "阴影" in card.body or
                    "柔光" in card.body or
                    "同一个光环境" in card.body
                ) and
                "皮肤" not in card.title and
                "portrait" not in card.subdomain
            ):
                add(14.0, "场景需要统一光环境和明确主光逻辑")
        if scene_analysis.spatial_constraints:
            if card.domain in {"scene_space", "cinematography"} and (
                "空间逻辑" in card.title or "空间" in card.title or "中景" in card.title or "覆盖" in card.title
            ):
                add(12.0, "场景强调空间方位和镜头覆盖")
        if scene_analysis.continuity_constraints:
            if card.domain in {"editing_continuity", "cinematography"} and (
                "动作" in card.title or "覆盖" in card.title or "切换" in card.title or "连续" in card.description
            ):
                add(10.0, "场景强调动作与状态连续性")

        # Quality metadata.
        if card.status == "verified":
            add(2.0, "已验证卡片")
        if card.confidence == "high":
            add(2.0, "高置信度")
        elif card.confidence == "medium":
            add(1.0, "中等置信度")

        # Penalties for known noisy clusters.
        penalties = 0.0
        if "horror" in card.subdomain or "/horror/" in str(card.path):
            if "horror" not in profile.negative_intents:
                penalties += 80.0
                reasons.append("惩罚：非恐怖查询，排斥 horror 卡")
        if "animation" in card.subdomain or "manga" in card.card_id or "二次元" in card.title:
            if "animation" not in profile.negative_intents:
                penalties += 55.0
                reasons.append("惩罚：写实场景，排斥动画/漫画表演卡")
        if any(word in card.card_id for word in ("skin_", "portrait", "butterfly_light")) or "皮肤" in card.title:
            if not any(term in query_text for term in ("脸", "皮肤", "毛孔", "鼻尖", "耳垂", "肖像", "特写")):
                penalties += 45.0
                reasons.append("惩罚：当前不是肖像皮肤细节任务，降低人像高光卡优先级")
        if card.domain == "sound_music" and not any(term in " ".join(scene_analysis.semantic_terms + scene_analysis.retrieval_terms) for term in ("音效", "雨声", "雷声", "脚步", "环境音", "音乐")):
            penalties += 16.0
            reasons.append("惩罚：查询未突出声音设计")
        if card.domain == "story_dramaturgy" and (
            scene_analysis.spatial_constraints or
            scene_analysis.lighting_constraints or
            scene_analysis.continuity_constraints
        ):
            penalties += 8.0
            reasons.append("惩罚：当前更需要执行层知识，不是戏剧结构卡")
        if card.domain == "ai_generation_vfx" and (
            "tool" in subdomain_text or
            "工具" in card.title or
            "lora" in card.title.lower() or
            "comfy" in card.title.lower() or
            "workflow" in card.title.lower() or
            any("工具" in tag or tag.lower() in {"lora", "comfyui", "workflow"} for tag in card.tags)
        ) and "tooling" not in profile.negative_intents:
            penalties += 18.0
            reasons.append("惩罚：当前是场景知识检索，不优先工具流卡")
        if "check" in card.card_id and "delivery_evaluation_learning" in card.domain and "检查" not in profile.query and "分析" not in profile.query:
            penalties += 6.0
            reasons.append("惩罚：诊断卡在生成前用途有限")
        if card.domain == "scene_space" and any(term in card.title for term in ("前景干扰", "遮挡")):
            if not any(term in " ".join(scene_analysis.semantic_terms + scene_analysis.retrieval_terms + scene_analysis.spatial_constraints) for term in ("前景", "遮挡", "雨滴", "玻璃反光", "路人")):
                penalties += 10.0
                reasons.append("惩罚：查询未要求前景干扰，不让遮挡类卡抢占空间逻辑位")

        final_score = score - penalties
        return final_score, unique_preserve_order(reasons), unique_preserve_order(matched_terms)

    def _select_with_coverage(
        self,
        hits: Sequence[RetrievalHit],
        profile: QueryProfile,
        top_k: int,
    ) -> List[RetrievalHit]:
        by_domain: Dict[str, List[RetrievalHit]] = defaultdict(list)
        for hit in hits:
            by_domain[hit.card.domain].append(hit)

        selected: List[RetrievalHit] = []
        selected_ids: Set[str] = set()

        # Step 1: guarantee one strong hit for each active domain when possible.
        for domain in profile.active_domains:
            candidates = by_domain.get(domain, [])
            if not candidates:
                continue
            best = candidates[0]
            if best.score < 10:
                continue
            selected.append(best)
            selected_ids.add(best.card.card_id)
            if len(selected) >= top_k:
                return selected

        # Step 2: fill with diversity-aware ranking.
        remaining = [hit for hit in hits if hit.card.card_id not in selected_ids]
        while remaining and len(selected) < top_k:
            best_idx = 0
            best_value = -10**9
            for idx, hit in enumerate(remaining):
                novelty_penalty = 0.0
                domain_bonus = 0.0
                same_domain_count = sum(1 for item in selected if item.card.domain == hit.card.domain)
                if same_domain_count == 0 and hit.card.domain in profile.active_domains:
                    domain_bonus += 6.0
                elif same_domain_count >= 2:
                    novelty_penalty += 8.0 * same_domain_count

                text_sim_penalty = 0.0
                for chosen in selected:
                    text_sim_penalty = max(text_sim_penalty, self._card_similarity(hit.card, chosen.card) * 12.0)

                utility = hit.score + domain_bonus - novelty_penalty - text_sim_penalty
                if utility > best_value:
                    best_value = utility
                    best_idx = idx
            selected.append(remaining.pop(best_idx))

        selected.sort(key=lambda item: item.score, reverse=True)
        return selected

    def _card_similarity(self, left: KnowledgeCard, right: KnowledgeCard) -> float:
        left_tokens = left.title_tokens | left.tag_tokens
        right_tokens = right.title_tokens | right.tag_tokens
        if not left_tokens or not right_tokens:
            return 0.0
        inter = len(left_tokens & right_tokens)
        union = len(left_tokens | right_tokens)
        return inter / union if union else 0.0

    def _coverage_summary(self, hits: Sequence[RetrievalHit], profile: QueryProfile) -> Dict[str, object]:
        domain_counts = Counter(hit.card.domain for hit in hits)
        return {
            "result_count": len(hits),
            "domain_counts": dict(domain_counts),
            "covered_active_domains": [domain for domain in profile.active_domains if domain_counts.get(domain, 0) > 0],
            "missing_active_domains": [domain for domain in profile.active_domains if domain_counts.get(domain, 0) == 0],
        }

    def _build_context_pack(self, hits: Sequence[RetrievalHit]) -> str:
        grouped: Dict[str, List[RetrievalHit]] = defaultdict(list)
        for hit in hits:
            grouped[hit.card.domain].append(hit)
        lines: List[str] = []
        for domain in CORE_DOMAINS + [domain for domain in grouped.keys() if domain not in CORE_DOMAINS]:
            if domain not in grouped:
                continue
            lines.append(f"## [{domain}]")
            for hit in grouped[domain][:3]:
                lines.append(f"- {hit.card.title} (score={hit.score:.1f})")
                if hit.card.description:
                    lines.append(f"  - 描述: {hit.card.description}")
                if hit.card.tags:
                    lines.append(f"  - 标签: {', '.join(hit.card.tags[:8])}")
                if hit.reasons:
                    lines.append(f"  - 相关原因: {'；'.join(hit.reasons[:3])}")
            lines.append("")
        return "\n".join(lines).strip()

    def _detect_negative_intents(self, query: str) -> Set[str]:
        lowered = query.lower()
        intents: Set[str] = set()
        for intent, hints in NEGATIVE_INTENTS.items():
            if any(hint.lower() in lowered for hint in hints):
                intents.add(intent)
        return intents


def format_markdown(result: Dict[str, object]) -> str:
    profile = result["query_profile"]
    assert isinstance(profile, dict)
    retrieved = result["retrieved"]
    assert isinstance(retrieved, list)
    iterations = result["iterations"]
    assert isinstance(iterations, list)

    lines = [
        "# Hybrid Prompt Knowledge Retrieval",
        "",
        "## Query",
        "",
        str(result["query"]),
        "",
        "## Query Profile",
        "",
        f"- Active domains: {', '.join(profile.get('active_domains', []))}",
        f"- Negative intents: {', '.join(profile.get('negative_intents', [])) or 'none'}",
        f"- Multiple people: {profile.get('multiple_people')}",
        f"- Segmentation mode: {profile.get('segmentation_mode')}",
        f"- Expansions: {', '.join(profile.get('expansions', [])) or 'none'}",
        "",
        "## Scene Analysis",
        "",
    ]

    scene_analysis = profile.get("scene_analysis", {})
    if isinstance(scene_analysis, dict):
        lines.extend([
            f"- Active domains: {', '.join(scene_analysis.get('active_domains', [])) or 'none'}",
            f"- Semantic terms: {', '.join(scene_analysis.get('semantic_terms', [])) or 'none'}",
            f"- Spatial constraints: {'；'.join(scene_analysis.get('spatial_constraints', [])) or 'none'}",
            f"- Lighting constraints: {'；'.join(scene_analysis.get('lighting_constraints', [])) or 'none'}",
            f"- Continuity constraints: {'；'.join(scene_analysis.get('continuity_constraints', [])) or 'none'}",
            f"- Physical state constraints: {'；'.join(scene_analysis.get('physical_state_constraints', [])) or 'none'}",
            f"- Visual goals: {'；'.join(scene_analysis.get('visual_goals', [])) or 'none'}",
            f"- Negative constraints: {'；'.join(scene_analysis.get('negative_constraints', [])) or 'none'}",
            "",
        ])

    lines.extend([
        "## Iterations",
        "",
    ])

    for item in iterations:
        assert isinstance(item, dict)
        lines.append(
            f"- Iteration {item.get('iteration')}: active_domains={item.get('active_domains')}, coverage={item.get('coverage')}"
        )

    lines.extend(["", "## Retrieved Cards", ""])
    for hit in retrieved:
        assert isinstance(hit, dict)
        lines.append(
            f"### {hit['rank']}. {hit['title']} [{hit['domain']}/{hit['subdomain']}] score={hit['score']}"
        )
        lines.append(f"- Path: {hit['path']}")
        lines.append(f"- Tags: {', '.join(hit.get('tags', [])) or 'none'}")
        lines.append(f"- Matched terms: {', '.join(hit.get('matched_terms', [])) or 'none'}")
        lines.append(f"- Why: {'；'.join(hit.get('reasons', [])) or 'no reasons'}")
        lines.append(f"- Description: {hit['description']}")
        lines.append("")

    lines.extend(["## Context Pack", "", str(result["context_pack"])])
    return "\n".join(lines).strip() + "\n"


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Hybrid prompt knowledge retriever")
    parser.add_argument("--query", help="Inline query text")
    parser.add_argument("--query-file", help="Path to a query text file")
    parser.add_argument("--kb-dir", default=str(DEFAULT_KB_DIR), help="Knowledge base directory")
    parser.add_argument("--top-k", type=int, default=40, help="Number of retrieved cards")
    parser.add_argument("--max-iterations", type=int, default=2, help="Gap-fill iterations")
    parser.add_argument("--llm-expand", action="store_true", help="Enable optional LLM term expansion")
    parser.add_argument("--json-out", help="Write JSON result to file")
    parser.add_argument("--markdown-out", help="Write Markdown result to file")
    return parser


def load_query(args: argparse.Namespace) -> str:
    if args.query:
        return args.query
    if args.query_file:
        return Path(args.query_file).read_text(encoding="utf-8")
    raise SystemExit("Provide --query or --query-file")


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()
    query = load_query(args)
    retriever = HybridPromptKnowledgeRetriever(Path(args.kb_dir))
    result = retriever.retrieve(
        query=query,
        top_k=max(1, args.top_k),
        use_llm_expansion=args.llm_expand,
        max_iterations=max(1, args.max_iterations),
    )

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.markdown_out:
        out_path = Path(args.markdown_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(format_markdown(result), encoding="utf-8")
    if not args.json_out and not args.markdown_out:
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
