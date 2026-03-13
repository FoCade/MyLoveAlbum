import os
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "thumbs"

# 你可以按需调整：手机上 1024/1280 通常够清晰又很省
MAX_EDGE = 1280
JPEG_QUALITY = 82


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for i in range(1, 35):
        src = ROOT / f"{i}.jpg"
        if not src.exists():
            print(f"[跳过] 找不到 {src.name}")
            continue

        dst = OUT_DIR / f"{i}.jpg"
        with Image.open(src) as im:
            im = im.convert("RGB")
            im.thumbnail((MAX_EDGE, MAX_EDGE), Image.Resampling.LANCZOS)
            im.save(dst, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)

        print(f"[OK] {src.name} -> thumbs/{dst.name}")

    print("\n完成：已生成 thumbs/1.jpg ~ thumbs/34.jpg")


if __name__ == "__main__":
    main()
