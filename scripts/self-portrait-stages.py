"""Build the four-image sequence "From Photo to Finished Portrait" for "How to Draw a Self Portrait
From a Photo": the AI reference (stage 1), the computed construction (2) and proportions (3), and
the approved finished portrait (manifest stage 8, published as image 4). Stages 4-7 were not
produced (all candidates rejected) and are not published.

    python3 scripts/self-portrait-stages.py            # validate, fit, render, publish
    python3 scripts/self-portrait-stages.py --check    # validate and fit only (writes nothing to public/)
    python3 scripts/self-portrait-stages.py --review   # same, and accepts files under 1600 px (review only)
    python3 scripts/self-portrait-stages.py --manifest path/to/manifest.json --out some/dir

Inputs: assets/blog-source/2026-12-self-portrait-stages/manifest.json. It names the supplied
files and records the landmarks measured on the reference:

    {
      "origin": "AI-generated illustration (tool, date); fictional adult; not a photograph",
      "stages": {"1": "stage-1-reference.png", "4": "...", "5": "...", "6": "...", "7": "...", "8": "..."},
      "landmarks_size": [w, h],    # size of the image the landmarks were measured on; they are
                                   # scaled to the reference used (e.g. after a declared upscale)
      "landmarks": {               # pixel coordinates on the reference (stage 1)
        "pupils": [[x, y], [x, y]],
        "inner_eye_corners": [[x, y], [x, y]],
        "outer_eye_corners": [[x, y], [x, y]],
        "brow_y": y,               # the brow line (through the eyebrows)
        "nose_base_y": y,
        "nose_wings": [[x, y], [x, y]],
        "mouth_corners": [[x, y], [x, y]],
        "chin_y": y,
        "skull_top_y": y,          # optional: top of the skull under the hair (estimate)
        "ear_top_y": y, "ear_bottom_y": y,
        "jaw_angles": [[x, y], [x, y]],  # optional: the corners of the jaw; else the Loomis default jaw
        "chin_half_width": px,     # optional
        "turn": 0, "tilt": 0       # degrees; the brief asks for a frontal, eye-level reference
      }
    }

Stages 2 (Loomis construction) and 3 (proportions) are NOT taken from an image generator: they
are drawn here with the construction functions of scripts/loomis-diagrams.py, fitted to the
reference: the ball's center on the brow line between the pupils, its radius from the brow
line to the base of the nose (= 2/3 R in the Loomis method; the chin is drawn where it is
measured, since a beard or a longer lower third would otherwise inflate the ball). Stage 3 marks the proportions measured on the
reference, so where the reference differs from the averages, the drawing follows the reference.

Checks (the script stops with a message if one fails):
- every supplied stage exists, is at least 1600 px on its long side and has the reference's
  aspect (any upscale is done beforehand, declared in the manifest's "upscale" record);
- framing: each stage is compared with the reference (phase correlation of edge maps); a shift
  of more than 1.5% of the width is reported as a framing change;
- fit: the measured eye line, nose base and (if given) skull top are compared with the Loomis
  positions; deviations are listed in the fit report (they are allowed: the reference wins).

Outputs (public/blog/how-to-draw-a-self-portrait/):
  self-portrait-sequence-1-ai-reference-portrait.jpg ... self-portrait-sequence-4-finished-graphite-portrait.jpg
  and, in the source folder's review/ subfolder (not published): the construction drawn over the
  reference, and fit-report.txt.
"""

import hashlib
import importlib.util
import json
import sys
from math import atan2, degrees
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("loomis", ROOT / "scripts/loomis-diagrams.py")
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)

SRC = ROOT / "assets/blog-source/2026-12-self-portrait-stages"
OUT = ROOT / "public/blog/how-to-draw-a-self-portrait"
MIN_LONG = 1600
MAX_LONG = 2000  # published size cap (downscaled only)
SS = L.SS
GRAPHITE = (92, 92, 92)
GRAPHITE_LIGHT = (165, 165, 165)
CRIMSON = L.CRIMSON

# Published sequence (owner decision 2026-12-14): four images, "From Photo to Finished Portrait".
# Stages 4-7 were not produced (every candidate was rejected), so the files are numbered 1-4 and
# never described as eight stages. Key = manifest stage, value = published file name.
NAMES = {
    1: "self-portrait-sequence-1-ai-reference-portrait",
    2: "self-portrait-sequence-2-loomis-construction",
    3: "self-portrait-sequence-3-face-proportions",
    8: "self-portrait-sequence-4-finished-graphite-portrait",
}


def fail(msg):
    raise SystemExit(f"STOP: {msg}")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# ------------------------------------------------------------------ checks
def load_stages(src, man, review_only=False):
    imgs = {}
    for k, name in man["stages"].items():
        p = src / name
        if not p.exists():
            fail(f"stage {k}: {p} not found")
        im = Image.open(p).convert("RGB")
        if max(im.size) < MIN_LONG and review_only:
            print(f"WARNING: stage {k}: {im.size[0]}x{im.size[1]} is below {MIN_LONG} px; review output only, nothing is published")
        elif max(im.size) < MIN_LONG:
            fail(f"stage {k}: {im.size[0]}x{im.size[1]} is below {MIN_LONG} px on the long side")
        imgs[int(k)] = (p, im)
    if 1 not in imgs:
        fail("the reference (stage 1) is required")
    r0 = imgs[1][1].width / imgs[1][1].height
    for k, (_, im) in imgs.items():  # the reference may be smaller than the stages; the aspect must match
        if abs(im.width / im.height - r0) > 0.005:
            fail(f"stage {k}: aspect {im.size} differs from the reference")
    sizes = {im.size for k, (_, im) in imgs.items() if k != 1}
    if len(sizes) > 1:
        fail(f"stages 4-8 must have the same size, got {sorted(sizes)}")
    return imgs


def edge_map(im, w=400):
    g = im.convert("L").resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    e = np.asarray(g.filter(ImageFilter.FIND_EDGES), float)
    return (e - e.mean()) / (e.std() + 1e-9)


def shift_between(a, b):
    """Translation between two images (phase correlation), as a fraction of the width."""
    A, B = np.fft.fft2(edge_map(a)), np.fft.fft2(edge_map(b))
    R = A * np.conj(B)
    r = np.fft.ifft2(R / (np.abs(R) + 1e-9)).real
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    h, w = r.shape
    dy = dy - h if dy > h // 2 else dy
    dx = dx - w if dx > w // 2 else dx
    return dx / w, dy / w, float(r.max())


# ------------------------------------------------------------------ fit
def scale_landmarks(lm, sx, sy):
    out = {}
    for k, v in lm.items():
        if k in ("turn", "tilt"):
            out[k] = v
        elif k.endswith("_y"):
            out[k] = v * sy
        elif k == "chin_half_width":
            out[k] = v * sx
        else:  # lists of (x, y) points
            out[k] = [(x * sx, y * sy) for x, y in v]
    return out


class Fit:
    def __init__(self, lm, size, lm_size=None):
        # Landmarks are measured on the original reference (lm_size); scale them to the image size.
        lm_size = lm_size or size
        sx, sy = size[0] / lm_size[0], size[1] / lm_size[1]
        self.u = sx
        lm = scale_landmarks(lm, sx, sy)
        self.lm, self.size = lm, size
        (x1, y1), (x2, y2) = lm["pupils"]
        self.roll = degrees(atan2(y2 - y1, x2 - x1))
        self.cx = (x1 + x2) / 2
        self.cy = lm["brow_y"]                         # brow line = the ball's equator
        # The ball's radius comes from the middle third (brow line to nose base = 2/3 R). The chin is
        # not used: a beard or a long lower third would inflate the ball. The jaw and chin are drawn
        # where they are measured, and the difference from the Loomis chin is reported.
        self.r = (lm["nose_base_y"] - lm["brow_y"]) / (-L.NOSE)
        self.view = L.View(lm.get("turn", 0), lm.get("tilt", 0))

    def y(self, yy):  # head-space y -> pixel y
        return self.cy - yy * self.r

    def x(self, xx):
        return self.cx + xx * self.r

    def report(self):
        lm, r = self.lm, self.r
        eye_y = (lm["pupils"][0][1] + lm["pupils"][1][1]) / 2
        rows = [
            ("roll (deg)", 0.0, self.roll),
            ("eye line", self.y(L.EYE), eye_y),
            ("chin (Loomis 4/3 R)", self.y(-4 / 3), lm["chin_y"]),
        ]
        if "skull_top_y" in lm:
            rows.append(("skull top", self.y(1.0), lm["skull_top_y"]))
            half = (lm["skull_top_y"] + lm["chin_y"]) / 2
            rows.append(("halfway skull top-chin", half, eye_y))
        out = [f"ball center ({self.cx:.0f}, {self.cy:.0f}) px, R = {r:.1f} px"]
        for name, model, meas in rows:
            d = (meas - model) / r if name != "roll (deg)" else meas
            out.append(f"{name:24s} model {model:8.1f}  reference {meas:8.1f}  diff {d:+.3f}{' deg' if name.startswith('roll') else ' R'}")
        return out


def paper_color(im):
    """Median tone of the border of a drawing stage (so stages 2-3 sit on the same paper)."""
    a = np.asarray(im)
    b = np.concatenate([a[:40].reshape(-1, 3), a[-40:].reshape(-1, 3), a[:, :40].reshape(-1, 3), a[:, -40:].reshape(-1, 3)])
    return tuple(int(v) for v in np.median(b, 0))


def construction(fit: Fit, size, paper, stage):
    """Stage 2: ball, side planes, center line, hairline/brow/nose/chin guides, jaw. Stage 3 adds
    the proportion marks measured on the reference."""
    w, h = size
    u = fit.u  # pixel offsets below were set on the 1122 px reference; stroke widths scale in Canvas
    cv = L.Canvas(w, h)
    cv.img.paste(paper, (0, 0, cv.img.width, cv.img.height))
    p = L.Panel(cv, fit.cx, fit.cy, fit.r, fit.view)
    light = stage == 3
    col = GRAPHITE_LIGHT if light else GRAPHITE
    p.ball(col, 4)
    for s in (1, -1):
        p.side_plane(s, color=col, base=4, fill=None)
    for g in ("hairline", "brow", "nose") + (() if "jaw_angles" in fit.lm else ("chin",)):
        p.guide(g, CRIMSON if (g == "brow" and not light) else col, 6 if (g == "brow" and not light) else 4)
    if "jaw_angles" in fit.lm and abs(fit.view.t) < 1e-6:  # front view: center line from the top of the ball to the measured chin
        cv.poly([(fit.cx * SS, (fit.cy - fit.r) * SS), (fit.cx * SS, fit.lm["chin_y"] * SS)],
                CRIMSON if not light else col, 6 if not light else 4)
    else:
        p.center(CRIMSON if not light else col, 6 if not light else 4)
    lm = fit.lm
    if "jaw_angles" in lm:  # the reference's own jaw: side plane bottom -> jaw angle -> chin
        cxs = sorted(lm["jaw_angles"])
        for (gx, gy), s_ in zip(cxs, (-1, 1)):
            top = (fit.x(s_ * 0.78), fit.y(L.NOSE))
            chin = (fit.cx + s_ * lm.get("chin_half_width", 0.18 * fit.r), lm["chin_y"])
            cv.poly([(top[0] * SS, top[1] * SS), (gx * SS, gy * SS), (chin[0] * SS, chin[1] * SS)], col, 5)
        cv.poly([((fit.cx - lm.get("chin_half_width", 0.18 * fit.r)) * SS, lm["chin_y"] * SS),
                 ((fit.cx + lm.get("chin_half_width", 0.18 * fit.r)) * SS, lm["chin_y"] * SS)], col, 5)
    else:
        p.jaw_lines(col, 5)
    if stage == 3:
        X0, X1 = fit.x(-1.05), fit.x(1.05)
        eye_y = (lm["pupils"][0][1] + lm["pupils"][1][1]) / 2

        def hline(y, x0=X0, x1=X1, base=4, color=CRIMSON):
            cv.poly([(x0 * SS, y * SS), (x1 * SS, y * SS)], color, base)

        hline(eye_y, fit.x(-0.80), fit.x(0.80))
        xs = sorted([lm["outer_eye_corners"][0][0], lm["inner_eye_corners"][0][0],
                     lm["inner_eye_corners"][1][0], lm["outer_eye_corners"][1][0]])
        for x in xs:
            cv.poly([(x * SS, (eye_y - 22 * u) * SS), (x * SS, (eye_y + 22 * u) * SS)], CRIMSON, 5)
        hline(lm["nose_base_y"], fit.x(-0.4), fit.x(0.4))
        my = (lm["mouth_corners"][0][1] + lm["mouth_corners"][1][1]) / 2
        hline(my, fit.x(-0.45), fit.x(0.45))
        for (ix, _), (wx, wy) in zip(sorted(lm["inner_eye_corners"]), sorted(lm["nose_wings"])):
            cv.dashed([(ix * SS, (eye_y + 10 * u) * SS), (wx * SS, wy * SS)], CRIMSON, 3)
        for (px_, _), (mx, my_) in zip(sorted(lm["pupils"]), sorted(lm["mouth_corners"])):
            cv.dashed([(px_ * SS, (eye_y + 30 * u) * SS), (mx * SS, my_ * SS)], CRIMSON, 3)
        if "ear_top_y" in lm:
            for y in (lm["ear_top_y"], lm["ear_bottom_y"]):
                hline(y, fit.x(0.85), fit.x(1.15), 3)
                hline(y, fit.x(-1.15), fit.x(-0.85), 3)
        if "skull_top_y" in lm:
            bx = fit.x(-1.25)
            for a, b in ((lm["skull_top_y"], eye_y), (eye_y, lm["chin_y"])):
                cv.poly([((bx + 22 * u) * SS, (a + 6 * u) * SS), (bx * SS, (a + 6 * u) * SS), (bx * SS, (b - 6 * u) * SS), ((bx + 22 * u) * SS, (b - 6 * u) * SS)], CRIMSON, 5)
    return cv.img.resize(size, Image.LANCZOS)


def overlay(ref, drawing, paper):
    """Review image: the construction over a faded reference (not published)."""
    a = Image.blend(ref, Image.new("RGB", ref.size, (255, 255, 255)), 0.55)
    mask = Image.fromarray((np.abs(np.asarray(drawing, int) - np.array(paper)).sum(2) > 40).astype(np.uint8) * 255)
    a.paste(drawing, (0, 0), mask)
    return a


def publish(im, path):
    if max(im.size) > MAX_LONG:
        s = MAX_LONG / max(im.size)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    im.save(path, "JPEG", quality=86, optimize=True, progressive=True)
    return im.size


def main(argv):
    src = SRC
    out = OUT
    review_only = "--review" in argv  # allows an undersized reference; writes review/ only
    check_only = "--check" in argv or review_only
    if "--manifest" in argv:
        mpath = Path(argv[argv.index("--manifest") + 1])
        src = mpath.parent
    else:
        mpath = SRC / "manifest.json"
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
    if not mpath.exists():
        fail(f"{mpath} not found: the reference and stages have not been supplied yet")
    man = json.loads(mpath.read_text())
    if "AI-generated" not in man.get("origin", ""):
        fail("manifest 'origin' must state that the images are AI-generated")
    imgs = load_stages(src, man, review_only)
    ref = imgs[1][1]
    report = [f"origin: {man['origin']}", f"size: {ref.size[0]}x{ref.size[1]}"]
    for k in sorted(imgs):
        report.append(f"stage {k}: {imgs[k][0].name} sha256 {sha(imgs[k][0])}")
    worst = 0.0
    for k in sorted(imgs):
        if k == 1:
            continue
        dx, dy, peak = shift_between(ref, imgs[k][1].resize(ref.size, Image.LANCZOS))
        worst = max(worst, abs(dx), abs(dy))
        report.append(f"framing vs reference, stage {k}: dx {dx:+.3f} dy {dy:+.3f} (of width), peak {peak:.3f}")
    fit = Fit(man["landmarks"], ref.size, man.get("landmarks_size"))
    report += fit.report()
    review = src / "review"  # never under public/
    review.mkdir(parents=True, exist_ok=True)
    paper = paper_color(imgs[4][1]) if 4 in imgs else (250, 250, 248)
    s2 = construction(fit, ref.size, paper, 2)
    s3 = construction(fit, ref.size, paper, 3)
    overlay(ref, s3, paper).save(review / "stage-3-over-reference.png")
    overlay(ref, s2, paper).save(review / "stage-2-over-reference.png")
    s2.save(review / "stage-2-preview.png")
    s3.save(review / "stage-3-preview.png")
    (review / "fit-report.txt").write_text("\n".join(report) + "\n")
    print("\n".join(report))
    if worst > 0.015:
        fail(f"framing changes between stages (max shift {worst:.3f} of the width); see the report")
    if check_only:
        return
    out.mkdir(parents=True, exist_ok=True)
    stages = {k: im for k, (_, im) in imgs.items()}
    stages[2], stages[3] = s2, s3
    missing = [k for k in NAMES if k not in stages]
    if missing:
        fail(f"stages {missing} are missing")
    for k in NAMES:
        size = publish(stages[k], out / f"{NAMES[k]}.jpg")
        print(f"stage {k}: {NAMES[k]}.jpg {size[0]}x{size[1]}")


if __name__ == "__main__":
    main(sys.argv[1:])
