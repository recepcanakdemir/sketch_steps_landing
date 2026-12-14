"""Controlled upscale of the approved stage 8 look (owner approval, 2026-12-14).

    python3 scripts/self-portrait-stage8-upscale.py

candidates/stage-8-candidate-1.png (1122x1402) -> stage-8-finished-portrait.png (1600x2000).

- Resampling: Pillow LANCZOS (windowed sinc, a=3), single pass, no sharpening, no denoising, no
  generative model. It cannot add facial features or pencil strokes; it interpolates the existing
  ones, so fine detail is softer than a native 1600 px drawing would be.
- Scale: x 1600/1122 = 1.42602, y 2000/1402 = 1.42653 (aspect differs by 0.04%: 1122/1402 is not
  exactly 4:5).
- Iris correction (owner request): inside each iris disc only, mid-tones are darkened with a
  gamma curve; values above 175 (catchlights) are unchanged, the disc is cut at the upper lid and
  feathered. Iris centers and radii were measured on the 1122 px candidate.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "assets/blog-source/2026-12-self-portrait-stages"
SRC = D / "candidates/stage-8-candidate-1.png"
OUT = D / "stage-8-finished-portrait.png"
SIZE = (1600, 2000)
IRISES = [((440, 497), 21), ((675, 501), 20)]  # (center px, radius px) on the 1122x1402 candidate
GAMMA = 1.35
KEEP_ABOVE = 175
LID_CUT = 0.62  # the disc is cut at center_y - LID_CUT * r (upper lid covers the top of the iris)


def iris_mask(size, sx, sy):
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w]
    m = np.zeros((h, w))
    for (cx, cy), r in IRISES:
        cx, cy, rr = cx * sx, cy * sy, r * (sx + sy) / 2
        d = np.hypot(xx - cx, yy - cy)
        disc = np.clip((rr - d) / 3.0, 0, 1)  # 3 px feather inside the edge
        lid = np.clip((yy - (cy - LID_CUT * rr)) / 3.0, 0, 1)
        m = np.maximum(m, disc * lid)
    return m


def main():
    src = Image.open(SRC)
    icc = src.info.get("icc_profile")
    im = src.convert("RGB").resize(SIZE, Image.LANCZOS)
    sx, sy = SIZE[0] / src.width, SIZE[1] / src.height
    a = np.asarray(im, float)
    lum = a.mean(2, keepdims=True)
    dark = 255 * (np.clip(lum, 0, 255) / 255) ** GAMMA
    keep = (lum > KEEP_ABOVE).astype(float)
    target = lum * keep + dark * (1 - keep)
    m = iris_mask(SIZE, sx, sy)[..., None]
    out = a + (target - lum) * m  # same change on every channel (the image is neutral gray)
    res = Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8))
    res.save(OUT, icc_profile=icc) if icc else res.save(OUT)
    print(f"{src.size} -> {res.size}, scale x {sx:.5f} y {sy:.5f}, iris pixels changed: {(m[..., 0] > 0).sum()}")


if __name__ == "__main__":
    main()
