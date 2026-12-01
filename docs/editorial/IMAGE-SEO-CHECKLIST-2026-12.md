# Google Images SEO checklist: English eye and Loomis articles (2026-12-01)

**Scope:**
- the English realistic-eye article (`/blog/how-to-draw-a-realistic-eye`,
  draft);
- the Loomis explainer (`/blog/loomis-method`, text draft).

**What these checks are:**
- **Measurements:** from a temporary local production build with the eye
  article set to published (not committed).
- **Guidance:** Google's documentation, read 2026-12-01:
  - "Google image SEO best practices", last updated 2026-03-02;
  - "Image sitemaps", last updated 2025-12-10.
- **No ranking or traffic is promised** in Google Images or Web Search.

## Source image dimensions

| Image | File | Pixels | Size | Used for |
|---|---|---|---|---|
| Eye steps 1–9 | `public/blog/riaru-na-me-no-kakikata/realistic-eye-drawing-step-0N-*.jpg` | 629–630 × 629–630 | 52–113 KB | Step images (en + ja), hero = step 9 |
| Eye overview, original (owner) | `public/blog/riaru-na-me-no-kakikata/realistic-eye-drawing-steps-overview.jpg` | 2000×1998 | | Japanese article only |
| Eye overview, English, labeled | `public/blog/how-to-draw-a-realistic-eye/how-to-draw-a-realistic-eye-9-steps-overview.jpg` | **2042×2432** | 523 KB | English article; standalone guide |
| Eye social card, English | `public/blog/how-to-draw-a-realistic-eye/how-to-draw-a-realistic-eye-og.png` | 1200×630 | 365 KB | og:image, twitter:image, BlogPosting.image |
| Eye single uploads (not used) | `assets/blog-source/2026-11-ja-v2/upload-40…49.jpg` | 341–342 px | | Too small. The crops above are the sharpest originals available |
| Loomis diagrams L1–L6 | — | — | — | **Don't exist** (`docs/editorial/loomis-method/assets.md`) |

## Realistic eye: completed checks

| # | Check | Result |
|---|---|---|
| 1 | Original images, provenance verified | Done as far as records allow. Source sha256 values match the README; each step crop matches its overview panel (mean pixel diff 0.33–0.67/255). **The source photo and its rights are not confirmed** (open) |
| 2 | Highest resolution available, no upscaling | Done. The native crops (629–630 px) beat the 341 px singles; the overview is 2042 px wide. Nothing upscaled. Next.js serves at most the file's own width: `w=1920` and `w=3840` requests return 629 px |
| 3 | Clear 9-step overview | Done. A numbered 3×3 sheet with a title and a label per step, built from the verified crops only (`scripts/blog-overview-realistic-eye.py`). It reads as a standalone guide |
| 4 | Descriptive English filenames | Done, e.g. `realistic-eye-drawing-step-05-catchlight.jpg`, `how-to-draw-a-realistic-eye-9-steps-overview.jpg`. The step files stay in `/blog/riaru-na-me-no-kakikata/` (see issue 4) |
| 5 | Unique, accurate alt text | Done. 11 article images (hero, overview, steps 1–9), each describing what is visible. Hero and step 9 are the same file with different alt text |
| 6 | Visible captions and nearby text | Done. The overview and all nine steps have captions; each step image sits under its H3 with the step text right after it |
| 7 | Dimensions, responsive rendering, loading | Done. `<img>` with `src` fallback + `srcset` (AVIF/WebP through `next/image`); `width`/`height` set; hero eager (`priority`), all other images native `loading="lazy"`; display never wider than the file |
| 8 | In the rendered HTML, crawlable | Done. All 11 images are in the server-rendered HTML (curl, no JavaScript); robots.txt allows `/` and `/_next/` |
| 9 | Image sitemap | **Not added.** Google's image-sitemap page describes it for images Google "might not otherwise find (such as images your site reaches with JavaScript code)". These images are plain `<img>` in static HTML. The site's sitemap already lists the article URL |
| 10 | Structured data / metadata (existing system only) | Done. BlogPosting `image` = hero (step 9) + social card; `og:image` and `twitter:image` = the English card with alt text; `inLanguage`, dates and author as for every article. No new schema types |
| 11 | No duplicates, misleading images or keyword stuffing | Done. The English article reuses the same step URLs as the Japanese one: no copies, and the image-SEO page asks for the same URL to be used consistently. Captions describe only what is visible |
| 12 | Overview useful on the page | Done. The in-page overview is 537 px wide (desktop) / 321 px (375 px phone), where its labels are small. The caption links to the full-size file ("Open the full-size guide, 2042 × 2432 px"), which also gives crawlers a direct link to the original JPEG |
| 13 | Competitor presentation | From PR #20 §9 (Google Images, 2026-12-01): for "how to draw a realistic eye step by step", multi-stage step sheets ("9 Steps", "3 steps") and video thumbnails dominate; RapidFireArt's page uses ~51 images up to 1,200 px. The labeled overview matches the dominant format. The step files are smaller than the competitors' |
| 14 | Desktop and mobile | Done. At 1280 px: overview 537 px, steps 629 px. At 375 px: every figure 321 px wide, no horizontal scroll, 11/11 images loaded, H1 on 4 lines |

## Realistic eye: remaining issues

1. **Source photo and rights** of the V2 eye set: owner to confirm. This also
   applies to the live Japanese page.
2. **Step images are 629–630 px.** Competitors use about 1,000–1,200 px.
   Higher-resolution exports straight from the app would help. If the owner
   has them, replace the files at the same names and update the sizes in
   `images.ts`.
3. **Text in preferred-image metadata.** Google's image-SEO page advises
   avoiding "an image with text" in schema.org image and `og:image`.
   - Every blog article on the site puts a social card with a title in both.
   - BlogPosting `image` lists the hero (no text) first.
   - Changing this is a site-wide decision (`lib/blog/seo.ts`); not changed
     here.
4. **The step files are in a romanized-Japanese folder**
   (`/blog/riaru-na-me-no-kakikata/`); the filenames themselves are English.
   - Moving them would change the URLs of a live page's images.
   - Copying them would create duplicates.
   - So they stay where they are.
5. **`max-image-preview:large` is not set site-wide.** PR #20 §9
   recommendation; owner decision. It matters for large previews, not for
   indexing.
6. **After publication:** check Search Console, Performance → Search type
   "Image", for this URL.

## Loomis explainer: status

| Check | Status |
|---|---|
| Original, accurate head-construction diagrams | **Not met.** None exists. Six required diagrams (L1–L6) and one optional (L7) are specified in `docs/editorial/loomis-method/assets.md`. Nothing generated or used as a placeholder |
| Overview / standalone guide | Specified as L6 (front, 3/4 and profile, labeled, ≥2,000 px) |
| Filenames | Proposed (`loomis-method-…` in `public/blog/loomis-method/`) |
| Alt text and captions | To be written from the final diagrams. Two captions drafted where the content is certain |
| Rendering, structured data, sitemap | Same blog system as the eye article. To be verified when the diagrams exist |
| Desktop and mobile | Not possible without images |
