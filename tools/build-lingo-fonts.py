"""Builds the web fonts of the product page site/lingua/ from the fonts of the Linguii app (D:\\Workspace\\Linguii).

    python tools/build-lingo-fonts.py      # needs fontTools and brotli (Miniforge's python has both)

The page speaks in the app's voice, so it is set in the app's fonts (all SIL Open Font License, the licences are copied
next to the fonts): Nunito for the text, LXGW WenKai TC for Chinese and Zhuyin, Klee One for Japanese, Noto Sans KR for
Korean. Each font is cut to what the page can show: Nunito to Latin and the usual punctuation, the three others to the
characters that occur in site/lingua/index.html and lingo.js. Run it again after changing a word on the page; it fails when
a character is in none of the fonts that could draw it.
"""
import re
import shutil
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
APP = Path("D:/Workspace/Linguii/assets")
PAGE = ROOT / "site" / "lingua"
TARGET = PAGE / "assets" / "fonts"

LATIN = [(0x20, 0x7E), (0xA0, 0x17F), (0x1CD, 0x1DC), (0x2013, 0x2014), (0x2018, 0x201D), (0x2022, 0x2022),
         (0x2026, 0x2026), (0x2039, 0x203A), (0x20AC, 0x20AC)]
NUNITO = {"nunito-600": "Nunito-SemiBold", "nunito-700": "Nunito-Bold", "nunito-900": "Nunito-Black"}
ASIAN = {"lingua-zh": "LXGWWenKaiTC-Regular", "lingua-ja": "KleeOne-SemiBold", "lingua-ko": "NotoSansKR-Bold"}
LICENCES = ["OFL-Nunito.txt", "OFL-LXGWWenKaiTC.txt", "OFL-KleeOne.txt", "OFL-NotoSansKR.txt"]

# which fonts must be able to draw a character of a script (one of them is enough)
SCRIPTS = [
    ("Zhuyin", r"[ㄅ-ㄯˊˇˋ˙]", ["lingua-zh"]),
    ("kana", r"[぀-ヿ]", ["lingua-ja"]),
    ("Hangul", r"[가-힯]", ["lingua-ko"]),
    ("Han", r"[一-鿿]", ["lingua-zh", "lingua-ja"]),
]


def write(source: Path, name: str, codepoints: set[int]) -> None:
    options = subset.Options(flavor="woff2", layout_features=["*"], name_IDs=["*"])
    font = TTFont(source)
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=codepoints)
    cutter.subset(font)
    target = TARGET / f"{name}.woff2"
    subset.save_font(font, target, options)
    print(f"{target.name:18s} {target.stat().st_size / 1024:6.1f} KB")


def main() -> None:
    text = "".join((PAGE / file).read_text(encoding="utf-8") for file in ("index.html", "lingo.js"))
    TARGET.mkdir(parents=True, exist_ok=True)

    latin = {c for first, last in LATIN for c in range(first, last + 1)}
    for name, source in NUNITO.items():
        write(APP / "fonts" / f"{source}.ttf", name, latin)

    cmaps = {name: TTFont(APP / "fonts" / f"{source}.ttf").getBestCmap() for name, source in ASIAN.items()}
    wanted: dict[str, set[int]] = {name: set() for name in ASIAN}
    for script, pattern, fonts in SCRIPTS:
        for char in sorted(set(re.findall(pattern, text))):
            able = [name for name in fonts if ord(char) in cmaps[name]]
            if not able:
                raise SystemExit(f"{script} character {char!r} (U+{ord(char):04X}) is in none of: {', '.join(fonts)}")
            for name in able:
                wanted[name].add(ord(char))
    for name, source in ASIAN.items():
        if not wanted[name]:
            raise SystemExit(f"{name}: the page has no character for this font")
        write(APP / "fonts" / f"{source}.ttf", name, wanted[name] | {0x20})

    for licence in LICENCES:
        shutil.copyfile(APP / "licenses" / licence, TARGET / licence)


if __name__ == "__main__":
    main()
