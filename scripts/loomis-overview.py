"""Build L8, "The Loomis Method at a Glance", from the six labeled Loomis diagrams.

    python3 scripts/loomis-overview.py
    python3 scripts/loomis-overview.py --lang ja   # loomis-shiki-at-a-glance-overview.png

With --lang ja the panels are the Japanese-labeled loomis-shiki-* diagrams
(scripts/loomis-diagrams.py --lang ja) and the title and captions are Japanese.
The frozen check applies to the English panels only.

Input: the labeled L1-L6 files made by scripts/loomis-diagrams.py, in
assets/blog-source/2026-12-loomis/candidates/. The script first checks each
one against the frozen checksums in assets/blog-source/2026-12-loomis/frozen.sha256
and stops if any has changed.

Output: assets/blog-source/2026-12-loomis/candidates/loomis-method-at-a-glance-overview.png
(2400 x 3000, diagram-specs.md §3). Six numbered panels, 2 columns x 3 rows, in
the article's teaching order. Each panel is the labeled diagram, scaled DOWN
only (LANCZOS) to fit its cell: nothing is redrawn, cropped or retouched. The
only additions are the sheet title, one numbered line under each panel and the
Sketch Steps wordmark. No credit line: the credit wording waits for the drawing
review (diagram-specs.md §4).

Requires Pillow. Text uses the committed M PLUS Rounded 1c subset.
"""

import hashlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/blog-source/2026-12-loomis/candidates"
FROZEN = ROOT / "assets/blog-source/2026-12-loomis/frozen.sha256"
OUT = SRC / "loomis-method-at-a-glance-overview.png"
FONT_DIR = ROOT / "assets/fonts/m-plus-rounded-1c"
WORDMARK = ROOT / "public/images/sketch-steps-wordmark.png"

PANELS = [
    ("loomis-method-cranium-ball-and-side-plane", "The cranium ball"),
    ("loomis-method-side-plane-front-three-quarter-profile", "The side planes"),
    ("loomis-method-front-view-guidelines-facial-thirds", "Brow, nose and chin lines"),
    ("loomis-method-jaw-construction-front-and-profile", "The jaw and chin"),
    ("loomis-method-head-tilted-up-and-down", "Tilting the head"),
    ("loomis-method-head-construction-front-three-quarter-profile", "Front, three-quarter, profile"),
]
TITLE = "The Loomis Method at a Glance"
CAPTIONS_JA = ["頭蓋の球", "側面", "眉・鼻・あごの線", "あごとエラ", "頭の傾き", "正面・斜め・横顔"]
TITLE_JA = "ひと目でわかるルーミス式"

W, H = 2400, 3000
MARGIN, GAP, PAD = 64, 40, 20
TITLE_H = 190
CAPTION_H = 104
FOOTER_H = 110
CELL_W = (W - 2 * MARGIN - GAP) // 2
CELL_H = (H - TITLE_H - FOOTER_H - 3 * CAPTION_H - 2 * GAP - MARGIN) // 3

INK = (43, 43, 43)
CRIMSON = (200, 30, 60)
WHITE = (255, 255, 255)
FRAME = (225, 225, 225)


def font(size):
    return ImageFont.truetype(str(FONT_DIR / "MPlusRounded1c-Bold.subset.ttf"), size)


def check_coverage(texts):
    covered = set((FONT_DIR / "coverage.txt").read_text(encoding="utf-8"))
    missing = sorted({c for t in texts for c in t if c != " " and c not in covered})
    if missing:
        raise SystemExit(f"Font subset is missing: {''.join(missing)}")


def check_frozen(names):
    frozen = {}
    for line in FROZEN.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            frozen[name.strip()] = digest
    for name in names:
        digest = hashlib.sha256((SRC / name).read_bytes()).hexdigest()
        if frozen.get(name) != digest:
            raise SystemExit(f"{name} differs from the frozen design (frozen.sha256)")


def main(argv):
    lang = argv[argv.index("--lang") + 1] if "--lang" in argv else "en"
    if lang not in ("en", "ja"):
        raise SystemExit("--lang must be en or ja")
    if lang == "ja":
        panels = [(n.replace("loomis-method", "loomis-shiki", 1), c) for (n, _), c in zip(PANELS, CAPTIONS_JA)]
        title, out = TITLE_JA, SRC / "loomis-shiki-at-a-glance-overview.png"
    else:
        panels, title, out = PANELS, TITLE, OUT
        check_frozen([f"{n}.png" for n, _ in PANELS])
    check_coverage([title, "0123456789", *(t for _, t in panels)])
    sheet = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(sheet)
    d.text((W // 2, MARGIN + (TITLE_H - MARGIN) // 2), title, font=font(96), fill=INK, anchor="mm")

    num_font, cap_font, r = font(44), font(58), 34
    for i, (name, caption) in enumerate(panels):
        row, col = divmod(i, 2)
        x = MARGIN + col * (CELL_W + GAP)
        y = TITLE_H + row * (CELL_H + CAPTION_H + GAP)
        panel = Image.open(SRC / f"{name}.png").convert("RGB")
        scale = min((CELL_W - 2 * PAD) / panel.width, (CELL_H - 2 * PAD) / panel.height)
        if scale >= 1:
            raise SystemExit(f"{name} would be upscaled")
        panel = panel.resize((round(panel.width * scale), round(panel.height * scale)), Image.LANCZOS)
        sheet.paste(panel, (x + (CELL_W - panel.width) // 2, y + (CELL_H - panel.height) // 2))
        d.rounded_rectangle([x, y, x + CELL_W, y + CELL_H + CAPTION_H], 24, outline=FRAME, width=3)
        cy = y + CELL_H + CAPTION_H // 2 - 4
        d.ellipse([x + 32, cy - r, x + 32 + 2 * r, cy + r], fill=CRIMSON)
        d.text((x + 32 + r, cy), str(i + 1), font=num_font, fill=WHITE, anchor="mm")
        d.text((x + 32 + 2 * r + 24, cy), caption, font=cap_font, fill=INK, anchor="lm")

    mark = Image.open(WORDMARK).convert("RGBA")
    mh = 60
    if mh > mark.height:
        raise SystemExit("Wordmark would be upscaled")
    mark = mark.resize((round(mark.width * mh / mark.height), mh), Image.LANCZOS)
    sheet.paste(mark, ((W - mark.width) // 2, H - FOOTER_H + (FOOTER_H - mh) // 2 - 10), mark)

    sheet.save(out, "PNG", optimize=True)
    print(f"{out.relative_to(ROOT)} {W}x{H} (cells {CELL_W}x{CELL_H})")


if __name__ == "__main__":
    main(sys.argv[1:])
