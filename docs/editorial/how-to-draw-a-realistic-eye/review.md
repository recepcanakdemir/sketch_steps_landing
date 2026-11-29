# Review notes: リアルな目の描き方 (Japanese only)

- **Status:** set to **published** in PR #19, not yet deployed.
  - Registered in `content/blog/index.ts`; publishedAt 2026-11-29 (UTC).
  - **Update the date if the merge and deploy happen on a later day.**
  - Publish together with the face article; the two articles link to each
    other.
- **Topic:** approved by the owner on 2026-11-29
  (`docs/research/JAPAN-SEO-GEO-2026-11.md`, article 2).
- **Language:** Japanese only, so no hreflang.
- **Images:** nine Sketch Steps V2 stages, supplied and **accepted by the
  owner on 2026-11-29** after the visual consistency review (stage
  inconsistencies acknowledged, no regeneration).
  - Files: `public/blog/riaru-na-me-no-kakikata/`.
  - The step files are native-resolution crops of the owner's 3×3 overview.
  - Provenance: `assets/blog-source/2026-11-ja-v2/README.md`.

| Role | Name | Date | Result |
|---|---|---|---|
| Writing to the images, SEO pre-check (AI-assisted) | — | 2026-11-29 | Done |
| Japanese editorial pass (AI-assisted, **not a native review**) | — | 2026-11-29 | Done; see below |
| Image acceptance | Owner | 2026-11-29 | Accepted as supplied |
| Native Japanese review | _to be named_ | | **Open** |
| Professional drawing-accuracy review | _to be named_ | | **Open** |
| Product-feature review (how the stages were generated, V2 release status) | Owner | | **Open** |
| Publication approval and merge | Teammate (GitHub review of PR #19) | | **Pending** |

## SEO fields

| Field | Value |
|---|---|
| URL | `/ja/blog/riaru-na-me-no-kakikata` |
| H1 / title | リアルな目の描き方：鉛筆で描く手順をステップごとに解説 (the page title appends " \| Sketch Steps") |
| Meta description (85 characters) | 鉛筆でリアルな目を描く手順を9ステップで解説します。円と十字のアタリから、まぶたの厚み、虹彩と瞳孔、ハイライト、まつげ、陰影まで、各段階の画像を見ながら描けます。 |
| Excerpt | 円と十字のアタリから、まぶた、虹彩、ハイライト、まつげ、陰影まで。鉛筆でリアルな目を描く9つの段階を、画像と一緒に順に解説します。 |
| Category / author | portraits (人物画) / Sketch Steps Team |
| Related | how-to-draw-a-face |
| Social image | `riaru-na-me-no-kakikata-og.png`: four real stages (1, 3, 6, 9) with the title |

**Page contents:**
- Headings: 5 H2 and 9 H3 (one per stage), plus a mistakes list.
- Images: an overview image with a caption; every image has its own
  Japanese alt text.
- One CTA, which uses the general product description.
- **No dedicated eye feature is claimed.**

## Japanese editorial pass (2026-11-29, AI-assisted)

The whole article was re-read as one text against each image.

**Wording changed:**
- **Section 「描く前に：目は球の上にある」** became 「描く前に知っておきたい
  目の構造」, a natural heading for beginners and the phrase readers search
  for. The section now also explains why the white of the eye is not pure
  white.
- **Intro:** 鉛筆デッサン is used once, to set the realistic pencil style
  apart from anime eyes.
- **Image origin:** the line now matches the face article's wording
  (「この記事の9枚の画像は…人が手で描いたものではありません」).
- **トーン** is explained at first use (「鉛筆で表す明暗」).
- **Meta description and excerpt** were rewritten so they say what the
  reader can do, and no longer mention 眼球の円 (see the corrections below).
- **Smaller changes:**
  - 「まぶたのひだ（二重の線）」 → 「二重の線」, used consistently;
  - 「鉛筆を乗せない」 → 「鉛筆をのせない」;
  - the materials list now matches the face article.

## Drawing explanations corrected (checked against the images)

1. **What the step-1 circle is.**
   - **Before:** the earlier text called it the eyeball (眼球の円), in the
     description, the alt text, the step-1 heading and the structure
     section.
   - **What the images show:** the circle is the size of the iris, and the
     step-4 iris is drawn on it (confirmed by overlaying steps 3 and 4).
   - **Now:** the text calls it the iris guide (黒目の位置と大きさの目安);
     step 4 says the iris is drawn from it; the structure section explains
     the eyeball separately.
   - The image file was renamed from `…-step-01-eyeball-circle.jpg` to
     `…-step-01-iris-circle.jpg`.
2. **Step 2:** the upper lid line crosses the upper part of the circle (it
   doesn't pass "above" it), and the lower lid runs near the bottom of the
   circle. Rewritten.
3. **Step 9:** the text now says plainly that the difference from step 8 is
   small (slightly deeper tone above and below the eye, softer lower
   lashes).
4. **Kept from before and still accurate:**
   - the zoom change at step 4 and at step 8;
   - the highlight drawn as two circles in step 5 becoming a window shape
     from step 6;
   - the polygon guide lines interpreted as the eye socket (眼窩). This is
     an interpretation; the drawing reviewer should confirm it.

## Remaining language uncertainties (for the native reviewer)

- Terms:
  - 虹彩（黒目）;
  - ハイライト（キャッチライト）;
  - 眼窩;
  - 二重の線;
  - 目頭・目尻;
  - トーン.
- **Step 2:** 「目のくぼみ（眼窩）のおおよその範囲を示す線と考えると…」.
- **Step 5:** the sentence about the highlight changing shape. Is it clear,
  or does it read as a correction of the tutorial?
- **Title:** wraps to four lines on a 375 px phone.

## Publication check (2026-11-29, production build of PR #19)

- tsc, ESLint and `next build` pass; `scripts/check-seo.py` reports no
  issues; the sitemap has 17 URLs.
- **`/ja/blog/riaru-na-me-no-kakikata`:**
  - `lang="ja"`, `index, follow`, self canonical;
  - no hreflang alternates (correct: Japanese only);
  - og:title, og:image and twitter:image = the V2 card;
  - BlogPosting (datePublished 2026-11-29, inLanguage ja) and
    BreadcrumbList;
  - links to the face article.
- **Mobile (375 px):** no horizontal scroll, all 16 images load.

**Still open:** native Japanese review, professional drawing-accuracy review,
product-feature review, teammate approval.
