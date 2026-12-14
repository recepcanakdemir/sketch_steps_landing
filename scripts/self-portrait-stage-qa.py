"""Quality checks for stages 4-8 of the self-portrait sequence (stage 8 first workflow).

    python3 scripts/self-portrait-stage-qa.py [--manifest path/to/manifest.json]

Stage 8 is the approved finished portrait; stages 7 -> 4 are simplified versions of it. Nothing
here generates artwork: stage 8 is only used to derive *masks* that the simpler stages must agree
with. (Posterizing stage 8 into flat tones was tried and rejected: it reads as a screen print,
not as a pencil stage.)

Per stage (face box from the landmarks in the manifest):
- size / framing vs the reference (same as self-portrait-stages.py);
- tone: share of the face covered by tone once lines are removed (median filter), darkest 1%;
- values: number of distinct value plateaus in the smoothed face (histogram peaks);
- stage 6 shadow shape vs stage 8 shadow shape (IoU of "darker than paper" masks);
- stage 7 vs stage 8 broad values (correlation after removing fine texture);
- stage 4/5 lines vs stage 8 edges (share of line pixels within 6 px of a stage 8 edge);
- upscaling: estimates how much the image survives a 1/f downscale-upscale round trip; a near
  lossless round trip at f=1.4 means the detail is not native. Upscaled files must be declared
  in the manifest ("upscale": {"from": "WxH", "tool": "...", "factor": f}).
- crops of eyes, mouth and background corners at 1:1 into review/qa/ for the manual check of
  text-like artifacts (this cannot be automated reliably; a person must look at them).

Expected ranges (the script prints PASS/CHECK, it never decides alone):
  stage 4: tone <= 3%, lines only, no hair/beard texture
  stage 5: tone <= 6%
  stage 6: 2-3 value plateaus (paper, one shadow tone, optional hair tone); IoU with stage 8 >= 0.55
  stage 7: 4-6 plateaus, darkest 1% >= 45 (no black); broad-value correlation with stage 8
           >= 0.80 (shadow shapes kept); fine texture <= 0.70 of stage 8; hair detail correlation
           with stage 8 <= 0.30 (above = a lighter copy, not an unfinished stage)
  stage 8: darkest 1% <= 50
  darkness must increase 4 < 5 < 6 < 7 < 8
"""

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/blog-source/2026-12-self-portrait-stages"
MIN_LONG = 1600


def gray(im):
    return np.asarray(im.convert("L"), float)


def no_lines(im, k=9, blur=3):
    return np.asarray(im.convert("L").filter(ImageFilter.MedianFilter(k)).filter(ImageFilter.GaussianBlur(blur)), float)


def face_box(lm, size):
    xs = [p[0] for p in lm["outer_eye_corners"] + lm["jaw_angles"]]
    x0, x1 = min(xs) - 20, max(xs) + 20
    y0, y1 = lm["brow_y"] - 60, lm["chin_y"]
    return int(max(0, x0)), int(max(0, y0)), int(min(size[0], x1)), int(min(size[1], y1))


def plateaus(v):
    h, _ = np.histogram(v, bins=64, range=(0, 256))
    h = np.convolve(h, np.ones(3) / 3, "same")
    peaks = [i for i in range(1, 63) if h[i] >= h[i - 1] and h[i] > h[i + 1] and h[i] > 0.03 * h.max()]
    return len(peaks)


def edges(a, thr=28):
    gy, gx = np.gradient(a)
    return np.hypot(gx, gy) > thr


def dilate(mask, r):
    im = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1))
    return np.asarray(im) > 0


def roundtrip(im, f=1.4):
    a = gray(im)
    w, h = im.size
    small = im.convert("L").resize((round(w / f), round(h / f)), Image.LANCZOS)
    back = gray(small.resize((w, h), Image.LANCZOS))
    detail = np.abs(a - np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(1.5)), float)).mean()
    return np.abs(a - back).mean() / max(detail, 1e-6)


def crops(im, lm, out, k, f=1.0):
    lm = {key: ([[x * f, y * f] for x, y in v] if isinstance(v, list) and v and isinstance(v[0], list) else v)
          for key, v in lm.items()}
    (lx, ly), (rx, ry) = sorted(lm["pupils"])
    mx = (lm["mouth_corners"][0][0] + lm["mouth_corners"][1][0]) / 2
    my = (lm["mouth_corners"][0][1] + lm["mouth_corners"][1][1]) / 2
    w, h = im.size
    boxes = {"eyes": (lx - 110, ly - 70, rx + 110, ry + 70), "mouth": (mx - 160, my - 90, mx + 160, my + 110),
             "corner-tl": (0, 0, 260, 260), "corner-tr": (w - 260, 0, w, 260),
             "corner-bl": (0, h - 260, 260, h), "corner-br": (w - 260, h - 260, w, h)}
    for name, b in boxes.items():
        im.crop(tuple(int(v) for v in b)).save(out / f"stage-{k}-{name}.png")


def main(argv):
    mpath = Path(argv[argv.index("--manifest") + 1]) if "--manifest" in argv else SRC / "manifest.json"
    src = mpath.parent
    man = json.loads(mpath.read_text())
    lm = man["landmarks"]
    ref = Image.open(src / man["stages"]["1"]).convert("RGB")
    full = {int(k): Image.open(src / v).convert("RGB") for k, v in man["stages"].items() if int(k) >= 4}
    for k, im in full.items():  # stages may be larger than the reference if the aspect matches
        if abs(im.width / im.height - ref.width / ref.height) > 0.005:
            raise SystemExit(f"STOP: stage {k} aspect {im.width}x{im.height} differs from the reference")
    st = {k: im.resize(ref.size, Image.LANCZOS) for k, im in full.items()}  # analysis at reference scale
    if 8 not in st:
        raise SystemExit("STOP: stage 8 (the approved finished portrait) comes first")
    frozen = src / "stage-8.frozen.sha256"
    if frozen.exists():  # stage 8 is the frozen master portrait (approved 2026-12-14)
        import hashlib
        want, name = frozen.read_text().split()
        got = hashlib.sha256((src / name).read_bytes()).hexdigest()
        if got != want:
            raise SystemExit(f"STOP: {name} changed since it was frozen ({got[:12]} != {want[:12]})")
        print(f"stage 8 master unchanged: {want[:16]}")
    out = src / "review" / "qa"
    out.mkdir(parents=True, exist_ok=True)
    x0, y0, x1, y1 = face_box(lm, ref.size)
    s8 = no_lines(st[8])[y0:y1, x0:x1]
    paper = np.percentile(gray(st[8]), 97)
    m8 = s8 < paper - 45
    e8 = dilate(edges(gray(st[8])[y0:y1, x0:x1]), 6)
    ups = man.get("upscale", {})
    rows, dark = [], {}
    for k in sorted(st):
        im = st[k]
        big = full[k]
        a = gray(im)[y0:y1, x0:x1]
        s = no_lines(im)[y0:y1, x0:x1]
        tone = float((s < paper - 25).mean())
        p1 = float(np.percentile(gray(im), 1))
        dark[k] = float((255 - s).mean())
        r = {"stage": k, "size": f"{big.size[0]}x{big.size[1]}", "size_ok": max(big.size) >= MIN_LONG,
             "tone": round(tone, 3), "darkest1%": round(p1), "plateaus": plateaus(s),
             "roundtrip_1.4": round(roundtrip(big), 3), "upscale_declared": str(k) in ups or "all" in ups}
        if k == 6:
            m = s < paper - 25
            r["shadow_iou_vs_8"] = round(float((m & m8).sum() / max((m | m8).sum(), 1)), 3)
        if k == 7:
            r["corr_vs_8"] = round(float(np.corrcoef(s.ravel(), s8.ravel())[0, 1]), 3)
            # Copy guard. The broad-value correlation above is expected to stay high for a good stage 7
            # (same shadow shapes), so it cannot detect a copy. The detail band (blur 1 px minus
            # blur 4 px) in the hair can: candidate 1 (a lighter copy) scored 0.42, candidate 2
            # (hair redrawn as masses) 0.13.
            lm_ = man["landmarks"]
            hx0 = int(min(p[0] for p in lm_["jaw_angles"]) - 90); hx1 = int(max(p[0] for p in lm_["jaw_angles"]) + 90)
            hy0 = int(max(0, lm_["skull_top_y"] - 90)); hy1 = int(lm_["brow_y"] - 100)

            def band(x):
                im_ = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))
                return (np.asarray(im_.filter(ImageFilter.GaussianBlur(1)), float)
                        - np.asarray(im_.filter(ImageFilter.GaussianBlur(4)), float))
            hb7, hb8 = band(gray(im)[hy0:hy1, hx0:hx1]), band(gray(st[8])[hy0:hy1, hx0:hx1])
            r["hair_detail_corr_vs_8"] = round(float(np.corrcoef(hb7.ravel(), hb8.ravel())[0, 1]), 3)
            r["copy_of_8"] = r["hair_detail_corr_vs_8"] > 0.30
        if k in (6, 7):  # fine texture left, relative to stage 8 (expected <= 0.70 for 7, <= 0.45 for 6)
            def fine(x):
                g = np.asarray(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), float)
                return np.abs(x - g).mean()
            r["fine_texture_vs_8"] = round(float(fine(a) / max(fine(gray(st[8])[y0:y1, x0:x1]), 1e-6)), 3)
        if k in (4, 5):
            ln = (a < paper - 60)
            r["lines_on_8_edges"] = round(float((ln & e8).sum() / max(ln.sum(), 1)), 3)
        crops(big, lm, out, k, big.width / ref.width)
        rows.append(r)
    order = [dark[k] for k in sorted(dark)]
    report = [json.dumps(r) for r in rows]
    report.append(f"darkness by stage {dict((k, round(v, 1)) for k, v in sorted(dark.items()))} "
                  f"{'increasing: PASS' if all(b > a for a, b in zip(order, order[1:])) else 'NOT increasing: CHECK'}")
    report.append("roundtrip_1.4 below ~0.20 suggests the pixels are upscaled; declare it in the manifest")
    report.append(f"manual: inspect {out} at 100% for letters, symbols or text-like artifacts")
    (out / "qa-report.txt").write_text("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main(sys.argv[1:])
