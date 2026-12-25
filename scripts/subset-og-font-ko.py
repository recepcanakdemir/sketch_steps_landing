"""
Builds the Korean font files used by the social share image
(assets/fonts/noto-sans-kr/), so `next build` never needs the network.

The site itself uses the visitor's system Korean font (Apple SD Gothic Neo,
Noto Sans CJK KR, Malgun Gothic: see tailwind.config.ts), so no Korean web
font is downloaded. Only the share image, which the renderer draws without
system fonts, needs a font file in the repo.

Source: Noto Sans KR (SIL Open Font License 1.1, no Reserved Font Name; the
copyright notice stays in the name table, the licence is in OFL.txt). Pass
the font files as arguments: either the static or variable TTF/WOFF2 files
from Google Fonts, or the unicode-range slices next/font writes to
.next/static/media. Variable files are pinned to weights 400 and 700.

The subset covers ASCII, Latin-1, common punctuation and every character in
messages/ko.json. lib/social-image.tsx refuses to render text containing a
character outside coverage.txt, so after changing the Korean share-image
copy, run:

    python3 scripts/subset-og-font-ko.py path/to/NotoSansKR*.ttf

Requires: pip install fonttools brotli
"""

import json
import os
import sys

from fontTools.merge import Merger
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets", "fonts", "noto-sans-kr")
WEIGHTS = {400: "Regular", 700: "Bold"}


def message_chars():
    with open(os.path.join(ROOT, "messages", "ko.json"), encoding="utf-8") as f:
        data = json.load(f)
    chars = set()

    def walk(value):
        if isinstance(value, dict):
            for v in value.values():
                walk(v)
        elif isinstance(value, list):
            for v in value:
                walk(v)
        elif isinstance(value, str):
            chars.update(value)

    walk(data)
    return chars


def required_codepoints():
    cps = set(range(0x20, 0x7F))  # ASCII
    cps |= set(range(0xA1, 0x100))  # Latin-1
    cps |= {0x00A0, 0x00A9, 0x00B7, 0x2014, 0x2026, 0x2018, 0x2019, 0x201C, 0x201D}
    cps |= {ord(c) for c in message_chars() if c not in "\n"}
    return cps


def build(weight, files, codepoints):
    options = Options()
    options.layout_features = []  # the image renderer needs plain glyphs only
    options.name_IDs = ["*"]  # keep copyright, version and licence records
    options.notdef_outline = True
    parts = []
    done = set()
    for i, path in enumerate(sorted(files)):
        font = TTFont(path)
        # Each character from one file only: the slices overlap (space etc.).
        present = (codepoints & set(font.getBestCmap())) - done
        if not present:
            continue
        done |= present
        if "fvar" in font:
            font = instancer.instantiateVariableFont(font, {"wght": weight})
        elif font["OS/2"].usWeightClass != weight:
            continue
        subsetter = Subsetter(options)
        subsetter.populate(unicodes=present)
        subsetter.subset(font)
        # Layout and leftover variation tables are not needed for plain
        # glyphs, and the merger cannot combine them.
        for tag in ("BASE", "GDEF", "GPOS", "GSUB", "HVAR", "MVAR", "STAT", "vhea", "vmtx"):
            if tag in font:
                del font[tag]
        font.flavor = None
        part = os.path.join(OUT_DIR, f".part-{weight}-{i}.ttf")
        font.save(part)
        parts.append(part)
    if not parts:
        sys.exit(f"No Noto Sans KR glyphs found for weight {weight}.")
    merged = Merger().merge(parts) if len(parts) > 1 else TTFont(parts[0])
    for part in parts:
        os.remove(part)
    out = os.path.join(OUT_DIR, f"NotoSansKR-{WEIGHTS[weight]}.subset.ttf")
    merged.save(out)
    return out, set(merged.getBestCmap())


def main():
    files = sys.argv[1:]
    if not files:
        sys.exit(__doc__)
    os.makedirs(OUT_DIR, exist_ok=True)
    wanted = required_codepoints()
    covered = None
    for weight in WEIGHTS:
        out, cps = build(weight, files, wanted)
        covered = cps if covered is None else covered & cps
        print(f"{os.path.relpath(out, ROOT)}: {len(cps)} characters, {os.path.getsize(out) // 1024} KB")
    missing = sorted(cp for cp in wanted - covered if cp >= 0x80)
    if missing:
        print("Not in the font (left out):", "".join(chr(cp) for cp in missing if cp > 0x20))
    with open(os.path.join(OUT_DIR, "coverage.txt"), "w", encoding="utf-8") as f:
        f.write("".join(chr(cp) for cp in sorted(covered) if cp >= 0x20))


if __name__ == "__main__":
    main()
