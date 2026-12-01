# Content roadmap

Last updated: 2026-12-01 (UTC): US keyword research recommendations added and revised with Semrush data (not approved).

**How keyword evidence is labelled:**
- **Researched:** backed by a dated source (Google Trends, autocomplete, SERP
  review). Sources are named.
- **Speculative:** an idea that fits the product but has no keyword research
  yet.

**No search volumes or difficulty scores have been measured** for any topic.
The Semrush account had no API units, and Search Console data has not been
pulled. Don't quote volumes until real numbers exist.

Rules for every article: `docs/editorial/standards.md`. How to build and
publish one: `docs/blog.md`.

## Published

| Article | URL | Language | Status | Target keyword | Research |
|---|---|---|---|---|---|
| How to Draw a Face Step by Step (Loomis Method) | `/blog/how-to-draw-a-face` | en | Published 2026-11-18; updated 2026-11-25 (step-2 line corrections, PR #17). Drawing review open. | how to draw a face step by step; Loomis method | **Speculative:** no competitor or keyword research was done (`docs/editorial/how-to-draw-a-face/outline.md`). |
| How to Draw a Turkey Step by Step (Realistic Pencil) | `/blog/how-to-draw-a-turkey` | en | Published 2026-11-24 (PR #16) | how to draw a turkey (realistic) | **Researched (relative only):** Google Trends rising queries, US, past 7 days, 24 Nov 2026. "Easy", "cute" and "hand turkey" are deliberately not targeted, because the images don't support them (`docs/editorial/how-to-draw-a-turkey/review.md`). Seasonal: Thanksgiving. |
| Cómo dibujar una cara paso a paso: método Loomis | `/es/blog/como-dibujar-una-cara` | es (Spain + Mexico) | Published 2026-11-25 (PR #17). Native Spanish and drawing reviews open. | cómo dibujar una cara paso a paso; método Loomis | **Researched (qualitative):** Google Trends (ES) and autocomplete (ES, MX), 23 Nov 2026. Strong demand signal, high competition. Seasonality: peak late Nov to early Dec, strong mid-Jan to Mar. `docs/reports/2026-11/es-keyword-research.md` |

## In progress: Japanese (priority market)

Topics approved by the owner on 2026-11-29, in this order. Research and
evidence: `docs/research/JAPAN-SEO-GEO-2026-11.md` (branch
`research/japan-seo-2026-11`). None is deployed yet; articles 1 and 2 are in PR #19.

| # | Article (ja title) | Primary query | Images | Status |
|---|---|---|---|---|
| 1 | 顔の描き方：アタリから仕上げまで9ステップ（ルーミス式・鉛筆） (`/ja/blog/kao-no-kakikata`, same entry as the en/es face article) | 顔の描き方 | Nine Sketch Steps V2 face stages, accepted by the owner 2026-11-29 | **Set to published in PR #19, awaiting teammate review** (not deployed). Native Japanese, professional drawing and product-feature reviews still open. |
| 2 | リアルな目の描き方：鉛筆で描く手順をステップごとに解説 (`/ja/blog/riaru-na-me-no-kakikata`, Japanese only) | リアルな目の描き方 | Nine Sketch Steps V2 eye stages, accepted by the owner 2026-11-29 | **Set to published in PR #19, awaiting teammate review** (not deployed). Same reviews open. No dedicated eye feature is claimed. Cross-linked with article 1. |
| 3 | 写真を見て人物画を描く方法：鉛筆で似せるための手順とコツ | 写真を見て顔を描く / 人物画 描き方 鉛筆 | New Sketch Steps V2 stages from a different, rights-cleared photo | Waiting for its own image set (the face and eye images must not be reused). Illustration brief on the research branch. Query to re-validate before writing. |

## Potential future content

### Researched (Spanish market, qualitative, 23 Nov 2026)

These come from the opportunity matrix in
`docs/reports/2026-11/es-keyword-research.md` §3, in its recommended order.

| # | Topic (es) | Demand evidence | Notes |
|---|---|---|---|
| 1 | Método Loomis para principiantes | Moderate | High app fit. It must have a different job from the face article (method explainer vs step-by-step). It can partly reuse the 9 stages; new diagrams need a drawing review. |
| 2 | Cómo aprender a dibujar desde cero | Moderate (low Trends) | Hub article for January 2027. Needs new images. |
| 3 | Apps para aprender a dibujar | Moderate: "+150%" relative rise (Trends, a signal, not volume) | Best conversion potential. It can only be written honestly after hands-on testing of competing apps. |
| 4 | Cómo dibujar una cara desde una foto | Weak (one autocomplete variant) | Direct product fit. |
| 5 | Plan de práctica / cómo practicar dibujo | Weak | Supports repeat use. |
| 6 | Cómo dibujar ojos realistas | Moderate, results lean toward anime | Needs original eye-stage images. |
| 7 | Cómo dibujar una nariz | Moderate | Needs original images. |

### Research recommendations: US / English (2026-12-01, NOT approved)

**These are research recommendations, not approved publications.**
- Nothing below is scheduled until the owner approves it.
- Evidence, sources and limits: `docs/research/US-SEO-KEYWORD-RESEARCH-2026-12.md`
  and `docs/research/us-seo-keywords-2026-12.csv` (70 keywords), on branch
  `research/us-seo-keywords-2026-12`.
- **Evidence used:**
  - Google Autocomplete, Google SERPs and Google Trends (two relative
    comparison sets).
  - **Semrush Free (US database), observed 2026-12-01:** looked up by hand by
    the owner. These are estimates, not exact Google counts. Volume and KD
    exist only where shown; everything else is unavailable.
- **Revised on 2026-12-01 with the Semrush data:**
  - the Loomis explainer moved from #3 to #2;
  - the photo article moved from #2 to #3 and now targets "how to sketch a
    face from a photo";
  - hair and nose are provisional until they are looked up.

| # | Proposed article | Primary query | Semrush US (vol / KD) | Proposed URL | Images | Evidence | Status |
|---|---|---|---|---|---|---|---|
| 1 | How to Draw a Realistic Eye in Pencil, Step by Step | how to draw a realistic eye | 2,400 / 26 % | `/blog/how-to-draw-a-realistic-eye` (English edition of the existing ja entry) | V2 eye set exists; owner must confirm its provenance | Images favor step sheets; RapidFireArt and YouTube lead | Recommendation, not approved |
| 2 | The Loomis Method: How to Construct the Head from Any Angle (was #3) | loomis method | 12,100 / 38 % (+ loomis method drawing 1,300 / 36 %, loomis head method 880 / 37 %, loomis method head 720 / 21 %) | `/blog/loomis-method` | New construction diagrams needed | Largest demand found. Owns informational Loomis intent; the face article keeps the worked steps, "loomis method step by step" (260 / 24 %) and "for beginners" (report §8.0) | Recommendation, not approved |
| 3 | How to Sketch a Face from a Photo (pencil) (was #2) | how to sketch a face from a photo | 260 / 18 % (+ portrait from a photo 90 / 26 %) | `/blog/how-to-sketch-a-face-from-a-photo` | New V2 set + publishable, rights-cleared photo needed | Best product fit, lowest KD, but small volume; old or thin pages rank (artbeniwal 2020, annabregman) | Recommendation, not approved |
| 4 | How to Draw Realistic Hair with Pencil | how to draw realistic hair | not looked up | `/blog/how-to-draw-realistic-hair` | Hair-focused V2 stages needed | Personal sites rank. **Provisional:** look it up in Semrush first | Recommendation, not approved |
| 5 | How to Draw a Realistic Nose | how to draw a realistic nose | not looked up | `/blog/how-to-draw-a-nose` | V2 nose stages needed | Video-led web results; Images opportunity. **Provisional:** look it up in Semrush first | Recommendation, not approved |

**Later candidates:** how to practice drawing faces; face-drawing mistakes
("why do my drawings look flat"); 3/4-view face; realistic lips; realistic
cat face (Animal Drawing style, iPhone/iPad).

**Avoid:**
- "photo to sketch" / "turn photo into drawing" (AI-converter intent);
- "how to draw eyes" (anime-led);
- "drawing app" (canvas apps);
- "loomis method pdf";
- an app comparison without hands-on testing (standards §4).

**Existing face article:** improvements are proposed in the report (§10):
- larger, article-only images and an overview step sheet;
- a proportions section;
- "realistic" wording (Semrush: "how to draw a realistic face step by step",
  880 / KD 31 %);
- internal links. **Not applied:** they need a separate, approved PR.

### Speculative (English, no keyword research yet)

Validate each with Search Console queries, Trends or a keyword tool before
writing. Several rows are now covered by the US research recommendations
above; they stay here as history.

| Topic | Possible URL | Why it fits | What's missing |
|---|---|---|---|
| How to draw a portrait from a photo | `/blog/how-to-draw-a-portrait-from-a-photo` | The app's core capability (photo → guide) | Keyword data; original stage images from a rights-cleared photo |
| Loomis method beginner guide | `/blog/loomis-method` | Explains the method behind the app | Keyword data; must not duplicate the face article |
| How to draw eyes step by step | `/blog/how-to-draw-eyes` | Portrait sub-skill | Keyword data; original stage images |
| Drawing apps comparison | `/blog/best-drawing-apps-for-beginners` (example) | Commercial intent | Keyword data; hands-on testing of each app; a fair, verifiable comparison (no invented features or prices) |
| More animal tutorials (like the turkey) | `/blog/how-to-draw-a-<animal>` | Sketch Steps generates animal stages (iPhone/iPad) | Keyword or seasonal evidence per animal |

### Translations of existing articles

| Article | Languages | Status |
|---|---|---|
| Face article | ja | Draft (see "In progress"). |
| Face article | fr, de | Not started. Each needs a native reviewer before publishing (`docs/i18n.md`, `docs/editorial/standards.md`). |
| Turkey article | any | Not planned (US seasonal topic). |

## Before writing any new article

1. Record the keyword evidence and its date in the article's
   `docs/editorial/<id>/review.md`.
2. Confirm the image origin, and the rights to any reference photo.
3. Never claim the app teaches a specific drawing unless that is true.
4. Add the article to this roadmap and to `docs/SEO-GEO-CHANGELOG.md` when it
   is published.
