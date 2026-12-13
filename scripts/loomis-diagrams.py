"""Build the Loomis-method diagram CANDIDATES (L1-L7) from one 3D head model.

    python3 scripts/loomis-diagrams.py            # all diagrams
    python3 scripts/loomis-diagrams.py L3 L7a     # some
    python3 scripts/loomis-diagrams.py --lang ja  # Japanese labels (loomis-shiki-*.png)

Output (candidates, NOT published, pending the drawing review):
    assets/blog-source/2026-12-loomis/candidates/<name>.png and <name>-unlabeled.png
With --lang ja: the same drawings with Japanese labels (LABELS_JA), named
loomis-shiki-*.png; no unlabeled copies (they would equal the English ones).
The geometry is shared, so the English files must still match frozen.sha256.

Method: every line is computed from the construction geometry in
docs/editorial/loomis-method/diagram-specs.md §1.6 (from Andrew Loomis,
Drawing the Head and Hands, 1956, Plates 1-3 and 18; accuracy-review.md).
One head model in "head space" (R = 1; x to the viewer's right in front
view, y up, z toward the viewer) is rotated (tilt, then turn) and projected
orthographically (eye level, no perspective). The outline is the convex hull
of the projected cranium (sphere minus the two side slices) and jaw; the
profile face line is drawn explicitly. No image-generation model, photo,
tracing or existing diagram is used. Drawn at 2x and reduced.

Requires Pillow. Labels use the committed M PLUS Rounded 1c subset;
check/cross marks and arrows are drawn as shapes.
"""

import sys
from math import asin, atan2, ceil, cos, pi, radians, sin, sqrt
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets/blog-source/2026-12-loomis/candidates"
FONT_DIR = ROOT / "assets/fonts/m-plus-rounded-1c"
WORDMARK = ROOT / "public/images/sketch-steps-wordmark.png"
SS = 2

GRAY = (140, 140, 140)
LIGHT = (181, 181, 181)
INK = (43, 43, 43)
CRIMSON = (200, 30, 60)
GREEN = (46, 125, 50)
FILL = (237, 237, 237)
DIVIDER = (225, 225, 225)
WHITE = (255, 255, 255)

# ------------------------------------------------------------------ geometry
# Book (spec §1.6): unit u = 2/3 R; brow = equator; hairline, nose, chin one
# unit apart. Side-plane circle: radius 2/3 (convention), at x = +-S.
HAIRLINE, BROW, EYE, NOSE, MOUTH, CHIN = 2 / 3, 0.0, -1 / 6, -2 / 3, -0.9, -4 / 3
S = sqrt(1 - (2 / 3) ** 2)  # 0.745
TILT = 20  # L5 tilt in degrees (spec §1.6)
SIDE_R = 2 / 3
CAP_RATIO = 0.73  # cap height / font size of M PLUS Rounded 1c Bold (measured)

# Label language. Japanese labels keep the English font size: kanji are about 1.2x the
# Latin cap height (measured), which keeps dense characters such as 線 and 頭 legible
# when the diagram is scaled down on a phone.
LANG = "en"
LABELS_JA = {
    "Cranium ball": "頭蓋の球",
    "Side plane": "側面",
    "Front": "正面",
    "Three-quarter": "斜め",
    "Profile": "横顔",
    "Ear": "耳",
    "Hairline": "髪の生え際",
    "Brow line": "眉の線",
    "Nose line": "鼻の線",
    "Chin line": "あごの線",
    "Jaw line": "あごの輪郭",
    "Tilted up": "上を向いた頭",
    "Tilted down": "下を向いた頭",
    "Lines arch": "線は山なりに曲がる",
    "Lines sag": "線は下にたわむ",
    "The Loomis Method: Head Construction": "ルーミス式：頭のアタリ",
    "Mistake": "失敗例",
    "Fix": "修正例",
}
# Two-line captions under the mistake diagrams, (mistake, fix), per language.
MISTAKE_WORDS = {
    "L7a": {"en": (("Straight", "center line"), ("Curved", "center line")),
            "ja": (("中心線が", "まっすぐ"), ("中心線を", "球に沿って曲げる"))},
    "L7b": {"en": (("Chin on", "the ball"), ("Chin below", "the ball")),
            "ja": (("あご先が", "球の下端にある"), ("あご先は", "球より下に"))},
}


def tr(s: str) -> str:
    return LABELS_JA.get(s, s) if LANG == "ja" else s


def face_z(y: float, chin: float = CHIN) -> float:
    """Depth of the face plane below the brow: z = 1 at the brow, 0.75 at the chin."""
    return 1.0 + (0.75 - 1.0) * (y / chin)


class View:
    def __init__(self, turn_deg=0.0, tilt_deg=0.0):
        self.t, self.p = radians(turn_deg), radians(tilt_deg)

    def rot(self, x, y, z):
        """Tilt (chin up = +) about x, then turn (face to viewer's left = +) about y."""
        y1 = y * cos(self.p) + z * sin(self.p)
        z1 = -y * sin(self.p) + z * cos(self.p)
        x2 = x * cos(self.t) - z1 * sin(self.t)
        z2 = x * sin(self.t) + z1 * cos(self.t)
        return x2, y1, z2

    def facing(self, nx, ny, nz):
        return self.rot(nx, ny, nz)[2]


class Head:
    """The construction model. `chin`/`corner` let L7b draw the mistake."""

    def __init__(self, chin=CHIN, corner=-1.0):
        self.chin, self.corner = chin, corner

    def jaw(self, s):
        c, k = self.chin, self.corner
        if c == CHIN:
            # Ramus down the side-plane edge, a rounded corner at about -1.0 R (by eye, Q3), then the
            # lower border of the jaw rising gently to the chin. Shape points are by eye between the
            # book's levels; only the start (in front of the ear) and the chin height are book rules.
            pts = [(s * S, -1 / 3, 0.12), (s * 0.735, -0.62, 0.06), (s * 0.70, -0.88, 0.0),
                   (s * 0.66, k, 0.02), (s * 0.56, -1.08, 0.18), (s * 0.42, -1.18, 0.40),
                   (s * 0.28, -1.27, 0.58), (s * 0.2, c, 0.7)]
            return spline3(pts, 8)
        else:  # L7b mistake: chin on the ball
            pts = [(s * S, -1 / 3, 0.12), (s * 0.70, -0.6, 0.06), (s * 0.55, k, 0.0), (s * 0.2, c, 0.7)]
        return spline3(pts, 16)

    def face_edge(self, s):
        """Outer edge of the face below the side plane: cheekbone, cheek, jaw, chin (by eye).

        Used for the far contour of a turned head instead of the convex hull, which drew it as one
        straight line (the "helmet" look). Above the cheekbone the contour is the side-plane edge."""
        pts = [(s * 0.70, -0.30, 0.66), (s * 0.72, -0.44, 0.60), (s * 0.66, -0.74, 0.48),
               (s * 0.56, -1.08, 0.50), (s * 0.2, self.chin, 0.7)]
        return spline3(pts, 10)

    def chin_flat(self):
        return [(0.2, self.chin, 0.7), (0.0, self.chin, 0.75), (-0.2, self.chin, 0.7)]

    def cloud(self, turned=False):
        """Points whose projected convex hull is the head outline (not profile).

        For a turned head the front of the ball below the brow is left out: there the face, not the
        ball, makes the contour (see face_edge)."""
        pts = []
        for i in range(0, 73):
            th = 2 * pi * i / 72
            for j in range(1, 36):
                ph = pi * j / 36
                x, y, z = sin(ph) * cos(th), cos(ph), sin(ph) * sin(th)
                if abs(x) <= S + 1e-9 and not (turned and y < 0 and z > 0.3):
                    pts.append((x, y, z))
        for s in (1, -1):
            pts += [(s * S, SIDE_R * sin(a), SIDE_R * cos(a)) for a in frange(0, 2 * pi, 72)]
            pts += self.jaw(s)
            if not turned:
                pts.append((s * 0.667, -0.6, 0.6))  # cheek, face-plane edge
                pts.append((s * 0.34, self.chin * 0.86, 0.66))  # lower cheek (inside the front jaw)
        pts += self.chin_flat()
        return pts


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def spline3(points, n=12):
    """Catmull-Rom through 2D or 3D points."""
    pts = [points[0], *points, points[-1]]
    out = []
    d = len(points[0])
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(
                0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                       + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in range(d)))
    out.append(points[-1])
    return out


def hull(points):
    pts = sorted(set((round(x, 5), round(y, 5)) for x, y in points))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


# Lines on the model (head space)
def ring_sphere(y):
    """Latitude circle on the sphere, with chords across the side planes."""
    r = sqrt(max(0.0, 1 - y * y))
    out = []
    for a in frange(0, 2 * pi, 240):
        x, z = r * cos(a), r * sin(a)
        if abs(x) <= S:
            out.append((x, y, z))
        else:
            h = sqrt(max(0.0, SIDE_R ** 2 - y * y))
            out.append((S if x > 0 else -S, y, max(-h, min(h, z))))
    return out


def ring_face(y, half_w, zf):
    """Guideline across the lower face: the front half-ellipse only (the back is inside the jaw and neck)."""
    return [(half_w * cos(a), y, zf * sin(a)) for a in frange(0, pi, 120)]


def center_line(chin=CHIN):
    top = [(0.0, sin(a), cos(a)) for a in frange(0, pi, 90)]  # brow, over the top, to the back
    face = [(0.0, y, face_z(y, chin)) for y in frange(0, chin, 20)]
    return list(reversed(face)) + top


def side_circle(s):
    return [(s * S, SIDE_R * sin(a), SIDE_R * cos(a)) for a in frange(0, 2 * pi, 120)]


def ear(s):
    pts = [(0.0, -0.03), (-0.12, 0.02), (-0.27, -0.04), (-0.33, -0.25), (-0.28, -0.5), (-0.16, -0.66), (-0.02, -0.6)]
    return [(s * (S + 0.04 + 0.5 * -z), y, z) for z, y in spline3(pts, 10)]


PROFILE_FACE = [  # (y, z) on the center plane, hairline to chin; by eye within the book's levels
    (2 / 3, 0.745), (0.35, 0.937), (0.1, 0.995), (0.0, 1.01), (-0.11, 0.975), (-0.2, 0.995),
    (-0.55, 1.16), (-0.63, 1.03), (-2 / 3, 0.96), (-0.79, 0.97), (-0.86, 0.95), (-0.9, 0.92),
    (-0.95, 0.94), (-1.02, 0.92), (-1.1, 0.86), (-1.22, 0.87), (-1.3, 0.8), (-4 / 3, 0.7),
]


# ------------------------------------------------------------------ drawing
class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new("RGB", (w * SS, h * SS), WHITE)
        self.d = ImageDraw.Draw(self.img)
        self.k = w / 2000  # stroke scale

    def sw(self, base):
        return max(1, round(base * self.k * SS))

    def poly(self, xy, color, base, closed=False):
        if closed:
            xy = list(xy) + [xy[0]]
        if len(xy) < 2:
            return
        w = self.sw(base)
        self.d.line(xy, fill=color, width=w, joint="curve")
        r = w / 2
        for x, y in (xy[0], xy[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=color)

    def dashed(self, xy, color, base, on=12, off=8):
        dense = [xy[0]]
        for a, b in zip(xy, xy[1:]):  # subdivide, so long straight segments are dashed too
            seg = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
            n = max(1, int(seg / (2 * SS))) if seg > 100 * SS else 1  # curves keep their vertices
            dense += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(1, n + 1)]
        xy = dense
        on, off = on * self.k * SS, off * self.k * SS
        acc, draw_on, seg = 0.0, True, [xy[0]]
        for a, b in zip(xy, xy[1:]):
            dist = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
            acc += dist
            seg.append(b)
            if acc >= (on if draw_on else off):
                if draw_on:
                    self.poly(seg, color, base)
                draw_on, acc, seg = not draw_on, 0.0, [b]
        if draw_on and len(seg) > 1:
            self.poly(seg, color, base)

    def font(self, size):
        return ImageFont.truetype(str(FONT_DIR / "MPlusRounded1c-Bold.subset.ttf"), round(size * SS))

    def min_font(self):
        """Smallest label size meeting the spec: cap height >= 3.2 % of the width."""
        return ceil(0.032 * self.w / CAP_RATIO)

    def text(self, xy, s, size, color=INK, anchor="mm"):
        self.d.text((xy[0] * SS, xy[1] * SS), tr(s), font=self.font(size), fill=color, anchor=anchor)

    def text_width(self, s, size):
        b = self.font(size).getbbox(s)
        return (b[2] - b[0]) / SS

    def save(self, name):
        out = self.img.resize((self.w, self.h), Image.LANCZOS)
        path = OUT_DIR / f"{name}.png"
        out.save(path, "PNG", optimize=True)
        return path


class Panel:
    """A head drawn on a canvas at (cx, cy) with ball radius r (final px)."""

    def __init__(self, cv: Canvas, cx, cy, r, view: View, head: Head = None):
        self.cv, self.cx, self.cy, self.r, self.v = cv, cx, cy, r, view
        self.head = head or Head()
        self.skull_end = None  # profile: where the skull outline stops (screen units); default above the neck

    def px(self, x, y):
        return ((self.cx + x * self.r) * SS, (self.cy - y * self.r) * SS)

    def pt(self, p3):
        """Final-pixel position of a head-space point (for labels)."""
        x, y, _ = self.v.rot(*p3)
        return (self.cx + x * self.r, self.cy - y * self.r)

    def runs(self, pts3, visible_only=True, eps=0.015):
        """Split a 3D polyline into visible runs (z > eps) in pixel space."""
        out, cur = [], []
        for p in pts3:
            x, y, z = self.v.rot(*p)
            if z > eps or not visible_only:
                cur.append(self.px(x, y))
            elif cur:
                out.append(cur)
                cur = []
        if cur:
            out.append(cur)
        return out

    def line3(self, pts3, color, base, visible_only=True):
        for run in self.runs(pts3, visible_only):
            self.cv.poly(run, color, base)

    def flat(self, pts2, color, base, closed=False):
        self.cv.poly([self.px(x, y) for x, y in pts2], color, base, closed)

    # --- elements
    def ball(self, color=GRAY, base=4):
        self.flat([(cos(a), sin(a)) for a in frange(0, 2 * pi, 240)], color, base, closed=True)

    def side_plane(self, s, color=GRAY, base=4, fill=FILL, hidden_dashed=False):
        nz = self.v.facing(s, 0, 0)
        pts = [self.v.rot(*p) for p in side_circle(s)]
        if abs(nz) < 0.08:  # edge-on: drawn as a narrow oval (convention, spec §1.6)
            cx, cy = self.v.rot(s * S, 0, 0)[:2]
            pts2 = [(cx + 0.05 * cos(a), cy + SIDE_R * sin(a)) for a in frange(0, 2 * pi, 120)]
        else:
            pts2 = [(x, y) for x, y, _ in pts]
        xy = [self.px(x, y) for x, y in pts2]
        if nz >= -0.08:
            if fill:
                self.cv.d.polygon(xy, fill=fill)
            self.cv.poly(xy, color, base, closed=True)
        elif hidden_dashed:
            self.cv.dashed(xy + [xy[0]], LIGHT, 4)

    def turned(self):
        return 0.05 < abs(self.v.t) < radians(89) and self.head.chin == CHIN

    def near(self):
        return 1 if self.v.t > 0 else -1

    def outline(self, color=INK, base=6):
        self.flat(self.outline_pts(), color, base, closed=True)

    def outline_pts(self):
        h = self.head
        if not self.turned():
            return hull([self.v.rot(*p)[:2] for p in h.cloud()])
        # Turned head: convex hull, with the far face edge spliced in so its concave parts (under
        # the cheekbone) are kept.
        def key(q):
            return (round(q[0], 5), round(q[1], 5))
        edge = [self.v.rot(*p)[:2] for p in h.face_edge(-self.near())]
        tag = {key(q): None for q in (self.v.rot(*p)[:2] for p in h.cloud(turned=True))}
        tag.update({key(q): i for i, q in enumerate(edge)})
        hp = hull(list(tag))
        idx = [tag.get(q) for q in hp]
        k0 = next(i for i, t in enumerate(idx) if t is None)
        hp, idx = hp[k0:] + hp[:k0], idx[k0:] + idx[:k0]
        out, i = [], 0
        while i < len(hp):
            if idx[i] is None:
                out.append(hp[i])
                i += 1
                continue
            j = i
            while j + 1 < len(hp) and idx[j + 1] is not None:
                j += 1
            a, b = idx[i], idx[j]
            out += edge[a:b + 1] if a <= b else list(reversed(edge[b:a + 1]))
            i = j + 1
        return out

    def nose(self, color=INK, base=5):
        """Turned head: the nose as a simple wedge, ridge from the profile line (PROFILE_FACE)."""
        ridge = [(0.0, y, z) for y, z in PROFILE_FACE if -0.67 <= y <= -0.1]
        self.line3(spline3(ridge, 6), color, base, visible_only=False)
        n = self.near()
        wing = [(0.0, -2 / 3, 0.96), (n * 0.08, -0.69, 0.95), (n * 0.14, -0.65, 0.91), (n * 0.12, -0.56, 0.93)]
        self.line3(spline3(wing, 6), color, base, visible_only=False)

    def jaw_lines(self, color=INK, base=6):
        for s in (1, -1):
            nz = self.v.facing(s, 0, 0)
            if nz > -0.05:
                self.line3(self.head.jaw(s), color, base, visible_only=False)
        self.line3(self.head.chin_flat(), color, base, visible_only=False)

    def ears(self, color=INK, base=6):
        for s in (1, -1):
            if self.v.facing(s, 0, 0) > -0.05:
                self.line3(ear(s), color, base, visible_only=False)

    def ring(self, y, color, base):
        """Sphere ring; its chord across a side plane is drawn only while that plane faces the viewer."""
        chunk = []
        for p in ring_sphere(y):
            hidden = abs(p[0]) >= S - 1e-9 and self.v.facing(1 if p[0] > 0 else -1, 0, 0) < 0.05
            if hidden:
                if chunk:
                    self.line3(chunk, color, base)
                chunk = []
            else:
                chunk.append(p)
        if chunk:
            self.line3(chunk, color, base)

    def guide(self, which, color=GRAY, base=4):
        h = self.head
        if which == "hairline":
            self.ring(HAIRLINE, color, base)
        elif which == "brow":
            self.ring(BROW, color, base)
        elif which == "nose":
            self.line3(ring_face(NOSE, S, face_z(NOSE, h.chin)), color, base)
        elif which == "chin":
            self.line3(ring_face(h.chin, 0.55, 0.75), color, base)

    def center(self, color=GRAY, base=4):
        self.line3(center_line(self.head.chin), color, base)

    def features(self, color=GRAY, base=6):
        for s in (1, -1):
            a = [(s * (1 / 3 + d), EYE, sqrt(max(0, 1 - (1 / 3 + d) ** 2 - EYE ** 2))) for d in (-0.12, 0.12)]
            self.line3(a, color, base)
        for y, hw in ((NOSE, 0.13), (MOUTH if self.head.chin == CHIN else NOSE + (self.head.chin - NOSE) / 3, 0.17)):
            if y == NOSE and self.turned():
                self.nose()
                continue
            z = face_z(y, self.head.chin)
            self.line3([(-hw, y, z - 0.02), (0, y, z), (hw, y, z - 0.02)], color, base)

    def profile_pts(self):
        """Profile: closed head shape (skull arc, jaw, face line), for hiding the neck behind it."""
        face = [self.v.rot(*(0.0, y, z))[:2] for y, z in spline3(PROFILE_FACE, 8)]
        a0 = atan2(face[0][1], face[0][0])
        x1, y1 = self.skull_end or self.v.rot(0.0, -0.88, -0.47)[:2]
        skull = [(cos(a), sin(a)) for a in frange(a0, atan2(y1, x1), 160)]
        jaw = [self.v.rot(*p)[:2] for p in self.head.jaw(1)]
        return skull + jaw + list(reversed(face))

    def hide_behind_head(self):
        """Fill the head's shape white, so a neck drawn before it shows only below the head."""
        pts = self.profile_pts() if self.v.t >= radians(89) else self.outline_pts()
        self.cv.d.polygon([self.px(x, y) for x, y in pts], fill=WHITE)

    def profile_contour(self, color=INK, base=6):
        """Profile only: skull arc, face line and the under-jaw line."""
        face = [(0.0, y, z) for y, z in PROFILE_FACE]
        x0, y0, _ = self.v.rot(*face[0])
        a0 = atan2(y0, x0)
        x1, y1 = self.skull_end or self.v.rot(0.0, -0.88, -0.47)[:2]  # back of the skull, above the neck
        skull = [(cos(a), sin(a)) for a in frange(a0, atan2(y1, x1), 160)]
        self.flat(skull, color, base)
        self.line3(spline3(face, 8), color, base, visible_only=False)


# Neck reference (L5 only). Book basis, Plate 7 ("Action of the head on the neck"): the head turns
# on a pivot at the top of the spine, "well inside the roundness of the neck and deep under the
# skull", "a little back of the center line of the neck"; the neck itself stays put. Sizes below are
# by eye from that plate, not measurements from the book.
PIVOT = (0.0, -0.70, -0.15)  # under the ear, at about the nose line (by eye, Plate 7)
NECK_CENTER_Z = -0.05        # the pivot lies a little behind the neck's center line
NECK_A, NECK_B = 0.50, 0.47  # half-width, half-depth (by eye)
NECK_LEAN = radians(15)      # the column leans forward: lower down it sits farther back (by eye)


def neck_silhouette(p: "Panel", tilt_deg, y_top=-0.45, y_bottom=-2.05):
    """Two contour lines of a fixed neck column under a head tilted about PIVOT.

    The head model rotates about the ball's center; rotating about PIVOT instead differs only by a
    shift d = R(PIVOT) - PIVOT, so the fixed neck is drawn shifted by d."""
    t = radians(tilt_deg)
    _, py, pz = PIVOT
    d_y = (py * cos(t) + pz * sin(t)) - py
    d_z = (-py * sin(t) + pz * cos(t)) - pz
    level = View(p.v.t * 180 / pi, 0)
    left, right = [], []
    for y in frange(y_top, y_bottom, 40):
        cz = NECK_CENTER_Z - max(0.0, py - y) * sin(NECK_LEAN)
        ring = [level.rot(NECK_A * cos(a), y + d_y, cz + NECK_B * sin(a) + d_z)[:2] for a in frange(0, 2 * pi, 90)]
        left.append(min(ring))
        right.append(max(ring))
    return left, right


def label(cv: Canvas, text, text_xy, target=None, size=None, color=INK, anchor="mm"):
    size = size or cv.min_font()
    cv.text(text_xy, text, size, color, anchor)
    if target:
        # The leader starts at the side of the text that faces the target, never through the letters.
        if anchor == "lm":
            sx, sy = text_xy[0] - 16, text_xy[1]
        elif anchor == "rm":
            sx, sy = text_xy[0] + 16, text_xy[1]
        else:
            sx = text_xy[0]
            sy = text_xy[1] + (-0.62 if target[1] < text_xy[1] else 0.62) * size
        cv.poly([(sx * SS, sy * SS), (target[0] * SS, target[1] * SS)], INK, 2)
        r = 7 * cv.k * SS
        cv.d.ellipse([target[0] * SS - r, target[1] * SS - r, target[0] * SS + r, target[1] * SS + r], fill=INK)


def mark(cv, x, y, ok):
    r = 46 * SS
    x, y = x * SS, y * SS
    cv.d.ellipse([x - r, y - r, x + r, y + r], fill=GREEN if ok else CRIMSON)
    w = 11 * SS
    if ok:
        pts = [(x - 0.45 * r, y + 0.02 * r), (x - 0.1 * r, y + 0.37 * r), (x + 0.48 * r, y - 0.33 * r)]
    else:
        s = 0.38 * r
        cv.d.line([(x - s, y - s), (x + s, y + s)], fill=WHITE, width=w)
        pts = [(x - s, y + s), (x + s, y - s)]
    cv.d.line(pts, fill=WHITE, width=w, joint="curve")


def arrow(cv, x0, y0, x1, y1, color=GRAY, base=4):
    cv.poly([(x0 * SS, y0 * SS), (x1 * SS, y1 * SS)], color, base)
    ang = atan2(y1 - y0, x1 - x0)
    L = 26
    for da in (2.6, -2.6):
        cv.poly([(x1 * SS, y1 * SS), ((x1 + L * cos(ang + da)) * SS, (y1 + L * sin(ang + da)) * SS)], color, base)


def curved_arrow(cv, cx, cy, rad, a0, a1, color=GRAY, base=4):
    pts = [((cx + rad * cos(radians(a))) * SS, (cy - rad * sin(radians(a))) * SS) for a in frange(a0, a1, 30)]
    cv.poly(pts, color, base)
    xe, ye = cx + rad * cos(radians(a1)), cy - rad * sin(radians(a1))
    tang = radians(a1 + (90 if a1 > a0 else -90))
    dx, dy = cos(tang), -sin(tang)
    ang = atan2(dy, dx)
    for da in (2.6, -2.6):
        cv.poly([(xe * SS, ye * SS), ((xe + 24 * cos(ang + da)) * SS, (ye + 24 * sin(ang + da)) * SS)], color, base)


def check_coverage(texts):
    covered = set((FONT_DIR / "coverage.txt").read_text(encoding="utf-8"))
    missing = sorted({c for t in texts for c in t if c != " " and c not in covered})
    if missing:
        raise SystemExit(f"Font subset is missing: {''.join(missing)}")


# ------------------------------------------------------------------ diagrams
def full_head(p: Panel, concept=None, features=True, guides=("hairline", "brow", "nose", "chin"), center=True):
    """Standard head: construction gray, outline/jaw/ears ink, one concept crimson."""
    p.ball()
    for s in (1, -1):
        p.side_plane(s, color=CRIMSON if concept == "side" else GRAY, base=9 if concept == "side" else 4)
    for g in guides:
        p.guide(g, CRIMSON if concept == "guides" else GRAY, 9 if concept == "guides" else 4)
    if center:
        p.center(CRIMSON if concept == "center" else GRAY, 9 if concept == "center" else 4)
    if p.v.t >= radians(89):
        p.profile_contour()
    else:
        p.outline()
    p.jaw_lines(CRIMSON if concept == "jaw" else INK, 9 if concept == "jaw" else 6)
    p.ears()
    if features:
        p.features()


def L1(labeled):
    cv = Canvas(2000, 1250)
    a = Panel(cv, 500, 600, 360, View(0))
    a.flat([(cos(t), sin(t)) for t in frange(0, 2 * pi, 240)], INK, 6, closed=True)
    b = Panel(cv, 1450, 600, 360, View(40))
    b.flat([(cos(t), sin(t)) for t in frange(0, 2 * pi, 240)], INK, 6, closed=True)
    b.side_plane(-1, hidden_dashed=True)
    b.guide("brow")
    b.side_plane(1, color=CRIMSON, base=9)
    arrow(cv, 900, 600, 1040, 600)
    if labeled:
        f = cv.min_font()
        label(cv, "Cranium ball", (500, 1100), size=f)
        label(cv, "Side plane", (1450, 1100), target=b.pt((S, -0.35, 0.0)), size=f)
    return cv


def L2(labeled):
    cv = Canvas(2400, 1300)
    r = 300
    views = [(400, View(0)), (1150, View(40)), (1870, View(90))]
    panels = []
    for cx, v in views:
        p = Panel(cv, cx, 540, r, v)
        p.ball()
        for s in (1, -1):
            p.side_plane(s, color=CRIMSON, base=9)
        p.guide("brow")
        p.guide("nose")
        p.center()
        if v.t >= radians(89):
            p.profile_contour()
            p.flat([(0, 1), (0, -1)], GRAY, 4)  # ear line
        else:
            p.outline()
        p.jaw_lines()
        if v.t > 0:
            p.ears()
        if p.turned():
            p.nose()
        panels.append(p)
    if labeled:
        f = cv.min_font()
        for (cx, _), t in zip(views, ("Front", "Three-quarter", "Profile")):
            label(cv, t, (cx, 1160), size=f)
        pr = panels[2]
        label(cv, "Side plane", (1900, 120), target=pr.pt((S, 0.45, -0.35)), size=f)
        label(cv, "Ear", (2215, 930), target=pr.pt((S + 0.2, -0.5, -0.3)), size=f, anchor="lm")
    return cv


def L3(labeled):
    cv = Canvas(1600, 2000)
    r = 470
    p = Panel(cv, 930, 920, r, View(0))
    p.ball()
    for s in (1, -1):
        p.side_plane(s)
    p.center()
    p.outline()
    p.jaw_lines()
    p.features()
    f = cv.min_font()
    x_left, x_right = 470, 1400
    for name, y in (("Hairline", HAIRLINE), ("Brow line", BROW), ("Nose line", NOSE), ("Chin line", CHIN)):
        yy = p.cy - y * r
        cv.poly([(x_left * SS, yy * SS), (x_right * SS, yy * SS)], CRIMSON, 9)
        if labeled:
            label(cv, name, (x_left - 24, yy), size=f, anchor="rm")
    bx = 1440
    for y0, y1 in ((HAIRLINE, BROW), (BROW, NOSE), (NOSE, CHIN)):
        a, b = p.cy - y0 * r + 10, p.cy - y1 * r - 10
        cv.poly([((bx - 16) * SS, a * SS), (bx * SS, a * SS), (bx * SS, b * SS), ((bx - 16) * SS, b * SS)], INK, 5)
        if labeled:
            label(cv, "1/3", (bx + 22, (a + b) / 2), size=f, anchor="lm")
    return cv


def L4(labeled):
    cv = Canvas(2000, 1250)
    a = Panel(cv, 520, 520, 320, View(0))
    full_head(a, concept="jaw")
    b = Panel(cv, 1500, 520, 320, View(90))
    full_head(b, concept="jaw", features=False)
    if labeled:
        f = cv.min_font()
        # Japanese "あごの輪郭" is wider than "Jaw line": move it in from the left edge.
        xj, xc = (280, 770) if LANG == "ja" else (190, 700)
        label(cv, "Jaw line", (xj, 1130), target=a.pt((-0.62, -0.9, 0.0)), size=f, anchor="mm")
        label(cv, "Chin line", (xc, 1130), target=a.pt((0.0, CHIN, 0.75)), size=f, anchor="mm")
        label(cv, "Jaw line", (1330, 1130), target=b.pt((0.4, -1.12, 0.35)), size=f, anchor="mm")
        label(cv, "Ear", (1880, 1130), target=b.pt((S + 0.2, -0.5, -0.3)), size=f, anchor="mm")
    return cv


L5_NECK = True


def L5(labeled):
    """Tilted up and tilted down, 2 x 2: three-quarter view on top, side view below, same model.

    The neck stays still and the head turns on it (Plate 7), so the tilt reads at a glance. In the
    side view the brow and nose lines are straight and visibly tilted against a dashed level line."""
    cv = Canvas(2000, 2300)
    f = cv.min_font()
    for i, (tilt, title, note) in enumerate(((TILT, "Tilted up", "Lines arch"), (-TILT, "Tilted down", "Lines sag"))):
        cx = 500 + i * 1000
        for cy, r, turn in ((640, 270, 20), (1560, 230, 90)):
            p = Panel(cv, cx - (40 if turn == 90 else 0), cy, r, View(turn, tilt))
            if L5_NECK:
                left, right = neck_silhouette(p, tilt)
                if turn == 90:  # the skull's outline runs into the back of the neck (no gap)
                    p.skull_end = next(q for q in right if q[0] ** 2 + q[1] ** 2 >= 1.0)
                p.flat(left, INK, 6)
                p.flat(right, INK, 6)
                p.hide_behind_head()
            if turn == 90:
                cv.dashed([((cx - 440) * SS, cy * SS), ((cx + 440) * SS, cy * SS)], GRAY, 4, on=24, off=16)  # level
            full_head(p, concept="guides", features=turn != 90, guides=("brow", "nose"))
        if labeled:
            label(cv, title, (cx, 100), size=f)
            label(cv, note, (cx, 2200), size=f)
    cv.poly([(1000 * SS, 60 * SS), (1000 * SS, (cv.h - 60) * SS)], DIVIDER, 3)
    return cv


def L6(labeled):
    cv = Canvas(2400, 1500)
    r = 255
    cy = 690
    x_lines = 560  # guide lines run from here to the right margin; their labels sit to the left
    for y in (HAIRLINE, BROW, NOSE, CHIN):
        yy = cy - y * r
        cv.poly([(x_lines * SS, yy * SS), ((cv.w - 60) * SS, yy * SS)], (226, 226, 226), 3)
    views = [(840, View(0)), (1460, View(40)), (2080, View(90))]
    panels = []
    for cx, v in views:
        p = Panel(cv, cx, cy, r, v)
        full_head(p, concept="side", features=v.t < radians(89))
        panels.append(p)
    if labeled:
        f = cv.min_font()
        cv.text((cv.w / 2, 100), "The Loomis Method: Head Construction", round(f * 1.15))
        for (cx, _), t in zip(views, ("Front", "Three-quarter", "Profile")):
            label(cv, t, (cx, 1200), size=f)
        for name, y in (("Hairline", HAIRLINE), ("Brow line", BROW), ("Nose line", NOSE), ("Chin line", CHIN)):
            label(cv, name, (x_lines - 24, cy - y * r), size=f, anchor="rm")
        tq = panels[1]
        label(cv, "Side plane", (1700, 290), target=tq.pt((S, 0.3, -0.2)), size=f)
        mark_img = Image.open(WORDMARK).convert("RGBA")
        h = 64
        if mark_img.height >= h:
            mk = mark_img.resize((round(mark_img.width * h / mark_img.height) * SS, h * SS), Image.LANCZOS)
            cv.img.paste(mk, ((cv.w - 80) * SS - mk.width, (cv.h - 70) * SS - mk.height), mk)
    return cv


def L6hero(labeled):
    """L6 variation for the article's lead image and social preview: the same three views, larger,
    only the view names. 2400 x 1260 is 1.905:1, so a 1200 x 630 card is a plain scale-down."""
    cv = Canvas(2400, 1260)
    r, cy = 300, 545
    for y in (HAIRLINE, BROW, NOSE, CHIN):
        yy = cy - y * r
        cv.poly([(70 * SS, yy * SS), ((cv.w - 70) * SS, yy * SS)], (226, 226, 226), 3)
    views = [(470, View(0)), (1185, View(40)), (1935, View(90))]
    for cx, v in views:
        full_head(Panel(cv, cx, cy, r, v), concept="side", features=v.t < radians(89))
    if labeled:
        f = cv.min_font()
        for (cx, _), t in zip(views, ("Front", "Three-quarter", "Profile")):
            label(cv, t, (cx, 1120), size=f)
    mark_img = Image.open(WORDMARK).convert("RGBA")
    h = 60
    mk = mark_img.resize((round(mark_img.width * h / mark_img.height) * SS, h * SS), Image.LANCZOS)
    cv.img.paste(mk, ((cv.w - 70) * SS - mk.width, (cv.h - 50) * SS - mk.height), mk)
    return cv


def L7a(labeled):
    cv = Canvas(2000, 1250)
    for i, ok in enumerate((False, True)):
        x0 = i * 1000
        p = Panel(cv, x0 + 520, 540, 320, View(40))
        p.ball()
        p.side_plane(1)
        p.guide("brow")
        p.guide("nose")
        p.outline()
        p.jaw_lines()
        p.ears()
        if ok:
            p.center(CRIMSON, 9)
            p.features()
        else:
            p.flat([(0, 1), (0, CHIN)], CRIMSON, 9)
            for s in (1, -1):  # features centered on the straight line, unforeshortened
                p.flat([(s / 3 - 0.12, EYE), (s / 3 + 0.12, EYE)], GRAY, 6)
            p.flat([(-0.13, NOSE), (0.13, NOSE)], GRAY, 6)
            p.flat([(-0.17, MOUTH), (0.17, MOUTH)], GRAY, 6)
        mark(cv, x0 + 90, 105, ok)
        if labeled:
            f = cv.min_font()
            cv.text((x0 + 90 + 72, 105), "Fix" if ok else "Mistake", round(f * 1.1), GREEN if ok else CRIMSON, "lm")
            words = MISTAKE_WORDS["L7a"][LANG][1 if ok else 0]
            for j, w in enumerate(words):
                cv.text((x0 + 500, 1062 + j * 100), w, f)
    cv.poly([(1000 * SS, 60 * SS), (1000 * SS, (cv.h - 60) * SS)], DIVIDER, 3)
    return cv


def L7b(labeled):
    cv = Canvas(2000, 1250)
    for i, ok in enumerate((False, True)):
        x0 = i * 1000
        head = Head() if ok else Head(chin=-1.0, corner=-0.82)
        p = Panel(cv, x0 + 560, 520, 310, View(0), head)
        p.ball()
        for s in (1, -1):
            p.side_plane(s)
        for g in ("hairline", "brow", "nose"):
            p.flat([(-1.0, {"hairline": HAIRLINE, "brow": BROW, "nose": NOSE}[g]),
                    (1.0, {"hairline": HAIRLINE, "brow": BROW, "nose": NOSE}[g])], GRAY, 4)
        p.flat([(-0.6, head.chin), (0.6, head.chin)], GRAY, 4)
        p.center()
        p.outline()
        p.jaw_lines(CRIMSON, 9)
        p.ears()
        p.features()
        bx = -1.2
        for (y0, y1), col in (((HAIRLINE, BROW), INK), ((BROW, NOSE), INK), ((NOSE, head.chin), CRIMSON)):
            p.flat([(bx + 0.06, y0 - 0.02), (bx, y0 - 0.02), (bx, y1 + 0.02), (bx + 0.06, y1 + 0.02)], col, 6)
        mark(cv, x0 + 90, 105, ok)
        if labeled:
            f = cv.min_font()
            cv.text((x0 + 90 + 72, 105), "Fix" if ok else "Mistake", round(f * 1.1), GREEN if ok else CRIMSON, "lm")
            words = MISTAKE_WORDS["L7b"][LANG][1 if ok else 0]
            for j, w in enumerate(words):
                cv.text((x0 + 500, 1062 + j * 100), w, f)
    cv.poly([(1000 * SS, 60 * SS), (1000 * SS, (cv.h - 60) * SS)], DIVIDER, 3)
    return cv


DIAGRAMS = {
    "L1": ("loomis-method-cranium-ball-and-side-plane", L1),
    "L2": ("loomis-method-side-plane-front-three-quarter-profile", L2),
    "L3": ("loomis-method-front-view-guidelines-facial-thirds", L3),
    "L4": ("loomis-method-jaw-construction-front-and-profile", L4),
    "L5": ("loomis-method-head-tilted-up-and-down", L5),
    "L6": ("loomis-method-head-construction-front-three-quarter-profile", L6),
    "L6hero": ("loomis-method-head-construction-hero", L6hero),
    "L7a": ("loomis-method-mistake-straight-center-line", L7a),
    "L7b": ("loomis-method-mistake-chin-on-the-ball", L7b),
}

LABEL_TEXTS = [
    "Cranium ball", "Side plane", "Front", "Three-quarter", "Profile", "Ear", "Hairline", "Brow line",
    "Nose line", "Chin line", "1/3", "Jaw line", "Tilted up", "Tilted down", "Lines arch", "Lines sag",
    "The Loomis Method: Head Construction", "Mistake", "Fix", "Straight", "Curved", "center line",
    "Chin below", "Chin on", "the ball",
]


def main(argv):
    global LANG
    if "--lang" in argv:
        i = argv.index("--lang")
        LANG = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
        if LANG not in ("en", "ja"):
            raise SystemExit("--lang must be en or ja")
    missing = [t for t in LABEL_TEXTS if t not in LABELS_JA and not t.isascii()] if LANG == "ja" else []
    texts = [tr(t) for t in LABEL_TEXTS] + [w for pair in MISTAKE_WORDS.values() for side in pair[LANG] for w in side]
    check_coverage(texts + missing)
    if LANG == "ja":
        untranslated = [t for t in LABEL_TEXTS if t not in LABELS_JA and t != "1/3"
                        and t not in {w for pair in MISTAKE_WORDS.values() for side in pair["en"] for w in side}]
        if untranslated:
            raise SystemExit(f"No Japanese label for: {untranslated}")
    prefix = "loomis-method" if LANG == "en" else "loomis-shiki"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    keys = argv or list(DIAGRAMS)
    for key in keys:
        name, fn = DIAGRAMS[key]
        name = name.replace("loomis-method", prefix, 1)
        for labeled in (True, False) if LANG == "en" else (True,):
            cv = fn(labeled)
            path = cv.save(name if labeled else f"{name}-unlabeled")
            print(f"{key} {path.relative_to(ROOT)} {cv.w}x{cv.h}")
            if key == "L6hero" and labeled:
                # Social card candidate (owner, 2026-12-01: the minimally labeled hero). A plain
                # scale-down: 2400 x 1260 and 1200 x 630 have the same 1.905:1 ratio.
                og = Image.open(path).resize((1200, 630), Image.LANCZOS)
                og_path = OUT_DIR / f"{prefix}-og.png"
                og.save(og_path, "PNG", optimize=True)
                print(f"og {og_path.relative_to(ROOT)} 1200x630")


if __name__ == "__main__":
    main(sys.argv[1:])
