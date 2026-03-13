import os
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT  # 原图所在目录（与 index.html 同级）
OUT_DIR = ROOT / "compressed"

# 认为“太大”的阈值（单位：MB）
MAX_SIZE_MB = 2.0

# 重新压缩时的 JPEG 参数：
# - 质量 90：肉眼基本无损
# - optimize / progressive：体积更小
JPEG_QUALITY = 90


def human_size(num_bytes: int) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.1f}{unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f}TB"


def compress_image(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)

    before = src.stat().st_size

    with Image.open(src) as im:
        im = im.convert("RGB")
        im.save(
            dst,
            "JPEG",
            quality=JPEG_QUALITY,
            optimize=True,
            progressive=True,
            subsampling=0,
        )

    after = dst.stat().st_size
    print(
        f"[压缩] {src.name}: {human_size(before)} -> {human_size(after)} "
        f"({after / before * 100:.1f}%)"
    )


def copy_image(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.resolve() == dst.resolve():
        return
    data = src.read_bytes()
    dst.write_bytes(data)
    print(f"[保留] {src.name}: {human_size(len(data))} (未超过阈值)")


def main() -> None:
    print(f"原图目录: {SRC_DIR}")
    print(f"输出目录: {OUT_DIR}")
    print(f"阈值: {MAX_SIZE_MB} MB\n")

    count = 0
    for src in sorted(SRC_DIR.glob("*.jpg")):
        dst = OUT_DIR / src.name
        size_mb = src.stat().st_size / (1024 * 1024)

        if size_mb > MAX_SIZE_MB:
            compress_image(src, dst)
        else:
            # 小图直接原样复制，方便统一使用 compressed 目录
            copy_image(src, dst)

        count += 1

    if count == 0:
        print("未在当前目录找到任何 .jpg 原图。")
    else:
        print(f"\n完成：已在 {OUT_DIR} 中生成 {count} 张图片。")


if __name__ == "__main__":
    main()

