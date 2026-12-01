// Builds the 1200x630 social images for the Japanese articles that use the
// Sketch Steps V2 drawing stages (no generated artwork, nothing redrawn).
//
//   node scripts/blog-og-ja-v2.mjs face   # 顔の描き方   -> public/blog/kao-no-kakikata/kao-no-kakikata-og.png
//   node scripts/blog-og-ja-v2.mjs eye    # リアルな目の描き方 -> public/blog/riaru-na-me-no-kakikata/riaru-na-me-no-kakikata-og.png
//   node scripts/blog-og-ja-v2.mjs eye-en # English edition  -> public/blog/how-to-draw-a-realistic-eye/how-to-draw-a-realistic-eye-og.png
//
// "eye-en" reads the same V2 step files as "eye" (no copies) and writes its
// card next to the English article's other own images.
//
// Four real stages per card, all scaled down by the same factor (never
// enlarged). Same look as the other blog cards (scripts/blog-og-how-to-draw-
// a-face.mjs): white background, soft crimson glow, wordmark, white cards with
// a shadow; title in M PLUS Rounded 1c. Every title character must be in the
// committed subset (assets/fonts/m-plus-rounded-1c/coverage.txt; add new
// titles to BLOG_CARD_TITLES in scripts/subset-og-font.py).
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { createElement as h } from "react";
import { ImageResponse } from "next/dist/compiled/@vercel/og/index.node.js";

const root = process.cwd();
const CARDS = {
  face: {
    title: "顔の描き方",
    dir: "public/blog/kao-no-kakikata",
    out: "kao-no-kakikata-og.png",
    size: { width: 615, height: 811 },
    steps: [
      "face-drawing-step-01-circle.jpg",
      "face-drawing-step-04-brows-nose-mouth.jpg",
      "face-drawing-step-06-eyes-lips.jpg",
      "face-drawing-step-09-finished.jpg",
    ],
  },
  eye: {
    title: "リアルな目の描き方",
    dir: "public/blog/riaru-na-me-no-kakikata",
    out: "riaru-na-me-no-kakikata-og.png",
    size: { width: 629, height: 629 },
    steps: [
      "realistic-eye-drawing-step-01-iris-circle.jpg",
      "realistic-eye-drawing-step-03-eyelids.jpg",
      "realistic-eye-drawing-step-06-first-shading.jpg",
      "realistic-eye-drawing-step-09-finished.jpg",
    ],
  },
  "eye-en": {
    title: "How to Draw a Realistic Eye",
    titleSize: 54,
    dir: "public/blog/riaru-na-me-no-kakikata",
    outDir: "public/blog/how-to-draw-a-realistic-eye",
    out: "how-to-draw-a-realistic-eye-og.png",
    size: { width: 629, height: 629 },
    steps: [
      "realistic-eye-drawing-step-01-iris-circle.jpg",
      "realistic-eye-drawing-step-03-eyelids.jpg",
      "realistic-eye-drawing-step-06-first-shading.jpg",
      "realistic-eye-drawing-step-09-finished.jpg",
    ],
  },
};

const key = process.argv[2];
const card = CARDS[key];
if (!card) throw new Error(`Unknown card "${key}" (use: ${Object.keys(CARDS).join(", ")})`);

const INK = "#27150A";
const CARD_HEIGHT = 420; // the four cards share one height
const scale = Math.min(1, CARD_HEIGHT / card.size.height, 252 / card.size.width);
const width = Math.round(card.size.width * scale);
const height = Math.round(card.size.height * scale);

const dataUri = async (file, mime) =>
  `data:${mime};base64,${(await readFile(path.join(root, file))).toString("base64")}`;

const [wordmark, font, ...steps] = await Promise.all([
  dataUri("public/images/sketch-steps-wordmark.png", "image/png"),
  readFile(path.join(root, "assets/fonts/m-plus-rounded-1c/MPlusRounded1c-Bold.subset.ttf")),
  ...card.steps.map((f) => dataUri(`${card.dir}/${f}`, "image/jpeg")),
]);

const coverage = await readFile(path.join(root, "assets/fonts/m-plus-rounded-1c/coverage.txt"), "utf8");
const missing = [...card.title].filter((c) => !coverage.includes(c));
if (missing.length) throw new Error(`Not in the font subset: ${missing.join("")} (see scripts/subset-og-font.py)`);

const frame = (src) =>
  h(
    "div",
    {
      style: {
        display: "flex",
        padding: 6,
        borderRadius: 22,
        background: "#FFFFFF",
        border: "1px solid #EFE3D8",
        boxShadow: "0 18px 40px rgba(39,21,10,0.12)",
      },
    },
    h("img", { src, width, height, style: { borderRadius: 16 } }),
  );

const image = new ImageResponse(
  h(
    "div",
    {
      style: {
        width: "100%",
        height: "100%",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        padding: "34px 44px 36px",
        background: "#FFFFFF",
        backgroundImage: "radial-gradient(circle at 85% 15%, rgba(228,56,68,0.08), transparent 45%)",
        fontFamily: "M PLUS Rounded 1c",
      },
    },
    h(
      "div",
      { style: { display: "flex", alignItems: "center", justifyContent: "space-between" } },
      h("div", { style: { display: "flex", fontSize: card.titleSize ?? 64, fontWeight: 700, color: INK } }, card.title),
      h("img", { src: wordmark, width: 216, height: 72 }),
    ),
    h(
      "div",
      { style: { display: "flex", alignItems: "center", justifyContent: "space-between" } },
      ...steps.map(frame),
    ),
  ),
  {
    width: 1200,
    height: 630,
    fonts: [{ name: "M PLUS Rounded 1c", data: font, weight: 700, style: "normal" }],
  },
);

const out = path.join(root, card.outDir ?? card.dir, card.out);
await writeFile(out, Buffer.from(await image.arrayBuffer()));
console.log("wrote", path.relative(root, out), `(cards ${width}x${height}, scale ${scale.toFixed(3)})`);
