from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="拼接下载后的分段视频为单个成片。")
    parser.add_argument("--video-dir", required=True, help="包含 segment_*.mp4 的目录")
    parser.add_argument("--output", required=True, help="输出成片路径")
    return parser


def run(command: list[str]) -> None:
    subprocess.run(command, check=True)


def main() -> int:
    args = build_parser().parse_args()
    video_dir = Path(args.video_dir).resolve()
    output_path = Path(args.output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    videos = sorted(video_dir.glob("segment_*.mp4"))
    if not videos:
        raise FileNotFoundError(f"未找到分段视频：{video_dir}")

    concat_file = output_path.parent / f"{output_path.stem}_concat.txt"
    concat_file.write_text(
        "\n".join(f"file '{path.as_posix()}'" for path in videos) + "\n",
        encoding="utf-8",
    )

    try:
        run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_file),
                "-c",
                "copy",
                str(output_path),
            ]
        )
    except subprocess.CalledProcessError:
        run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_file),
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "20",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                str(output_path),
            ]
        )
    finally:
        concat_file.unlink(missing_ok=True)

    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
