"""Builds the images of the product page site/lingua/ from source-assets/lingo/.

    python tools/build-lingo-assets.py            # writes site/lingua/assets/
    python tools/build-lingo-assets.py --out DIR  # writes somewhere else (to compare settings)

Sources live in source-assets/lingo/ (they are not deployed). They come from the Linguii app
(D:\\Workspace\\Linguii, the app behind Yunamii Lingua):
  store/*.png       the 1080 x 1920 store graphics (headline and screen), English, for the product page and the
                    Lingua section of the main page: build/promo/yunamii-lingua-play-store-en/ of the app
  promo/*.png       the promo graphic "Learn with pictures": build/promo/yunamii-lingua-feature-graphics-en/
  words/*.webp      paper-collage pictures of words, for the word card: assets/pictures/
  maps/map_*.webp   the painted island of each course: assets/ui/day/
  scene/*.webp      the painted Japanese evening behind the "Practice" part: assets/ui/
  icon-512.png      the app icon (the Shiba with a book): docs/store/icon-512.png

Output (what the pages load):
  store/*.webp      the store graphics at 720 px width (shown at about 300 css px)
  promo/*.webp      the promo graphic in its own size (it is shown as wide as the page)
  words/, scene/    copied unchanged (they are lossy WebP already: nothing is encoded twice)
  maps/*.webp       the islands at 720 px width (shown at up to about 400 css px)
  icon.webp         the app icon at 192 x 192

The fonts of the product page have their own script: tools/build-lingo-fonts.py. Needs Pillow only.
"""
import argparse
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source-assets" / "lingo"
TARGET = ROOT / "site" / "lingua" / "assets"

QUALITY = 88
MAP_QUALITY = 80
STORE_WIDTH = 720
MAP_WIDTH = 720
ICON_SIZE = 192


def sources(folder: str, pattern: str) -> list[Path]:
    found = sorted((SOURCE / folder).glob(pattern))
    if not found:
        raise SystemExit(f"no {pattern} in {SOURCE / folder}")
    return found


def narrowed(image: Image.Image, width: int) -> Image.Image:
    return image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)


def report(out: Path, target: Path) -> int:
    size = target.stat().st_size
    with Image.open(target) as image:
        print(f"{target.relative_to(out).as_posix():32s} {size // 1024:4d} KB  {image.width} x {image.height}")
    return size


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=TARGET)
    parser.add_argument("--quality", type=int, default=QUALITY, help="of the store and promo graphics")
    args = parser.parse_args()
    out: Path = args.out
    total = 0

    # (folder, pattern, width or None to keep the size, quality)
    for folder, pattern, width, quality in (("store", "*.png", STORE_WIDTH, args.quality),
                                            ("promo", "*.png", None, args.quality),
                                            ("maps", "*.webp", MAP_WIDTH, MAP_QUALITY)):
        found = sources(folder, pattern)
        (out / folder).mkdir(parents=True, exist_ok=True)
        for source in found:
            image = Image.open(source).convert("RGB")
            if width:
                image = narrowed(image, width)
            target = out / folder / f"{source.stem}.webp"
            image.save(target, "WEBP", quality=quality, method=6)
            total += report(out, target)

    for folder in ("words", "scene"):
        found = sources(folder, "*.webp")
        (out / folder).mkdir(parents=True, exist_ok=True)
        for source in found:
            target = out / folder / source.name
            shutil.copyfile(source, target)
            total += report(out, target)

    icon = Image.open(SOURCE / "icon-512.png").convert("RGB").resize((ICON_SIZE, ICON_SIZE), Image.LANCZOS)
    icon.save(out / "icon.webp", "WEBP", quality=90, method=6)
    total += report(out, out / "icon.webp")
    print(f"total {total // 1024} KB")


if __name__ == "__main__":
    main()
