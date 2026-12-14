"""Controlled texture clean-up experiment for stage 7 candidate 3 (owner approval, 2026-12-14).

    python3 scripts/self-portrait-texture-cleanup.py

Input (never modified): candidates/stage-7-candidate-3.png
Output: candidates/stage-7-candidate-3-clean-{mild,moderate}.png

Method: deterministic, direction-aware, no generative model, no global blur, no posterization.
1. Split the image into a base layer (Gaussian, sigma S_BASE) and a detail layer (image - base).
   Tone, light and shadow shapes live in the base and are not touched.
2. Estimate the local stroke direction and its coherence with the structure tensor (gradient
   products averaged over RHO px). Coherence is ~1 where marks share a direction (hatching,
   contours, hair edges) and ~0 where they point every way (the worm-like microtexture).
3. Smooth the detail layer only ALONG the local stroke direction (1-D Gaussian, SIGMA_ALONG px,
   bilinear samples). Parallel hatching and contours survive because they run along that
   direction; squiggles, which turn constantly, are averaged out. Nothing is smoothed across a
   stroke, so contours and stroke spacing stay sharp.
4. Where coherence is low, the remaining detail is also attenuated by ATTEN * (1 - c)^2, a soft
   weight, so strong directional marks are kept at full strength.
5. Recombine: base + filtered detail. The size, framing and geometry are unchanged.
"""

from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "assets/blog-source/2026-12-self-portrait-stages/candidates"
SRC = D / "stage-7-candidate-3.png"
SETTINGS = {
    "mild": {"S_BASE": 2.0, "RHO": 5.0, "SIGMA_ALONG": 2.5, "ATTEN": 0.35},
    "moderate": {"S_BASE": 2.0, "RHO": 5.0, "SIGMA_ALONG": 4.0, "ATTEN": 0.6},
}


def gauss1d(s):
    r = int(3 * s + 0.5)
    x = np.arange(-r, r + 1)
    k = np.exp(-x * x / (2 * s * s))
    return k / k.sum()


def blur(a, s):
    k = gauss1d(s)
    r = len(k) // 2
    p = np.pad(a, ((0, 0), (r, r)), mode="reflect")
    a = sum(k[i] * p[:, i:i + a.shape[1]] for i in range(len(k)))
    p = np.pad(a, ((r, r), (0, 0)), mode="reflect")
    return sum(k[i] * p[i:i + a.shape[0], :] for i in range(len(k)))


def bilinear(a, y, x):
    h, w = a.shape
    x = np.clip(x, 0, w - 1.001)
    y = np.clip(y, 0, h - 1.001)
    x0 = np.floor(x).astype(int)
    y0 = np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    return (a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy)
            + a[y0 + 1, x0] * (1 - fx) * fy + a[y0 + 1, x0 + 1] * fx * fy)


def clean(gray, S_BASE, RHO, SIGMA_ALONG, ATTEN):
    base = blur(gray, S_BASE)
    detail = gray - base
    gy, gx = np.gradient(blur(gray, 0.8))
    jxx, jyy, jxy = blur(gx * gx, RHO), blur(gy * gy, RHO), blur(gx * gy, RHO)
    lam = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2)
    coh = lam / (jxx + jyy + 1e-6)
    theta = 0.5 * np.arctan2(2 * jxy, jxx - jyy)  # gradient direction; strokes run across it
    tx, ty = -np.sin(theta), np.cos(theta)
    h, w = gray.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    k = gauss1d(SIGMA_ALONG)
    r = len(k) // 2
    out = np.zeros_like(detail)
    for i, wgt in enumerate(k):
        t = i - r
        out += wgt * bilinear(detail, yy + t * ty, xx + t * tx)
    out *= 1 - ATTEN * (1 - coh) ** 2
    return np.clip(base + out, 0, 255), coh


def main():
    src = Image.open(SRC)
    rgb = np.asarray(src.convert("RGB"), float)
    gray = rgb.mean(2)
    for name, p in SETTINGS.items():
        res, coh = clean(gray, **p)
        delta = (res - gray)[..., None]  # the image is neutral gray: same change on every channel
        out = Image.fromarray(np.clip(rgb + delta, 0, 255).round().astype(np.uint8))
        path = D / f"stage-7-candidate-3-clean-{name}.png"
        icc = src.info.get("icc_profile")
        out.save(path, icc_profile=icc) if icc else out.save(path)
        print(f"{name}: {p} -> {path.name}; mean |change| {np.abs(delta).mean():.2f}, mean coherence {coh.mean():.2f}")


if __name__ == "__main__":
    main()
