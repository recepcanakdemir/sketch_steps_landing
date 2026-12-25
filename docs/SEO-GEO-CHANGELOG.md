# SEO / GEO changelog

The newest entry comes first.

**Where the dates come from:**
- commit dates (`git log`, local time);
- PR merge dates (GitHub, UTC).

"Deployed" means merged into `main`, which Vercel deploys to production. Exact
Vercel deploy times (from the GitHub deployment status) are recorded for
releases from 2026-11-25 on.

Add an entry for every change that affects search, metadata, structured data,
indexable content or crawler access.

---

## 2026-12-25: Brazilian Portuguese (`/pt-br`) and Korean (`/ko`) homepages (PR #31)

- **Branch / PR:** `feature/locales-pt-br-ko`, PR #31:
  https://github.com/recepcanakdemir/sketch_steps_landing/pull/31
- **Deployment:** **deployed.** Merge commit `66e2ba6`, merged 2026-12-25
  14:46:35 UTC; Vercel production deployment finished 2026-12-25 14:47:34 UTC.
  Deployed six minutes after PR #30 (2.1.0 product information), so both
  releases share the same day in the PR #29 measurement windows.
- **Korean store badges:** "App Store에서 다운로드하기" (Apple's Korean
  marketing guidelines) and "Google Play에서 다운로드" (Google's Korean badge);
  the Google Play badge's first line is not uppercased in Korean.
- **New indexable URLs:** `https://sketchsteps.app/pt-br` and
  `https://sketchsteps.app/ko`, each with a self-referencing canonical,
  localized title, meta description, Open Graph and share image, and the same
  WebPage + SoftwareApplication JSON-LD as the other homepages (in Portuguese
  and Korean). Both are in the sitemap.
- **hreflang:** all seven homepages now list each other reciprocally
  (`en, es, fr, ja, de, pt-br, ko` + `x-default` = `/`). The other homepages'
  pages are otherwise unchanged.
- **Not indexed:** `/pt-br/blog` and `/ko/blog` exist (language switcher,
  internal links) but are `noindex` and not in the sitemap until a first
  article is published. No existing article was translated.
- **Campaign tokens:** new App Store tokens `web_home_ptbr` and `web_home_ko`
  (blog: `web_blog_ptbr`, `web_blog_ko`). Existing tokens are unchanged. `?s=`
  and the legacy paths still override the page token and still reach Google
  Play as `utm_campaign`; untagged visits keep the plain Play URL, as before.
- **Browser language:** `/` now sends `pt`, `pt-BR` and `ko` browsers to
  `/pt-br` and `/ko` (`pt-PT` stays on English). A stored manual choice still
  wins.
- **Fonts:** Korean pages use system Korean fonts (no new web font on any
  page). The Korean share image uses committed Noto Sans KR subsets.
- **Measurement note:** this adds two hreflang alternates to every existing
  homepage while PR #29 is being measured. Compare the PR #29 windows with
  this deploy date in mind; Brazil and Korea queries should be read
  separately from the existing markets.

---

## 2026-12-25: product information for version 2.1.0 (PR #30)

- **Branch / PR:** `feature/product-info-2-1-0`, PR #30:
  https://github.com/recepcanakdemir/sketch_steps_landing/pull/30
  Base: `main` at `7849b55` (PR #29, homepage GEO, deployed 2026-12-23).
- **Deployment:** **deployed.** Merge commit `10bd1fc`, merged 2026-12-25
  14:40:31 UTC; Vercel production deployment finished 2026-12-25 14:41:25 UTC.
  The owner confirmed commercial usage rights for the six images that show
  people before the merge.
- **Why a separate entry:** PR #29 is being measured at T+7 (window ends
  2026-12-30), T+14 (2027-01-06) and T+28 (2027-01-20). When this branch is
  deployed, record its deploy date (UTC) here so its effect can be told apart
  from PR #29 in the analysis.
- **Unchanged:** H1, hero heading, hero description, hero layout and store
  buttons, the article section, titles, meta descriptions, OG
  text, canonicals, hreflang, robots, sitemap, campaign tokens, Play referrer
  logic, scripts.
- **Changed (all five homepages, plus the noindex `/instagram` and `/tiktok`
  copies):**
  - product copy: 9 or 16 steps in most styles (Digital Clean Portrait: 9),
    the 2.1 styles (Anime, Objects, Cars, Couple; 9 or 16 steps), free
    tutorials described as portraits, anime, couples and animals, Animal Drawing without an
    iPhone-only label, free tutorials marked iPhone/iPad only, session
    photo/video, Android 7.0+, 15 Android languages, fuller tracing, pricing
    and platform FAQs in es/fr/de/ja; the Android FAQ (all five) says some
    features differ and that buying needs no Sketch Steps account; the
    English account FAQ no longer says Android needs Google sign-in to buy
    (owner-confirmed; privacy policies unchanged);
  - hero feature badge: the third badge "Free tutorials" (and its four
    translations) is now "Anime" (ja: アニメ), because free ready-made
    tutorials are iPhone/iPad only and the hero speaks to Android users too.
    Visible hero text changed, so note this deploy in the T+14/T+28 analysis;
  - SoftwareApplication JSON-LD: `operatingSystem` and `featureList`.
  - screenshots (third local commit): `home.jpg`, `choose-style.jpg` and
    `free-tutorials.jpg` replaced (as `*-2-1.jpg`) with owner-provided iOS 2.1.0 screens;
    new `choose-steps-2-1.jpg` (16-step choice) replaces the home screen in the
    app gallery (caption "9 or 16 steps"); localized alt text and the How it
    works step 2 examples (Couple, Anime) updated; `my-gallery.jpg` left
    pending (the 2.1.0 gallery screenshots show celebrities and failed
    generations). The new screens use new file names ending in `-2-1`
    (`home-2-1.jpg` etc.) so cached copies of the old screens can't be served;
  - "What would you like to draw?" strip (Option C, owner-approved
    2026-12-24): new section `#drawing-styles` between the interactive
    portrait demo and Features. Six tiles (Portraits, Anime, Couples,
    Animals, Objects, Cars), each the real final step of an iOS 2.1.0
    tutorial (Anime: the Color look); localized H2, lead and alt text; not
    links. App gallery: the two duplicate portrait screens and the Tracing
    Studio anime screen are replaced by Couple (16 steps), Anime Pencil (16
    steps) and Car (9 steps) "Choose a look" screens. Gallery order:
    portrait, Anime Pencil, Couple, dog (9 steps), Car, Trace AI last
    (tracing stays secondary). Tiles: 120 px on desktop (one row), a
    3×2 grid on mobile so all six styles show without scrolling. Page structure and
    length change (about +280 px on mobile): note it in the analysis;
  - punctuation: the em dash in the English Features lead and three spaced
    en dashes in German body copy rewritten with commas, a colon or a full
    stop (the German hero H1 keeps its dash for now);
  - purchase wording: "You can buy without signing up." (EN account FAQ,
    ES/DE/FR/JA Android FAQ).
- Sources: App Store and Google Play listings, version 2.1.0, checked
  2026-12-23 and 2026-12-24. Verified list: `docs/editorial/standards.md` §4.

## 2026-12-01: English realistic-eye article and Loomis explainer prepared (draft PR, not deployed)

- **Branch:** `feature/us-eye-loomis-articles` (Draft PR). **Nothing is
  published:** the English eye translation has `status: "draft"`, and the
  Loomis article is a text draft in `docs/editorial/loomis-method/`.
- **The live site is unchanged.**
  - The Japanese eye page renders the same images and has no hreflang
    alternates until the English version is published.
  - The sitemap stays at 17 URLs.
- **New images (not yet referenced by a published page):**
  - the labeled 9-step eye overview (2042×2432);
  - the English eye social card (1200×630).
- **Checked in a temporary local build with the English eye article set to
  published (not committed):**
  - `index, follow`, self-canonical;
  - hreflang en / ja / x-default, reciprocal on the ja page;
  - BlogPosting image = hero + social card;
  - og:image and twitter:image = the English card;
  - 18 sitemap URLs;
  - check-seo: no issues;
  - 375 px: no overflow, 11 figures loaded.

## 2026-11-29: Japanese articles set to published (PR #19, not yet deployed)

- **Branch / PR:** `feature/ja-face-article`, PR #19. It is marked ready for
  review; the teammate approves and merges. **Not deployed.**
- **When merged and deployed:**
  - `/ja/blog/kao-no-kakikata` and `/ja/blog/riaru-na-me-no-kakikata` go
    live (publishedAt 2026-11-29; update it if the deploy happens on a later
    day);
  - `/ja/blog` becomes indexable;
  - the sitemap goes from 14 to 17 URLs;
  - the en/es face pages gain `hreflang="ja"`.
- **What changed since the draft entry below:**
  - a Japanese editorial pass on both articles;
  - drawing descriptions corrected against the images: face step-5
    eyebrows, guide-line tilt in steps 2–4, the step-7/8 changes; the eye
    step-1 circle is the iris guide, not the eyeball;
  - the eye step-1 image renamed to `…-iris-circle.jpg`;
  - the two articles now link to each other;
  - the eye article moved from `drafts.ts` to `index.ts`.
- **Checked:**
  - tsc, ESLint, the build and `check-seo.py` (no issues);
  - canonical, hreflang, BlogPosting, BreadcrumbList and the social images;
  - mobile at 375 px.
- **Open:** native Japanese and professional drawing-accuracy reviews (not
  done; AI-assisted editorial pass only), and the product-feature review.

## 2026-11-29: Japanese drafts with Sketch Steps V2 images (not deployed)

- **Branch:** `feature/ja-face-article` (Draft PR, not merged).
- **Deployment:** **none.** Both articles are drafts; production output is
  unchanged (sitemap 14 URLs, no Japanese article built, no `ja` hreflang
  on the en/es pages).

**What changed:**
- **Face article, Japanese** (`/ja/blog/kao-no-kakikata`, draft): rewritten
  for the owner's nine Sketch Steps V2 face stages. New images in
  `public/blog/kao-no-kakikata/`, a 3×3 overview, Japanese alt text and a
  new social card. The old placeholder card in
  `public/blog/how-to-draw-a-face/` was removed.
- **New article: リアルな目の描き方** (`/ja/blog/riaru-na-me-no-kakikata`,
  Japanese only, draft in `content/blog/drafts.ts`): nine Sketch Steps V2
  eye stages, an overview, Japanese alt text, a social card and one CTA.
- **Source uploads** preserved with sha256 in
  `assets/blog-source/2026-11-ja-v2/` (not served).
- **Social cards:** `scripts/blog-og-ja-v2.mjs` builds them from four real
  stages each.
- **Font subset:** the M PLUS Rounded 1c subset (used by the social cards)
  was regenerated. `scripts/subset-og-font.py` now also includes the blog
  card titles (`BLOG_CARD_TITLES`); the committed subset had fallen behind
  `messages/ja.json`. It adds 以彩掲木水炭異目課載降 and drops 種類.

**Checked** in a simulated publication build (reverted):
- lang, canonical and hreflang (face en/es/ja + x-default; eye none);
- BlogPosting, BreadcrumbList, og:image and twitter:image;
- sitemap 17 URLs; cross-links;
- `scripts/check-seo.py`: no issues;
- mobile at 375 px.

Details in each article's `review.md`.

**Open:** native Japanese, drawing accuracy, illustration consistency,
product-feature reviews and owner approval, for both articles.

---

## 2026-11-25: Post-release documentation update

- **What:** `CLAUDE.md`, `docs/SEO-GEO-STATUS.md`, this changelog,
  `docs/CONTENT-ROADMAP.md` and the face article review notes now describe
  PR #17 as merged and deployed, with the verified production details.
  Documentation only.

## 2026-11-25: Release: portrait homepage, Spanish face article, project docs

- **Branch / PR:** `release/seo-geo-es-loomis`. It merges
  `feature/geo-homepage-facts` and `feature/es-content-seo` into `main` at
  59b6e15, plus final commits. PR #17:
  https://github.com/recepcanakdemir/sketch_steps_landing/pull/17
- **Deployment:** **deployed.** Merge commit `0b75f9e`, merged 2026-11-25
  17:59 UTC; Vercel production deployment finished 2026-11-25 18:00 UTC
  (2026-11-26 01:00 Vietnam time). Live on https://sketchsteps.app.

**What changed:**
- **Homepage (all languages):**
  - H1 "Learn to Draw Portraits, Step by Step." (es, fr, de, ja aligned).
  - Hero label "Turn your photos into step-by-step drawing guides" (es, fr,
    de, ja aligned).
  - Includes the GEO homepage work (next entry).
- **Spanish face article** `/es/blog/como-dibujar-una-cara` published,
  `publishedAt` 2026-11-25. Reciprocal hreflang en ↔ es and `/es/blog` become
  indexable.
- **English face article:** four line-position corrections (from 9441afa)
  ship with `updatedAt` 2026-11-25.
- **Glossary:** the Spanish entry for "eye-level guide" corrected to "a
  little below the middle of the circle".
- **Tooling:** new `scripts/check-seo.py`.
- **Documentation:**
  - new: `CLAUDE.md`, `docs/SEO-GEO-STATUS.md`, this changelog,
    `docs/CONTENT-ROADMAP.md`, `docs/DEPLOYMENT-CHECKLIST.md`;
  - reports copied into `docs/reports/2026-11/`.

**Why:**
- Owner-approved positioning (portraits, photo → guide).
- Spanish content for Spain and Mexico.
- Accuracy fixes found by measuring the step images.
- Documentation, so other developers' Claude Code sessions can continue the
  work.

**Validation (release build):**
- `tsc`, `eslint --max-warnings=0` and `next build` pass.
- `check-seo.py`: no issues. Sitemap has 14 URLs; hreflang is reciprocal; all
  JSON-LD parses.
- Spanish article: title, canonical, `og:locale` es_ES, Spanish social image,
  BlogPosting (`inLanguage` es), BreadcrumbList (Inicio › Blog › …), nine
  Spanish step alts.
- Mobile at 375–1280 px in all five languages: hero label on one line, no
  horizontal scroll.

**Dates:** deployed on 2026-11-25 (UTC), so the Spanish `publishedAt` and
English `updatedAt` (both 2026-11-25) match the release date. The English
`publishedAt` stays 2026-11-18.

**Production verification (live site, 2026-11-25 UTC):**
- All five homepages, `/blog`, `/es/blog` and the three articles return 200;
  the Spanish article is `index, follow`.
- Sitemap: 14 URLs, each live, indexable and self-canonical.
- `check-seo.py` on the live HTML: canonical and hreflang correct (face
  article en ↔ es + x-default; turkey none; homepages all five languages).
- New homepage text live in all five languages; no Google tag on any page.
- Google Rich Results Test: passed with only optional warnings (article dates
  without a time zone; homepage `aggregateRating` missing, deliberately).
- `CLAUDE.md` and the SEO/GEO docs are on `main`.

**Still open:** www HTTPS redirect, native-language reviews, drawing-accuracy
review, Search Console indexing checks, Bing Webmaster Tools submission
(`SEO-GEO-STATUS.md` §7).

## 2026-11-24: GEO homepage facts (feature/geo-homepage-facts)

- **Commits:** f64f68f, eab7b71 (2026-11-24).
- **Deployment:** deployed with the 2026-11-25 release (PR #17, `0b75f9e`).

**What changed:**
- **English homepage:** portrait H1.
- **Copy:** "screens are from the iPhone app" notes; Trace AI described with
  examples instead of "six effects"; Tracing Studio card names both tracing
  modes.
- **FAQ** rebuilt (8 questions): devices, free vs paid, tracing, account,
  photos.
- **Facts line** under the final CTA (free download, in-app purchases, iOS 18+
  on iPhone/iPad, Android).
- **Meta, Open Graph and Twitter text:** removed "instantly" and "faster".
- **Structured data:**
  - WebPage node;
  - SoftwareApplication `operatingSystem` "iOS 18+, Android";
  - `featureList` (English only);
  - offer description without prices.
- **es, fr, de, ja:** the same factual fixes (platform notes, facts line, no
  "six effects", no "instantly").

**Why:** the GEO audit. AI assistants and search engines quote homepage facts,
so every claim must match the store listings and the privacy policies.

**Validation:**
- `tsc`, ESLint and the build pass.
- All 17 built pages checked: one H1, self canonicals, reciprocal hreflang,
  JSON-LD parses, WebPage name and description equal the title and meta
  description.
- Mobile at 375 px.

**Sources:**
- App Store lookup and listing;
- Google Play listing;
- the iOS and Android privacy policies;
- iOS app screenshots;
- all checked 2026-11-24 (`docs/reports/2026-11/geo-homepage-change-report.md`).

## 2026-11-24: GEO audit and implementation plan (no code)

- **What:** an audit of crawler access, rendering, metadata, structured data,
  sitemap, www and measurement, plus a prioritized plan.
- **Reports:** `docs/reports/2026-11/geo-audit.md` and
  `geo-implementation-plan.md`.
- **Main findings:**
  - www TLS error;
  - GSC and Bing need confirming;
  - missing WebPage node;
  - no unsupported claims allowed in homepage copy.
- An earlier note in the audit claimed an extra DNS A record. That was wrong
  and was corrected the same day.

## 2026-11-24: English turkey article published (PR #16)

- **Commits:** e9466b9 (draft), 89d5a30, a5a0018. Squash-merged as 59b6e15 on
  **2026-11-25** (UTC).
- **Deployment:** deployed. Live with `index, follow` (verified 2026-11-25).

**What changed:**
- **New article** `/blog/how-to-draw-a-turkey`:
  - nine pencil stages generated by Sketch Steps (origin confirmed by the
    owner and disclosed in the intro);
  - SEO title "How to Draw a Turkey Step by Step (Realistic Pencil)";
  - BlogPosting and BreadcrumbList; 1200×630 social image built from steps 3,
    6 and 9.
- **Sitemap:** 11 → 12 URLs.

**Validation:**
- `tsc`, ESLint and the build pass.
- Built-page checks: canonical, OG and Twitter tags, JSON-LD, alt text,
  sitemap.
- Mobile image delivery tested.
- The 2× upscale test was rejected, so the original files were kept.

**Note:** `publishedAt` is 2026-11-24 but the merge is dated 2026-11-25. See
`SEO-GEO-STATUS.md` §6.

## 2026-11-23 – 2026-11-24: Spanish localization of the face article (feature/es-content-seo)

- **Commits:**
  - 8f65a12 (2026-11-23): Spanish draft;
  - 85a2225 (2026-11-24): wording and line-position fixes;
  - 9441afa (2026-11-24): English corrections.
- **Deployment:** deployed with the 2026-11-25 release (PR #17, `0b75f9e`).

**What changed:**
- **Spanish draft** `content/blog/how-to-draw-a-face/es.ts`:
  - Spanish social image;
  - font subsets extended for Spanish characters;
  - blog support for draft translations of published articles;
  - Spanish editorial standards and glossary (`docs/editorial/standards.md`
    §8).
- **Measurements** of the step images: the step-2 line sits about 58% down
  the circle, and the eye line about 45% down the head. These led to four
  corrections in both languages.

**Research:** Spanish keyword research (Trends, autocomplete; no volumes):
`docs/reports/2026-11/es-keyword-research.md`.

**Validation:**
- `tsc`, ESLint, the production build and the draft-preview build pass.
- Simulated publication: reciprocal hreflang, sitemap entries, JSON-LD.

## 2026-11-18: English face article published (PR #15)

- **Branch:** `feat/publish-how-to-draw-a-face`, merged 2026-11-18.
- **Deployment:** deployed.

**What changed:**
- `/blog/how-to-draw-a-face` ("How to Draw a Face Step by Step (Loomis
  Method)"):
  - nine stages generated by Sketch Steps from a portrait photo (disclosed);
  - BlogPosting and BreadcrumbList;
  - social image from steps 1, 4, 6 and 9.
- `/blog` becomes indexable.

**Validation:** pre-review in `docs/editorial/how-to-draw-a-face/review.md`.
The owner approved publication; the drawing review is still open.

## 2026-11-18: Social image function size fix (PR #12)

- **Commit:** 1a7e158, merged 2026-11-18.
- **Deployment:** deployed.
- **What changed:** the build cache and repo files were kept out of the
  social-image function, which had gone over Vercel's 250 MB limit.
- **Why:** production deploys were failing.

## 2026-11-17 – 2026-11-18: Sketch Steps 2.0, multilingual site, technical SEO and blog (PR #11)

- **Branch:** `feature/seo-geo-blog`, merged 2026-11-18 (89170b2).
- **Deployment:** deployed.
- **Commits:**
  - faa01b3: technical SEO foundation (metadata, canonical, sitemap, robots,
    JSON-LD);
  - 9c98068: multilingual routing;
  - 27f35d4, 645ec64, 8edb5cb, ded04ba: es, fr, ja and de homepages with SEO;
  - bba71d4, 1032c38: 2.0 redesign;
  - 251756c, 6045708: language switcher and browser-language detection;
  - ecac220: GA4 with consent;
  - b5bf35c: blog infrastructure;
  - 6be48ab: first article draft;
  - f57d7f1: GA4 off at launch.
- **Why:**
  - multilingual reach (es, fr, ja, de);
  - a crawlable, structured site;
  - a blog for original tutorials.
- **Validation:** handoff notes in `docs/release-review.md` (historical).

## Earlier

PRs #1–#10 (2026-06-20 to 2026-11-11):
- Vercel Web Analytics (#1);
- privacy policies (#2–#4, #7–#9);
- landing refresh (#5);
- account deletion (#6);
- support page (#10).

These are not SEO changes; they are listed for completeness.
