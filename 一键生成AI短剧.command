#!/bin/zsh
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [ "$#" -eq 0 ]; then
  echo "用法："
  echo "  ./一键生成AI短剧.command --input 剧本文件 --output-dir 输出目录 [其他参数]"
  echo ""
  echo "示例："
  echo "  ./一键生成AI短剧.command --input demo.txt --output-dir outputs --api-key xxx --base-url https://api.openai.com/v1 --model gpt-4.1"
  echo ""
  echo "按回车退出。"
  read
  exit 0
fi

python3 run_shortdrama.py "$@"
