# AI短剧一键生成 核心版

这是从原项目中抽出的最小可运行版本，只保留“一键生成 AI 短剧”主流程的核心代码。

## 包含内容

- `seedance_kb_v2/`
  核心一键生成流水线，负责剧本分段、知识库增强、角色提示词、场景提示词、blocking、storyboard 编译。
- `hybrid_prompt_knowledge_retriever_v1.py`
  知识库混合召回器。
- `continuity_story_prompt_builder.py`
  召回结果后过滤与连续性辅助逻辑。
- `knowledge_base/20_domain_models/`
  运行检索时需要的核心知识库。
- `run_shortdrama.py`
  Python 启动入口。
- `一键生成AI短剧.command`
  命令行快捷入口。

## 依赖安装

```bash
cd /Users/4paradigm/Desktop/AI短剧一键生成_核心版
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 最小运行方式

```bash
cd /Users/4paradigm/Desktop/AI短剧一键生成_核心版
python3 run_shortdrama.py \
  --input /绝对路径/剧本.txt \
  --output-dir /绝对路径/outputs \
  --api-key 你的LLM_API_KEY \
  --base-url https://api.openai.com/v1 \
  --model gpt-4.1
```

也可以：

```bash
./一键生成AI短剧.command \
  --input /绝对路径/剧本.txt \
  --output-dir /绝对路径/outputs \
  --api-key 你的LLM_API_KEY \
  --base-url https://api.openai.com/v1 \
  --model gpt-4.1
```

## 常用参数

- `--input`
  输入剧本，支持 `.docx` `.md` `.txt`
- `--output-dir`
  输出目录
- `--seed-descriptions`
  可选，角色/场景种子描述 markdown
- `--manifest`
  可选，参考图与场景图映射 JSON
- `--seedance-style-reference`
  可选，风格参考 markdown
- `--kb-dir`
  可选，默认使用 `knowledge_base/20_domain_models`
- `--kb-top-k`
  知识库召回上限，默认 `24`
- `--generate-character-images`
  生成角色图
- `--generate-scene-images`
  生成场景图
- `--image-api-url`
  生图接口地址
- `--image-model`
  生图模型名
- `--generate-videos`
  调用 Seedance2.0 API 生成最终视频
- `--video-api-base-url`
  Seedance2.0 API 基础地址，默认 `https://vb.movieflow.ai/seedance2`
- `--video-model`
  视频模型名，默认 `sd2.0-fast`

## 可选环境变量

- `OPENAI_API_KEY`
- `OPENAI_BASE_URL`
- `OPENAI_MODEL`
- `IMAGE_API_KEY`
- `VIDEO_API_KEY`

如果不传 `--api-key / --base-url / --model`，代码会尝试从环境变量读取；再不行就回退到 `codex_cli` 模式。

## 输出结果

主流程会输出：

- 分段 JSON
- 结构化剧本 JSON
- `kb_scene_retrieval / kb_segment_retrieval / kb_character_retrieval`
- 角色提示词
- 场景提示词
- segment blocking
- Seedance storyboard markdown
- `resolved_manifest.json`
  已解析并自动补齐的人物参考图、场景图、站位图映射
- 可选 Seedance2.0 视频任务结果
- 可选角色图、场景图、overlay grounding 结果

如果启用了角色图 / 场景图 / 站位图产出，流程会在这些素材生成完成后，重新编译一次最终 `Seedance2.0 storyboard`，把每段对应的人物参考图、场景参考图、站位图显式写进 prompt。

如果要把视觉站位校准切到 Qwen3-VL，直接传：

- `--vision-api-key`
- `--vision-base-url https://api.jielan.digital/v1`
- `--vision-model qwen3-vl-flash`

整批推荐先用 `qwen3-vl-flash`，疑难段再单独切 `qwen3-vl-235b-a22b-thinking`。

## 精简说明

这个核心版没有打包原仓库里其他实验脚本、历史版本脚本和非必要资源，只保留当前主流程必需依赖。
