# Content roadmap

Last updated: 2026-12-01 (UTC): English eye and Loomis articles in progress (draft PR).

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

## In progress: English (US)

Topics chosen by the owner on 2026-12-01. Research: PR #20
(`docs/research/US-SEO-KEYWORD-RESEARCH-2026-12.md`, on branch
`research/us-seo-keywords-2026-12`). Branch: `feature/us-eye-loomis-articles`.

| # | Article | URL | Primary query (Semrush US, owner-collected 2026-12-01) | Status |
|---|---|---|---|---|
| 1 | How to Draw a Realistic Eye: Step-by-Step Pencil Tutorial | `/blog/how-to-draw-a-realistic-eye` (English version of the existing ja entry) | how to draw a realistic eye (2,400 / KD 26 %) | Written with all images, `status: "draft"`. **Open:** the owner must confirm the V2 eye set's source photo and rights; drawing review; English edit (`docs/editorial/how-to-draw-a-realistic-eye/review-en.md`) |
| 2 | What Is the Loomis Method? A Beginner's Guide to Head Construction | `/blog/loomis-method` | loomis method (12,100 / KD 38 %) | Text draft only (`docs/editorial/loomis-method/draft.md`). **Blocked:** six required construction diagrams don't exist yet (`docs/editorial/loomis-method/assets.md`) |

## In progress: English (US), 14–17 Dec 2026

Owner request 2026-12-14. Briefs, artwork plan and blockers:
`docs/editorial/US-ARTICLES-2026-12-14-TO-17-PLAN.md`. Evidence: Google Trends,
US, past 12 months (relative interest only, no volumes). One PR per article.

| Date | Article | URL | Status |
|---|---|---|---|
| Dec 14 | How to Draw a Self Portrait From a Photo | `/blog/how-to-draw-a-self-portrait` | Draft PR (branch `feature/en-self-portrait-from-photo`); drawing review open |
| Dec 15 | How to Draw a Side Profile Step by Step | `/blog/how-to-draw-a-side-profile` (proposed) | Planned; diagrams can come from the head model |
| Dec 16 | How to Draw a Nose Step by Step | `/blog/how-to-draw-a-nose` (proposed) | Planned; **blocked:** shaded pencil stages needed |
| Dec 17 | How to Draw Lips Step by Step | `/blog/how-to-draw-lips` (proposed) | Planned; **blocked:** shaded pencil stages needed |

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

### Speculative (English, no keyword research yet)

Validate each with Search Console queries, Trends or a keyword tool before
writing.

| Topic | Possible URL | Why it fits | What's missing |
|---|---|---|---|
| How to draw a portrait from a photo | `/blog/how-to-draw-a-portrait-from-a-photo` | The app's core capability (photo → guide) | Keyword data; original stage images from a rights-cleared photo |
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
