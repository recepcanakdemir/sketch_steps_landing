import type { BlogImage } from "@/lib/blog/types";

/**
 * The nine Sketch Steps V2 eye stages, shared by every language version of
 * this article (one set of files, no copies). Supplied and accepted by the
 * owner on 2026-11-29 as one 3x3 overview (2000x1998); the step files are
 * crops of that overview at native resolution. Provenance and checksums:
 * assets/blog-source/2026-11-ja-v2/README.md.
 */
export const STEP_DIR = "/blog/riaru-na-me-no-kakikata";

const FILES = [
  "iris-circle",
  "eye-shape-guides",
  "eyelids",
  "iris-pupil",
  "catchlight",
  "first-shading",
  "iris-texture-lashes",
  "dark-lashes-brow",
  "finished",
] as const;

/** Intrinsic sizes of the cropped files (629 or 630 px). */
const SIZES: [number, number][] = [
  [629, 629],
  [630, 629],
  [629, 629],
  [629, 630],
  [630, 630],
  [629, 630],
  [629, 629],
  [630, 629],
  [629, 629],
];

/** Step image `n` (1-9) with alt text in the article's language. */
export const stepImage = (n: number, alt: string): BlogImage => ({
  src: `${STEP_DIR}/realistic-eye-drawing-step-${String(n).padStart(2, "0")}-${FILES[n - 1]}.jpg`,
  alt,
  width: SIZES[n - 1][0],
  height: SIZES[n - 1][1],
});
