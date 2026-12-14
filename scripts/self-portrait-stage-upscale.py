"""Controlled LANCZOS upscale for an approved stage file (same method as stage 8).

    python3 scripts/self-portrait-stage-upscale.py <source.png> <output.png>

Pillow Image.LANCZOS, single pass to 1600x2000, no sharpening, no denoising, no generative model.
"""

import sys

from PIL import Image

SIZE = (1600, 2000)


def main(src, out):
    im = Image.open(src)
    icc = im.info.get("icc_profile")
    res = im.convert("RGB").resize(SIZE, Image.LANCZOS)
    res.save(out, icc_profile=icc) if icc else res.save(out)
    print(f"{im.size} -> {res.size}, scale x {SIZE[0] / im.width:.5f} y {SIZE[1] / im.height:.5f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
