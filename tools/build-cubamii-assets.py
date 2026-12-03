"""Builds site/cubamii/assets/ (store graphics and promo banners as WebP, the app icon) for the Cubamii product page
and the Cubamii section of the main page.

Source is the store folder of the Cubamii project (D:/Workspace/Voxeloku/store): the English light Play Store graphics in
portrait (promo/play-store-hochformat-en-light-soft, 1080 x 1920) and two feature graphics (feature-concepts/*/sources,
cut to the 1024 : 500 of the store). The progress in the app screens inside them is seeded demo progress. Pillow only.

    python tools/build-cubamii-assets.py [STORE_DIR]
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "cubamii" / "assets"
STORE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Workspace/Voxeloku/store")
GRAPHICS = STORE / "promo" / "play-store-hochformat-en-light-soft"
ICON = STORE / "assets" / "icon-512.png"

# output name -> source file (without .png)
CARDS = {
    "whats-inside": "01-whats-inside-the-block",
    "read-the-numbers": "02-read-the-numbers",
    "layer-by-layer": "03-layer-by-layer",
    "hidden-figure": "04-uncover-the-hidden-figure",
    "collection": "05-build-your-collection",
    "three-lines": "06-one-cube-three-lines",
    "next-puzzle": "07-daily-and-weekly-puzzles",
    "garden": "08-a-garden-made-of-cubes",
    "animals": "09-collection-animals",
    "landmarks": "10-collection-landmarks",
    "little-worlds": "11-collection-dioramas",
}
CARD_WIDTH = 720  # a card is at most ~300 px wide on the page; 2x and some reserve for sharp screens
BANNERS = {
    "chisel-fox": "feature-concepts/2026-11-21-meisseln/sources/E-meisselschlag.png",
    "block-to-garden": "feature-concepts/2026-11-21-garten-hell/sources/N-garten-hell-verlauf.png",
}
BANNER_RATIO = 1024 / 500


def load(path):
    if not path.exists():
        raise FileNotFoundError(path)
    return Image.open(path).convert("RGB")


def save(im, folder, name):
    target = OUT / folder / f"{name}.webp"
    target.parent.mkdir(parents=True, exist_ok=True)
    im.save(target, "WEBP", quality=82, method=6)
    print(f"{folder}/{target.name}", im.size, target.stat().st_size // 1024, "KB")


def main():
    for name, src in CARDS.items():
        im = load(GRAPHICS / f"{src}.png")
        save(im.resize((CARD_WIDTH, round(im.height * CARD_WIDTH / im.width)), Image.LANCZOS), "store", name)
    for name, src in BANNERS.items():
        im = load(STORE / src)
        w, h = min(im.width, round(im.height * BANNER_RATIO)), min(im.height, round(im.width / BANNER_RATIO))
        left, top = (im.width - w) // 2, (im.height - h) // 2
        save(im.crop((left, top, left + w, top + h)), "promo", name)
    ic = load_icon()
    ic.save(OUT / "icon.webp", "WEBP", quality=90, method=6)
    print("icon.webp", (OUT / "icon.webp").stat().st_size // 1024, "KB")


def load_icon():
    if not ICON.exists():
        raise FileNotFoundError(ICON)
    return Image.open(ICON).convert("RGBA").resize((192, 192), Image.LANCZOS)


if __name__ == "__main__":
    main()
