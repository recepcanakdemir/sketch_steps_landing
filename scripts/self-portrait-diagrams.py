"""Build the diagrams for "How to Draw a Self Portrait From a Photo".

    python3 scripts/self-portrait-diagrams.py          # all diagrams + overview + social card
    python3 scripts/self-portrait-diagrams.py SP2 SP5  # some

Output: public/blog/how-to-draw-a-self-portrait/<name>.png

SUPERSEDED 2026-12-18: the published images are now the owner's v2 illustrations.
Running this script would overwrite them; change OUT_DIR first.

Method: every head is one 3D portrait bust (scripts/portrait_head.py), ray-marched and drawn
as lines and flat tones. The bust is built on the landmarks of the Loomis construction in
scripts/loomis-diagrams.py (imported, not changed): the ball is the unit sphere, brow line
y = 0, eye line -1/6, bottom of the nose -2/3, chin -4/3; the ears run from the brow line to
the nose line; the eye line is halfway between the top of the skull and the chin; the face is
about five eye-widths across at the eyes; the nose wings sit below the inner eye corners and the
mouth corners below the pupils. The ball, side plane and guidelines drawn over the bust use the
Loomis script's own functions with the same projection, so they line up.

Computed, not drawn by eye: outlines and overlaps, hidden lines, the form shadow (from the
surface normals) and the cast shadows (by tracing rays toward the light), and the two
perspective comparisons (a pinhole camera at the stated distance and height, both heads scaled
to the same height). Head scale for the distances: ball radius R = 8.5 cm (assumption, about
half the width of an adult head); arm's length = camera about 35 cm from the face (d = 5 R from
the ball's center); "about 5 feet" = about 1.5 m (d = 19 R).

These are diagrams of a computed model, not drawings of a real person and not pencil renderings.
The Loomis script's own outputs are frozen; this script only imports its functions.
Requires Pillow and numpy.
"""

import importlib.util
import sys
from math import cos, radians, sin
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("loomis", ROOT / "scripts/loomis-diagrams.py")
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
sys.path.insert(0, str(ROOT / "scripts"))
import portrait_head as PH  # noqa: E402

OUT_DIR = ROOT / "public/blog/how-to-draw-a-self-portrait"
SS = L.SS
GRAY, LIGHT, INK, CRIMSON, GREEN, FILL, DIVIDER, WHITE = (
    L.GRAY, L.LIGHT, L.INK, L.CRIMSON, L.GREEN, L.FILL, L.DIVIDER, L.WHITE)
SHADOW = (212, 212, 212)
CAST = (172, 172, 172)
BROW_TONE = (72, 72, 72)
IRIS = (128, 128, 128)
PUPIL_TONE = (40, 40, 40)
ORANGE = (215, 150, 20)

Canvas, Panel, View = L.Canvas, L.Panel, L.View
BROW, EYE, NOSE, MOUTH, CHIN, S = L.BROW, L.EYE, L.NOSE, L.MOUTH, L.CHIN, L.S
frange, label, mark, arrow = L.frange, L.label, L.mark, L.arrow

SKULL_TOP = 1.02   # top of the cranium in the bust (under the hair)
CHIN_BOTTOM = -1.34
EYE_IN, EYE_OUT, PUPIL, NOSE_W, MOUTH_W = 0.16, 0.44, 0.30, 0.167, 0.29  # measured on the bust


# ------------------------------------------------------------------ the bust
def gaze(cam: PH.Cam):
    """Head-space direction from between the eyes toward the camera (the eyes look at it)."""
    mid = np.array([0.0, EYE, 0.765])
    if cam.d is None:
        tgt = cam.view_to_scene(np.array([[0.0], [0.0], [50.0]]))
    else:
        tgt = cam.view_to_scene(np.array([[0.0], [0.0], [float(cam.d)]]))
    g = cam.scene_to_head(tgt)[:, 0] - mid
    return g / np.linalg.norm(g)


def weight(p: Panel, base):
    """Line weight that follows the head's size on the page (Loomis weights are for r ~ 380)."""
    return base * (p.r / 380) ** 0.5 / p.cv.k * 1.0


def render(p: Panel, cam, *, shade=False, hair=True, body=True, squash=None, box=None, res=0.5):
    sc = PH.Scene(cam, hair=hair, body=body, squash=squash)
    if box is None:
        box = (p.cx - 2.4 * p.r, p.cy - 1.4 * p.r, p.cx + 2.4 * p.r, p.cy + 3.2 * p.r)
    R = PH.Render(p, sc, box, shade=shade, res=res)
    R.fill(WHITE, R.hit)
    if shade:
        R.fill(SHADOW, R.shade == 1, clean=25)
        R.fill(CAST, R.shade == 2, clean=25)
    return R


def features(R, color=INK, strands=True, eyes=True, scale=1.0, brows=True):
    p = R.p
    w = lambda b: weight(p, b) * scale
    g = gaze(R.cam)
    if brows:
        R.decal(BROW_TONE if color == INK else LIGHT,
                lambda hp, ids: (ids == PH.SKIN) & (PH.brow_region(hp, 1) | PH.brow_region(hp, -1)))
    if eyes:
        if color == INK:
            R.decal(IRIS, lambda hp, ids: PH.iris_region(hp, ids, g))
            R.decal(PUPIL_TONE, lambda hp, ids: PH.iris_region(hp, ids, g, 0.42))
        for s in (1, -1):
            up, lo, cr, ir = PH.eye_curves(s, g)
            R.curve(up, color, w(5))
            R.curve(lo, color, w(2.5))
            R.curve(cr, GRAY if color == INK else LIGHT, w(2.5))
            R.curve(ir, color, w(2.5))
    for s in (1, -1):
        R.curve(PH.nostril(s), color, w(3))
        R.curve(PH.alar_groove(s), color, w(3))
        for c in PH.ear_curves(s):
            R.curve(c, color, w(3))
    R.curve(PH.mouth_curve(), color, w(5), tol=0.07)
    R.curve(PH.upper_lip_top(), color, w(2.5), tol=0.05)
    R.curve(PH.lower_lip_bottom(), color, w(2.5), tol=0.05)
    if strands:
        for st in PH.hair_strands():
            R.curve(st, GRAY if color == INK else LIGHT, w(2.2), tol=0.03)


def bust(p, cam, *, ink=INK, feat=None, strands=True, shade=False, **kw):
    R = render(p, cam, shade=shade, **kw)
    R.draw_edges(ink, weight(p, 6))
    features(R, feat or ink, strands=strands)
    return R


def surface_line(R, which, color, base, tol=0.03):
    """A guideline on the face: 'center' (forehead to chin, over the nose and lips), 'brow', 'nose'."""
    if which == "center":
        y = np.linspace(0.62, -1.33, 120)
        pts = PH.project_front(np.zeros_like(y), y)
    else:
        yy = {"brow": BROW + 0.01, "nose": NOSE - 0.005, "eye": EYE}[which]
        x = np.linspace(-0.80, 0.80, 160)
        pts = PH.project_front(x, np.full_like(x, yy))
    R.curve(pts, color, base, tol=tol)


def two_line(cv, x, y0, words, f, color=INK):
    for j, w in enumerate(words):
        cv.text((x, y0 + j * round(f * 1.15)), w, f, color)


def wordmark(cv, h, right, bottom):
    m = Image.open(L.WORDMARK).convert("RGBA")
    if m.height < h:
        raise SystemExit("Wordmark would be upscaled")
    mk = m.resize((round(m.width * h / m.height) * SS, h * SS), Image.LANCZOS)
    cv.img.paste(mk, (right * SS - mk.width, bottom * SS - mk.height), mk)


def verdict(cv, x0, ok, f, words, y=1110):
    mark(cv, x0 + 90, 105, ok)
    cv.text((x0 + 90 + 72, 105), "Fix" if ok else "Mistake", round(f * 1.1), GREEN if ok else CRIMSON, "lm")
    two_line(cv, x0 + 500, y, words, f)


def divider(cv):
    cv.poly([(1000 * SS, 60 * SS), (1000 * SS, (cv.h - 60) * SS)], DIVIDER, 3)


def vbracket(cv, x, a, b, color, base=6, tick=22):
    cv.poly([((x + tick) * SS, a * SS), (x * SS, a * SS), (x * SS, b * SS), ((x + tick) * SS, b * SS)], color, base)


# ------------------------------------------------------------------ diagrams
def SP_photo_setup():
    """Top-down plan: you in front of a plain wall, window light from one side and a little in front,
    the camera at eye height at least 5 feet away."""
    cv = Canvas(2000, 1400)
    f = cv.min_font()
    hx, hy, hr = 1000, 470, 105
    cv.poly([(620 * SS, 190 * SS), (1380 * SS, 190 * SS)], INK, 10)
    for x in range(650, 1380, 55):
        cv.poly([(x * SS, 190 * SS), ((x - 28) * SS, 158 * SS)], GRAY, 3)
    cv.text((1000, 95), "Plain wall", f)
    cv.d.ellipse([(hx - hr) * SS, (hy - hr) * SS, (hx + hr) * SS, (hy + hr) * SS], fill=WHITE, outline=INK, width=cv.sw(6))
    cv.poly([((hx - 24) * SS, (hy + hr - 4) * SS), (hx * SS, (hy + hr + 32) * SS), ((hx + 24) * SS, (hy + hr - 4) * SS)], INK, 6)
    for s in (1, -1):
        cv.d.ellipse([(hx + s * hr - 13) * SS, (hy - 24) * SS, (hx + s * hr + 13) * SS, (hy + 24) * SS], fill=WHITE, outline=INK, width=cv.sw(5))
    label(cv, "You", (hx + 280, hy), target=(hx + hr + 16, hy), size=f, anchor="lm")
    cy = 1150
    cv.d.rounded_rectangle([(hx - 90) * SS, (cy - 45) * SS, (hx + 90) * SS, (cy + 45) * SS], 14 * SS, outline=INK, width=cv.sw(6))
    cv.d.rounded_rectangle([(hx - 34) * SS, (cy - 72) * SS, (hx + 34) * SS, (cy - 45) * SS], 6 * SS, outline=INK, width=cv.sw(6))
    cv.text((hx, cy + 140), "Camera at eye height", f)
    x = hx + 250
    y0, y1 = hy + hr + 50, cy - 90
    for yy in (y0, y1):
        cv.poly([((x - 22) * SS, yy * SS), ((x + 22) * SS, yy * SS)], CRIMSON, 6)
    cv.poly([(x * SS, y0 * SS), (x * SS, y1 * SS)], CRIMSON, 6)
    two_line(cv, x + 230, (y0 + y1) / 2 - f * 0.55, ("At least", "5 feet"), f, CRIMSON)
    wx, wy = 330, 760  # window, square to the light, about 45 degrees from the camera axis
    ang = radians(-45)
    dx, dy = cos(ang), sin(ang)  # direction toward the head (right and up on the page)
    qx, qy = -dy, dx
    cv.poly([((wx - qx * 170) * SS, (wy - qy * 170) * SS), ((wx + qx * 170) * SS, (wy + qy * 170) * SS)], INK, 14)
    for k in (-1, 0, 1):
        sx, sy = wx + qx * k * 100 + dx * 50, wy + qy * k * 100 + dy * 50
        arrow(cv, sx, sy, sx + dx * 300, sy + dy * 300, ORANGE, 7)
    cv.text((wx - 20, wy + 260), "Window light", f)
    return cv


def SP_camera_distance():
    """Arm's length vs about 5 feet away (zoomed in), same head height: a computed perspective."""
    cv = Canvas(2000, 1300)
    f = cv.min_font()
    for i, (d, ok) in enumerate(((5.0, False), (19.0, True))):
        x0 = i * 1000
        p = Panel(cv, x0 + 500, 560, 285, View(0))
        bust(p, PH.Cam(0, 0, d=d), box=(x0 + 60, 150, x0 + 940, 560 + 1.75 * 285))
        verdict(cv, x0, ok, f, ("About 5 feet away,", "zoomed in") if ok else ("Arm's-length", "selfie"))
    divider(cv)
    return cv


def SP_camera_height():
    """A camera below eye level (computed: lower, closer, looking up) vs a camera at eye level."""
    cv = Canvas(2000, 1300)
    f = cv.min_font()
    for i, ok in enumerate((False, True)):
        x0 = i * 1000
        cam = PH.Cam(25, 0, d=19) if ok else PH.Cam(25, 0, elev=24, d=6)
        cy, r = (560, 285) if ok else (610, 262)
        p = Panel(cv, x0 + 500, cy, r, View(25))
        R = bust(p, cam, box=(x0 + 60, 150, x0 + 940, 560 + 1.75 * 285))
        surface_line(R, "brow", CRIMSON, weight(p, 7))
        surface_line(R, "nose", CRIMSON, weight(p, 7))
        verdict(cv, x0, ok, f, ("Camera at", "eye level") if ok else ("Camera below", "eye level"))
    divider(cv)
    return cv


def SP_find_the_angle():
    """1) center line and brow line show the turn and tilt; 2) the ball fits the skull inside the hair."""
    cv = Canvas(2000, 1300)
    f = cv.min_font()
    view, cam = View(30, 6), PH.Cam(30, 6)
    a = Panel(cv, 500, 590, 290, view)
    R = bust(a, cam, box=(40, 120, 960, 590 + 1.7 * 290))
    surface_line(R, "center", CRIMSON, weight(a, 7))
    surface_line(R, "brow", CRIMSON, weight(a, 7))
    b = Panel(cv, 1500, 590, 290, view)
    bust(b, cam, ink=LIGHT, feat=LIGHT, strands=False, box=(1040, 120, 1960, 590 + 1.7 * 290))
    b.ball(CRIMSON, 8)
    b.side_plane(1, color=CRIMSON, base=8, fill=None)
    label(cv, "Center line", (300, 1200), target=a.pt((0.0, -1.05, 0.83)), size=f)
    label(cv, "Brow line", (760, 115), target=a.pt((0.55, BROW + 0.01, 0.72)), size=f)
    label(cv, "Ball", (1230, 115), target=(b.cx + b.r * cos(radians(125)), b.cy - b.r * sin(radians(125))), size=f)
    label(cv, "Side plane", (1700, 1200), target=b.pt((S, -0.35, 0.05)), size=f)
    divider(cv)
    return cv


def SP_proportions():
    """Front view: eyes halfway between skull top and chin, five eye-widths, nose below the inner
    corners, mouth below the pupils, ears from the brow line to the nose line."""
    cv = Canvas(1600, 2000)
    f = cv.min_font()
    r = 410
    p = Panel(cv, 850, 840, r, View(0))
    R = bust(p, PH.Cam(0), box=(150, 200, 1550, 840 + 1.6 * r))
    X = lambda x: p.cx + x * r
    Y = lambda y: p.cy - y * r
    # the top of the skull, under the hair
    cv.dashed([p.px(0.775 * cos(t), 0.03 + 0.99 * sin(t)) for t in frange(radians(35), radians(145), 60)], GRAY, 4)
    bx = X(-1.0) - 110
    for (y0, y1) in ((SKULL_TOP, EYE), (EYE, CHIN_BOTTOM)):
        a, b = Y(y0) + 8, Y(y1) - 8
        vbracket(cv, bx, a, b, CRIMSON)
        cv.text((bx - 30, (a + b) / 2), "1/2", f, CRIMSON, "rm")
    cv.poly([((bx - 10) * SS, Y(EYE) * SS), (X(0.98) * SS, Y(EYE) * SS)], CRIMSON, 3)
    ticks = [-0.74, -0.44, -0.16, 0.16, 0.44, 0.74]  # five eye-widths on the eye line
    for t in ticks:
        cv.poly([(X(t) * SS, (Y(EYE) - 22) * SS), (X(t) * SS, (Y(EYE) + 22) * SS)], CRIMSON, 6)
    for k in range(5):
        cv.text(((X(ticks[k]) + X(ticks[k + 1])) / 2, Y(EYE - 0.15)), str(k + 1), round(f * 0.7), CRIMSON)
    for s in (1, -1):
        cv.dashed([(X(s * EYE_IN) * SS, Y(EYE - 0.06) * SS), (X(s * EYE_IN) * SS, Y(NOSE + 0.02) * SS)], CRIMSON, 3)
        cv.dashed([(X(s * PUPIL) * SS, Y(EYE - 0.10) * SS), (X(s * PUPIL) * SS, Y(MOUTH + 0.02) * SS)], CRIMSON, 3)
    for y in (BROW, NOSE):
        cv.dashed([(X(0.62) * SS, Y(y) * SS), (X(1.10) * SS, Y(y) * SS)], CRIMSON, 3)
    label(cv, "Ear", (X(1.12) + 20, Y((BROW + NOSE) / 2)), size=f, anchor="lm")
    label(cv, "Nose", (X(-1.15), Y(-1.78)), target=(X(-NOSE_W) - 4, Y(NOSE + 0.01)), size=f)
    label(cv, "Mouth", (X(1.15), Y(-1.78)), target=(X(MOUTH_W) + 4, Y(MOUTH - 0.005)), size=f)
    return cv


def SP_block_in():
    """Three-quarter bust with the hair mass, neck and shoulder line blocked in over the construction."""
    cv = Canvas(1600, 2000)
    f = cv.min_font()
    view, cam = View(30, 4), PH.Cam(30, 4)
    p = Panel(cv, 790, 700, 370, view)
    R = render(p, cam, box=(0, 120, 1600, 1760))
    p.ball(LIGHT, 4)
    p.side_plane(1, color=LIGHT, base=4, fill=None)
    p.center(LIGHT, 4)
    p.guide("brow", LIGHT, 4)
    p.guide("nose", LIGHT, 4)
    R.draw_edges(GRAY, weight(p, 4), near_in=[PH.SKIN, PH.EYEBALL])
    features(R, GRAY, strands=False, scale=0.8)
    R.draw_edges(CRIMSON, weight(p, 8), near_in=[PH.HAIR, PH.NECK, PH.SHIRT])
    label(cv, "Hair mass", (330, 110), target=p.pt((-0.30, 1.02, 0.45)), size=f)
    label(cv, "Neck", (1360, 1250), target=p.pt((0.45, -1.75, -0.25)), size=f)
    label(cv, "Shoulder line", (600, 1900), target=p.pt((-1.45, -2.30, -0.3)), size=f)
    return cv


def SP_shadow_shapes():
    """Light from the viewer's left: two values (light and shadow) and the darker cast shadows."""
    cv = Canvas(1600, 2000)
    f = cv.min_font()
    view, cam = View(30, 4), PH.Cam(30, 4)
    p = Panel(cv, 820, 720, 370, view)
    bust(p, cam, shade=True, box=(0, 120, 1600, 1760))
    arrow(cv, 110, 300, 330, 520, ORANGE, 8)
    cv.text((180, 210), "Light", f)
    label(cv, "Shadow", (1390, 330), target=p.pt((0.58, -0.62, 0.50)), size=f)
    label(cv, "Cast shadow", (560, 1900), target=p.pt((0.15, -1.62, 0.35)), size=f)
    return cv


def SP_mistake_eyes_high():
    cv = Canvas(2000, 1300)
    f = cv.min_font()
    for i, ok in enumerate((False, True)):
        x0 = i * 1000
        r = 270
        p = Panel(cv, x0 + 560, 610 if ok else 520, r, View(0))
        sq = None if ok else (0.05, 0.62)
        R = render(p, PH.Cam(0), squash=sq, box=(x0 + 160, 100, x0 + 960, 1040))
        R.draw_edges(INK, weight(p, 6))
        features(R, INK, strands=False)
        top = SKULL_TOP if ok else 0.05 + (SKULL_TOP - 0.05) * 0.62
        bx = p.cx - 1.3 * p.r
        col = INK if ok else CRIMSON
        for y0, y1 in ((top, EYE), (EYE, CHIN_BOTTOM)):
            vbracket(cv, bx, p.cy - y0 * p.r + 6, p.cy - y1 * p.r - 6, col)
        cv.poly([((bx - 10) * SS, (p.cy - EYE * p.r) * SS), ((p.cx + 1.1 * p.r) * SS, (p.cy - EYE * p.r) * SS)], GRAY, 3)
        verdict(cv, x0, ok, f, ("Eyes halfway", "down the head") if ok else ("Eyes too high,", "skull too small"))
    divider(cv)
    return cv


def SP_hero():
    """One head, three stages: build the head, place the features, map the shadows."""
    cv = Canvas(2400, 1260)
    fs = 70
    view, cam = View(30, 4), PH.Cam(30, 4)
    r, cy = 232, 450
    xs = (420, 1200, 1980)
    box = lambda x: (x - 388, 60, x + 388, cy + 2.38 * r)
    a = Panel(cv, xs[0], cy, r, view)
    Ra = render(a, cam, box=box(xs[0]))
    Ra.draw_edges(LIGHT, weight(a, 5))
    a.ball(CRIMSON, 8)
    a.side_plane(1, color=CRIMSON, base=8, fill=None)
    a.center(CRIMSON, 6)
    a.guide("brow", CRIMSON, 6)
    a.guide("nose", CRIMSON, 4)
    b = Panel(cv, xs[1], cy, r, view)
    Rb = render(b, cam, box=box(xs[1]))
    b.ball(LIGHT, 4)
    b.center(LIGHT, 4)
    b.guide("brow", LIGHT, 4)
    b.guide("nose", LIGHT, 4)
    Rb.draw_edges(INK, weight(b, 6))
    features(Rb, INK)
    c = Panel(cv, xs[2], cy, r, view)
    bust(c, cam, shade=True, box=box(xs[2]))
    for x, t in zip(xs, ("1. Build the head", "2. Place the features", "3. Map the shadows")):
        cv.text((x, 1170), t, fs)
    wordmark(cv, 54, cv.w - 60, 80)
    return cv


DIAGRAMS = {
    "SP1": ("self-portrait-photo-setup-window-light-camera-distance", SP_photo_setup),
    "SP2": ("self-portrait-mistake-arms-length-selfie-distortion", SP_camera_distance),
    "SP3": ("self-portrait-mistake-camera-below-eye-level", SP_camera_height),
    "SP4": ("self-portrait-find-head-angle-center-line-brow-line", SP_find_the_angle),
    "SP5": ("self-portrait-face-proportions-check-front-view", SP_proportions),
    "SP6": ("self-portrait-block-in-hair-neck-shoulders", SP_block_in),
    "SP7": ("self-portrait-shadow-shapes-light-and-shadow", SP_shadow_shapes),
    "SP8": ("self-portrait-mistake-eyes-too-high", SP_mistake_eyes_high),
    "hero": ("how-to-draw-a-self-portrait-from-a-photo-hero", SP_hero),
}


OVERVIEW = [
    ("SP1", "Light from one side"),
    ("SP2", "Stand back, zoom in"),
    ("SP4", "Find the angle"),
    ("SP5", "Check the proportions"),
    ("SP6", "Block in hair and neck"),
    ("SP7", "Map the shadows"),
]


def overview():
    """Six numbered panels (2 x 3) from the labeled diagrams, scaled down only, as the Loomis overview."""
    from PIL import ImageFont
    W, H, MARGIN, GAP, PAD, TITLE_H, CAP_H, FOOT_H = 2400, 3000, 64, 40, 20, 190, 104, 110
    cw = (W - 2 * MARGIN - GAP) // 2
    ch = (H - TITLE_H - FOOT_H - 3 * CAP_H - 2 * GAP - MARGIN) // 3
    font = lambda n: ImageFont.truetype(str(L.FONT_DIR / "MPlusRounded1c-Bold.subset.ttf"), n)
    sheet = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(sheet)
    d.text((W // 2, MARGIN + (TITLE_H - MARGIN) // 2), "Self Portrait From a Photo", font=font(96), fill=INK, anchor="mm")
    for i, (key, cap) in enumerate(OVERVIEW):
        row, col = divmod(i, 2)
        x = MARGIN + col * (cw + GAP)
        y = TITLE_H + row * (ch + CAP_H + GAP)
        panel = Image.open(OUT_DIR / f"{DIAGRAMS[key][0]}.png").convert("RGB")
        sc = min((cw - 2 * PAD) / panel.width, (ch - 2 * PAD) / panel.height)
        if sc >= 1:
            raise SystemExit(f"{key} would be upscaled")
        panel = panel.resize((round(panel.width * sc), round(panel.height * sc)), Image.LANCZOS)
        sheet.paste(panel, (x + (cw - panel.width) // 2, y + (ch - panel.height) // 2))
        d.rounded_rectangle([x, y, x + cw, y + ch + CAP_H], 24, outline=(225, 225, 225), width=3)
        cy, r = y + ch + CAP_H // 2 - 4, 34
        d.ellipse([x + 32, cy - r, x + 32 + 2 * r, cy + r], fill=CRIMSON)
        d.text((x + 32 + r, cy), str(i + 1), font=font(44), fill=WHITE, anchor="mm")
        d.text((x + 32 + 2 * r + 24, cy), cap, font=font(58), fill=INK, anchor="lm")
    m = Image.open(L.WORDMARK).convert("RGBA")
    m = m.resize((round(m.width * 60 / m.height), 60), Image.LANCZOS)
    sheet.paste(m, ((W - m.width) // 2, H - FOOT_H + (FOOT_H - 60) // 2 - 10), m)
    path = OUT_DIR / "how-to-draw-a-self-portrait-from-a-photo-overview.png"
    sheet.save(path, "PNG", optimize=True)
    print(f"overview {path.relative_to(ROOT)} {W}x{H}")


def save(cv, name):
    out = cv.img.resize((cv.w, cv.h), Image.LANCZOS)
    path = OUT_DIR / f"{name}.png"
    out.save(path, "PNG", optimize=True)
    return path, out


def main(argv):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    keys = [k for k in argv if k != "overview"] if argv else list(DIAGRAMS)
    for key in keys:
        name, fn = DIAGRAMS[key]
        path, img = save(fn(), name)
        print(f"{key} {path.relative_to(ROOT)} {img.width}x{img.height}")
        if key == "hero":
            img.resize((1200, 630), Image.LANCZOS).save(OUT_DIR / "how-to-draw-a-self-portrait-og.png", "PNG", optimize=True)
            print("og 1200x630")
    if not argv or "overview" in argv:
        overview()


if __name__ == "__main__":
    main(sys.argv[1:])
