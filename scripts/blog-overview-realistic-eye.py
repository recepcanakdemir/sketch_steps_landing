"""Build the labeled 9-step overview for the English realistic-eye article.

    python3 scripts/blog-overview-realistic-eye.py

Output: public/blog/how-to-draw-a-realistic-eye/how-to-draw-a-realistic-eye-9-steps-overview.jpg

Input: the nine published step crops in public/blog/riaru-na-me-no-kakikata/
(native-resolution crops of the owner's V2 overview, upload-41; provenance in
assets/blog-source/2026-11-ja-v2/README.md). Each panel is pasted at its
native size (629-630 px): nothing is scaled, upscaled, redrawn or retouched.
The only additions are a title, a numbered label under each panel (the
article's step titles, shortened) and the Sketch Steps wordmark.

Requires Pillow (pip install Pillow). The label font is the committed
M PLUS Rounded 1c subset; the script checks that it covers every character.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "public/blog/riaru-na-me-no-kakikata"
OUT = ROOT / "public/blog/how-to-draw-a-realistic-eye/how-to-draw-a-realistic-eye-9-steps-overview.jpg"
FONT_DIR = ROOT / "assets/fonts/m-plus-rounded-1c"
WORDMARK = ROOT / "public/images/sketch-steps-wordmark.png"

STEPS = [
    ("iris-circle", "Iris circle and tilt lines"),
    ("eye-shape-guides", "Eye shape, brow and socket guides"),
    ("eyelids", "Lid thickness and crease"),
    ("iris-pupil", "Iris and pupil"),
    ("catchlight", "Mark the catchlight"),
    ("first-shading", "First layer of tone"),
    ("iris-texture-lashes", "Iris texture and lashes"),
    ("dark-lashes-brow", "Darker brow and lashes"),
    ("finished", "Final contrast"),
]
TITLE = "How to Draw a Realistic Eye in Pencil: 9 Steps"
FOOTER = "Drawing stages generated with Sketch Steps"

CELL = 630  # panels are 629 or 630 px; centered in a 630 px cell
GAP = 28
MARGIN = 48
TITLE_H = 120
LABEL_H = 78
FOOTER_H = 84
INK = (39, 21, 10)
SOFT = (110, 92, 80)
CRIMSON = (200, 30, 60)
PAPER = (255, 255, 255)
LINE = (232, 224, 216)


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / f"MPlusRounded1c-{weight}.subset.ttf"), size)


def check_coverage(texts: list[str]) -> None:
    covered = set((FONT_DIR / "coverage.txt").read_text(encoding="utf-8"))
    missing = sorted({c for t in texts for c in t if c != " " and c not in covered})
    if missing:
        raise SystemExit(f"Font subset is missing: {''.join(missing)}")


def main() -> None:
    check_coverage([TITLE, FOOTER, *(label for _, label in STEPS), "0123456789"])
    width = MARGIN * 2 + CELL * 3 + GAP * 2
    height = MARGIN + TITLE_H + 3 * (CELL + LABEL_H) + 2 * GAP + FOOTER_H
    sheet = Image.new("RGB", (width, height), PAPER)
    draw = ImageDraw.Draw(sheet)

    draw.text((MARGIN, MARGIN), TITLE, font=font("Bold", 60), fill=INK)

    label_font = font("Bold", 32)
    number_font = font("Bold", 28)
    top = MARGIN + TITLE_H
    for index, (name, label) in enumerate(STEPS):
        row, col = divmod(index, 3)
        x = MARGIN + col * (CELL + GAP)
        y = top + row * (CELL + LABEL_H + GAP)
        panel = Image.open(SRC / f"realistic-eye-drawing-step-{index + 1:02d}-{name}.jpg").convert("RGB")
        if panel.width > CELL or panel.height > CELL:
            raise SystemExit(f"Panel {index + 1} is larger than the cell")
        draw.rectangle([x - 1, y - 1, x + CELL, y + CELL], outline=LINE, width=2)
        sheet.paste(panel, (x + (CELL - panel.width) // 2, y + (CELL - panel.height) // 2))

        cy = y + CELL + LABEL_H // 2
        r = 22
        draw.ellipse([x, cy - r, x + 2 * r, cy + r], fill=CRIMSON)
        draw.text((x + r, cy), str(index + 1), font=number_font, fill=PAPER, anchor="mm")
        draw.text((x + 2 * r + 16, cy), label, font=label_font, fill=INK, anchor="lm")

    mark = Image.open(WORDMARK).convert("RGBA")
    mark_h = 44
    mark = mark.resize((round(mark.width * mark_h / mark.height), mark_h), Image.LANCZOS)
    if mark.height > Image.open(WORDMARK).height:
        raise SystemExit("Wordmark would be upscaled")
    fy = height - FOOTER_H + (FOOTER_H - mark_h) // 2 - 8
    sheet.paste(mark, (width - MARGIN - mark.width, fy), mark)
    draw.text(
        (MARGIN, fy + mark_h // 2),
        FOOTER,
        font=font("Regular", 26),
        fill=SOFT,
        anchor="lm",
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, "JPEG", quality=88, optimize=True, progressive=True)
    print(f"{OUT.relative_to(ROOT)} {sheet.width}x{sheet.height}")


if __name__ == "__main__":
    main()
