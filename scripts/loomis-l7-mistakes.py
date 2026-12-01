"""Build the L7 "common mistakes" construction drafts for the Loomis article.

    python3 scripts/loomis-l7-mistakes.py

Outputs (DRAFTS, not published, awaiting the drawing review):
    assets/blog-source/2026-12-loomis/l7-drafts/
        loomis-method-mistake-straight-center-line.png            (labeled)
        loomis-method-mistake-straight-center-line-unlabeled.png
        loomis-method-mistake-chin-on-the-ball.png                (labeled)
        loomis-method-mistake-chin-on-the-ball-unlabeled.png

How they are made: every line is computed from the construction geometry in
docs/editorial/loomis-method/diagram-specs.md §1.6 (itself taken from Andrew
Loomis, Drawing the Head and Hands, 1956, Plates 1-3 and 18; see
accuracy-review.md). No image-generation model, photo, tracing or existing
diagram is used. The head is a sphere of radius R; points in "head space"
(x to the head's left as seen by the viewer in front view, y up, z toward the
viewer) are rotated and projected orthographically (eye level, no
perspective). Drawn at 2x and reduced for smooth lines.

Requires Pillow. Labels use the committed M PLUS Rounded 1c subset; the
check/cross marks are drawn as shapes, not glyphs.
"""

from math import asin, cos, radians, sin, sqrt
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets/blog-source/2026-12-loomis/l7-drafts"
FONT_DIR = ROOT / "assets/fonts/m-plus-rounded-1c"

W, H = 2000, 1250  # final size (16:10), per diagram-specs §4
SS = 2  # supersampling factor
R = 340  # ball radius in final pixels

# Colors (diagram-specs §1.3)
GRAY = (140, 140, 140)
INK = (43, 43, 43)
CRIMSON = (200, 30, 60)
GREEN = (46, 125, 50)
FILL = (237, 237, 237)
DIVIDER = (225, 225, 225)
WHITE = (255, 255, 255)

# Stroke widths at 2,000 px (heavier than §1.3 v2 so lines survive the
# 321 px phone display; proposed as the new §1.3 values)
W_CONSTRUCT = 4
W_CONTOUR = 6
W_CONCEPT = 9

# Book geometry in units of R (diagram-specs §1.6)
HAIRLINE, BROW, EYE, NOSE, MOUTH, CHIN = 2 / 3, 0.0, -1 / 6, -2 / 3, -0.9, -4 / 3
SIDE_X = sqrt(1 - (2 / 3) ** 2)  # 0.745: side-plane circle of radius 2/3 R
SIDE_R = 2 / 3
TURN = radians(40)  # three-quarter view: head turned 40 deg to viewer's left

# Face-plane depth (z) used for points dropped below the ball: brow at the
# sphere's front (z = 1), chin at z = 0.75 (profile chin at x = -0.75 R, §1.6)
def face_z(y: float) -> float:
    return 1.0 + (0.75 - 1.0) * (y / CHIN)


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / "MPlusRounded1c-Bold.subset.ttf"), size * SS)


def check_coverage(texts: list[str]) -> None:
    covered = set((FONT_DIR / "coverage.txt").read_text(encoding="utf-8"))
    missing = sorted({c for t in texts for c in t if c != " " and c not in covered})
    if missing:
        raise SystemExit(f"Font subset is missing: {''.join(missing)}")


class Panel:
    """Maps head units (R = 1, y up) to supersampled pixels."""

    def __init__(self, draw: ImageDraw.ImageDraw, cx: float, cy: float):
        self.d, self.cx, self.cy = draw, cx, cy

    def p(self, x: float, y: float) -> tuple[float, float]:
        return ((self.cx + x * R) * SS, (self.cy - y * R) * SS)

    def line(self, pts, color, width, closed=False):
        xy = [self.p(x, y) for x, y in pts]
        if closed:
            xy.append(xy[0])
        self.d.line(xy, fill=color, width=width * SS, joint="curve")
        for x, y in (xy[0], xy[-1]):  # round caps
            r = width * SS / 2
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=color)

    def ellipse(self, cx, cy, ax, ay, color, width, fill=None, n=180):
        pts = [(cx + ax * cos(2 * 3.14159265 * i / n), cy + ay * sin(2 * 3.14159265 * i / n)) for i in range(n)]
        if fill:
            self.d.polygon([self.p(x, y) for x, y in pts], fill=fill)
        self.line(pts, color, width, closed=True)

    def arc(self, a0, a1, color, width, n=160):
        """Ball outline from angle a0 to a1 (degrees, counter-clockwise from +x)."""
        pts = [(cos(radians(a0 + (a1 - a0) * i / n)), sin(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        self.line(pts, color, width)


def smooth(points, n=24):
    """Catmull-Rom spline through the points (head units)."""
    pts = [points[0], *points, points[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(
                0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t
                       + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3)
                for j in range(2)))
    out.append(points[-1])
    return out


def turn(x: float, y: float, z: float) -> tuple[float, float]:
    """Rotate a head-space point by TURN (face to the viewer's left), project."""
    return (x * cos(TURN) - z * sin(TURN), y)


def mark(draw, x, y, ok: bool):
    """Check (green) or cross (crimson) in a filled circle, final px coords."""
    r = 46 * SS
    x, y = x * SS, y * SS
    draw.ellipse([x - r, y - r, x + r, y + r], fill=GREEN if ok else CRIMSON)
    w = 11 * SS
    if ok:
        pts = [(x - 0.45 * r, y + 0.02 * r), (x - 0.1 * r, y + 0.37 * r), (x + 0.48 * r, y - 0.33 * r)]
    else:
        s = 0.38 * r
        draw.line([(x - s, y - s), (x + s, y + s)], fill=WHITE, width=w)
        pts = [(x - s, y + s), (x + s, y - s)]
    draw.line(pts, fill=WHITE, width=w, joint="curve")


def header(draw, panel_x0, ok: bool, title: str, sub: list[str], labeled: bool):
    mx = panel_x0 + 90
    mark(draw, mx, 105, ok)
    if not labeled:
        return
    draw.text(((mx + 72) * SS, 105 * SS), title, font=font(84), fill=GREEN if ok else CRIMSON, anchor="lm")
    for i, line in enumerate(sub):
        draw.text(((panel_x0 + 500) * SS, (1080 + i * 82) * SS), line, font=font(68), fill=INK, anchor="mm")


# ---------------------------------------------------------------- L7a

def three_quarter_head(pn: Panel, correct: bool):
    # Ball (construction)
    pn.ellipse(0, 0, 1, 1, GRAY, W_CONSTRUCT)
    # Near side plane: circle radius 2/3 at x = SIDE_X, seen at 40 deg
    pcx, _ = turn(SIDE_X, 0, 0)
    pn.ellipse(pcx, 0, SIDE_R * sin(TURN), SIDE_R, GRAY, W_CONSTRUCT, fill=FILL)
    # Brow and nose lines (straight at eye level)
    pn.line([(-1.0, BROW), (0.97, BROW)], GRAY, W_CONSTRUCT)
    pn.line([(-0.92, NOSE), (0.55, NOSE)], GRAY, W_CONSTRUCT)

    # Head contour: skull arc, far cheek, chin, near jaw
    pn.arc(180, -25, INK, W_CONTOUR)
    far = [turn(-SIDE_X, 0, 0.667), turn(-0.667, -0.6, 0.6), turn(-0.45, -1.15, 0.66),
           turn(-0.15, CHIN, 0.72), turn(0.2, CHIN, 0.7),
           turn(0.55, -1.0, 0.0), turn(SIDE_X, -1 / 3, 0.05)]
    pn.line(smooth(far), INK, W_CONTOUR)
    # Ear: front edge on the side plane's middle line, back 1/3 R, brow to nose
    ex0, _ = turn(SIDE_X, 0, 0)
    ex1, _ = turn(SIDE_X, 0, -1 / 3)
    ear = [(ex0, -0.02), (ex0 + 0.6 * (ex1 - ex0), 0.02), (ex1, -0.12), (ex1, -0.45),
           (ex0 + 0.5 * (ex1 - ex0), -0.64), (ex0, -0.6)]
    pn.line(smooth(ear), INK, W_CONTOUR)

    if correct:
        # Center line: the face meridian on the ball, then the face plane
        top = [(-sin(TURN) * cos(radians(a)), sin(radians(a))) for a in range(90, -1, -2)]
        center = top + [turn(0, y, face_z(y)) for y in (-0.4, -0.8, CHIN)]
        feat_x = lambda y: turn(0, y, face_z(y))[0]  # noqa: E731
        k = cos(TURN)  # horizontal foreshortening of feature widths
        eyes = [turn(s * 1 / 3, EYE, 0.9)[0] for s in (+1, -1)]
    else:
        center = [(0, 1), (0, CHIN)]
        feat_x = lambda y: 0.0  # noqa: E731
        k = 1.0
        eyes = [1 / 3, -1 / 3]
    pn.line(center, CRIMSON, W_CONCEPT)
    # Simple feature marks (gray), placed on whichever center line is drawn
    for ex in eyes:
        pn.line([(ex - 0.12 * k, EYE), (ex + 0.12 * k, EYE)], GRAY, W_CONTOUR)
    for y, half in ((NOSE, 0.13), (MOUTH, 0.17)):
        x = feat_x(y)
        pn.line([(x - half * k, y), (x + half * k, y)], GRAY, W_CONTOUR)


# ---------------------------------------------------------------- L7b

def front_head(pn: Panel, correct: bool):
    chin = CHIN if correct else -1.0
    mouth = MOUTH if correct else NOSE + (chin - NOSE) / 3
    corner = -1.0 if correct else -0.82

    pn.ellipse(0, 0, 1, 1, GRAY, W_CONSTRUCT)
    for s in (+1, -1):
        pn.ellipse(s * SIDE_X, 0, 0.05, SIDE_R, GRAY, W_CONSTRUCT, fill=FILL)
    for y in (HAIRLINE, BROW, NOSE):
        pn.line([(-1.0, y), (1.0, y)], GRAY, W_CONSTRUCT)
    pn.line([(-0.6, chin), (0.6, chin)], GRAY, W_CONSTRUCT)
    pn.line([(0, 1), (0, chin)], GRAY, W_CONSTRUCT)

    # Skull: ball arc between the tops of the side planes, then the sliced sides
    a = asin(SIDE_R) * 180 / 3.14159265
    pn.arc(a, 180 - a, INK, W_CONTOUR)
    for s in (+1, -1):
        pn.line([(s * SIDE_X, SIDE_R), (s * SIDE_X, -1 / 3)], INK, W_CONTOUR)
        ear = [(s * 0.76, -0.02), (s * 0.9, 0.0), (s * 0.95, -0.2), (s * 0.9, -0.5), (s * 0.8, -0.66), (s * 0.76, -0.62)]
        pn.line(smooth(ear), INK, W_CONTOUR)
    # Jaw (the concept, crimson)
    jaw = [(SIDE_X, -1 / 3), (0.66, -0.75 if correct else -0.62), (0.55, corner),
           (0.2, chin), (-0.2, chin), (-0.55, corner), (-0.66, -0.75 if correct else -0.62), (-SIDE_X, -1 / 3)]
    pn.line(smooth(jaw, 20), CRIMSON, W_CONCEPT)
    # Feature marks
    for s in (+1, -1):
        pn.line([(s / 3 - 0.12, EYE), (s / 3 + 0.12, EYE)], GRAY, W_CONTOUR)
    pn.line([(-0.13, NOSE), (0.13, NOSE)], GRAY, W_CONTOUR)
    pn.line([(-0.17, mouth), (0.17, mouth)], GRAY, W_CONTOUR)
    # Thirds brackets on the left: forehead, nose, jaw (jaw in crimson)
    bx = -1.17
    for (y0, y1), color in (((HAIRLINE, BROW), GRAY), ((BROW, NOSE), GRAY), ((NOSE, chin), CRIMSON)):
        pn.line([(bx + 0.06, y0 - 0.02), (bx, y0 - 0.02), (bx, y1 + 0.02), (bx + 0.06, y1 + 0.02)],
                color, W_CONTOUR)


# ---------------------------------------------------------------- build

def build(name: str, drawer, panels, labeled: bool):
    img = Image.new("RGB", (W * SS, H * SS), WHITE)
    d = ImageDraw.Draw(img)
    d.line([(W // 2 * SS, 60 * SS), (W // 2 * SS, (H - 60) * SS)], fill=DIVIDER, width=3 * SS)
    for i, (ok, title, sub, cx_off) in enumerate(panels):
        x0 = i * W // 2
        header(d, x0, ok, title, sub, labeled)
        drawer(Panel(d, x0 + 500 + cx_off, 560), correct=ok)
    out = img.resize((W, H), Image.LANCZOS)
    suffix = "" if labeled else "-unlabeled"
    path = OUT_DIR / f"{name}{suffix}.png"
    out.save(path, "PNG", optimize=True)
    print(f"{path.relative_to(ROOT)} {out.width}x{out.height}")


def main() -> None:
    a = [(False, "Mistake", ["Straight", "center line"], 30),
         (True, "Fix", ["Center line follows", "the ball"], 30)]
    b = [(False, "Mistake", ["Chin on", "the ball"], 60),
         (True, "Fix", ["Chin below", "the ball"], 60)]
    check_coverage([t for p in a + b for t in [p[1], *p[2]]])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for labeled in (True, False):
        build("loomis-method-mistake-straight-center-line", three_quarter_head, a, labeled)
        build("loomis-method-mistake-chin-on-the-ball", front_head, b, labeled)


if __name__ == "__main__":
    main()
