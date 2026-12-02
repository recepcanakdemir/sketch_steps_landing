# English eye and Loomis articles: internal links and publishing blockers

- **Date:** 2026-12-01; updated 2026-12-02 (Loomis diagrams frozen, L8
  made, article in code).
- **Status (2026-12-02):** both articles approved by the owner and set to
  `status: "published"`, `publishedAt: "2026-12-02"` on PR #21. They go
  live when the teammate merges (Vercel deploys main). Links 1.1–1.3 and 1.6
  are in place.
- **Related files:**
  - the GEO review: `GEO-CHECKLIST-2026-12.md`;
  - the image SEO review: `IMAGE-SEO-CHECKLIST-2026-12.md`.

## 1. Internal links (approved for preparation by the owner, 2026-12-01)

**Why most links wait for publication:** the build rejects in-text
`/blog/…` links to unpublished articles (`lib/blog/index.ts`). So:
- the homepage link is implemented now and appears **automatically** once
  its target is published;
- the two edits to the live face tutorial are written out below, to apply
  in the commit that publishes their target.

### 1.1 Homepage FAQ → Loomis explainer (implemented, gated)

- **Code:**
  - `lib/blog/index.ts` → `publishedArticleHref(locale, articleId)`. It
    returns the link only for a **published, indexable** translation, never
    a draft or fixture.
  - `components/home/closing-sections.tsx`: a FAQ item may name an
    `article` and a `more` text. The link is rendered after the answer only
    while that article is published in the page's language.
  - `messages/en.json`, FAQ "What is the Loomis Method?":
    `"article": "loomis-method"`, `"more": "Read the full guide to the Loomis
    method."`
  - No other language gets the link. The explainer is English-only.
- **Today:** the article isn't published, so **the homepage renders exactly
  as before** (built and checked: no link text on `/`, `/es`, `/de`, `/fr`,
  `/ja`).
- **Tested** by temporarily pointing the item at the published face tutorial
  and rebuilding:
  - the link rendered on `/` only, as a normal `<a href="/blog/how-to-draw-a-face">`
    in the server HTML;
  - then reverted.
- **On the day the Loomis article is published,** the link appears with no
  further change.
- **This is still a homepage code change.** It is in the PR for review like
  everything else.

### 1.2 Face tutorial → realistic eye (apply when the eye article is published)

- **File:** `content/blog/how-to-draw-a-face/index.ts`, English, **Step 6**.
- **Where:** after the paragraph that begins "Now the eyes go in, along the
  eye-level guideline…", add one paragraph:

> For a close-up of the eye itself, from the iris circle to the lashes, see
> [how to draw a realistic eye](/blog/how-to-draw-a-realistic-eye).

- **Without this edit,** the face tutorial's "Related articles" block already
  lists the eye article automatically (same category, `portraits`).
- **The in-text link is the stronger signal:** it sits where a reader asks
  "how do I draw the eye properly?".

### 1.3 Face tutorial → Loomis explainer (apply when the Loomis article is published)

- **File:** same, English, section **"The Loomis method in a nutshell"**.
- **Where:** after its last paragraph ("Why bother? Because proportions are
  easiest to fix…"), add:

> For the whole construction, including the side planes, the jaw and how to
> draw the head at an angle, see [what the Loomis method is and how it
> works](/blog/loomis-method).

### 1.4 Already in place

| Link | Where |
|---|---|
| Eye → face tutorial | Eye article, "How to practice", plus `related` |
| Loomis → face tutorial, Loomis → eye | Loomis draft, "See the method in a full drawing" |
| Blog index → both | Automatic on publication |
| Header and footer → blog | Every page |

### 1.5 Notes for the live-article edits (1.2 and 1.3)

- They are edits to a live article. Set the face tutorial's `updatedAt` to
  the deploy date, following the site's convention for content changes.
- Check that the face tutorial's Loomis wording matches the explainer. It
  does today:
  - brow line across the middle of the ball;
  - thirds;
  - eyes about halfway between the top of the skull and the chin.

### 1.6 Loomis explainer → realistic eye (apply when the eye article is live)

- **Why it isn't in the code now:** the build rejects links to unpublished
  articles, and the English eye article is a draft. The sentence is in
  `loomis-method/draft.md` but left out of `content/blog/loomis-method/index.ts`.
- **File:** `content/blog/loomis-method/index.ts`, section "See the method
  in a full drawing", end of the first paragraph ("…and ends with shading."),
  add:

> When you know [how to draw a realistic eye](/blog/how-to-draw-a-realistic-eye),
> you can place it into the construction.

- If the eye article is live before the Loomis article is published, add it
  in the same change that publishes Loomis.

## 2. Android (resolved 2026-12-01)

- **Verified:** the Google Play listing `com.sketchsteps.app` is public with
  an Install button.
- The homepage's Android claims match the listing.
- **Record:** `docs/SEO-GEO-STATUS.md` §6, item 1. `CLAUDE.md` §1 is updated.
- No homepage change was needed or made.
- Feature parity is not assumed.

## 3. Remaining blockers before publishing

### How to Draw a Realistic Eye (English)

| # | Blocker | Owner | Notes |
|---|---|---|---|
| E1 | **Source photo and publication rights** of the V2 eye stages | Owner | Also applies to the live Japanese page |
| E2 | **Drawing-accuracy review** by a person who draws | Reviewer (to be named) | Includes the step-2 "eye socket" reading |
| E3 | **English edit** by a person | Editor (to be named) | Standards §1 |
| E4 | Publish: `status: "published"`, `publishedAt` = deploy date (UTC); tsc, ESLint, build, `check-seo.py` (18 URLs) | Developer | `how-to-draw-a-realistic-eye/review-en.md` |
| E5 | Teammate review and merge of PR #21 | Teammate | — |
| — | Optional, not blocking: higher-resolution step images | Owner | Image SEO issue 2 |

### What Is the Loomis Method? (English)

| # | Blocker | Owner | Notes |
|---|---|---|---|
| L1 | ~~Diagrams L1–L6 produced~~ | Team | **Done 2026-12-02:** visual design of L1–L7b, the L6 hero and the social card approved by the owner and frozen by checksum (`assets/blog-source/2026-12-loomis/frozen.sha256`); L5 checked and its neck join corrected. Drawing review still open (L3) |
| L2 | ~~L7 production decision~~ | Owner | **Resolved 2026-12-01:** script candidates are kept for the final illustrations; redrawn only for a clear problem found in the drawing review |
| L3 | **Drawing review** of every diagram (L1–L8, social card), recorded in `loomis-method/review.md` | Reviewer (to be named) | Includes the documented approximations: jaw corner, far cheek, nose wedge, profile face line, neck. A change after review means a new frozen checksum and a rebuilt L8 |
| L4 | **Credit line** wording, from who actually made the diagrams | Owner | `diagram-specs.md` §4 |
| L5 | ~~L8 overview and the social card~~ | Developer | **Done 2026-12-02:** `scripts/loomis-overview.py` (scaled down only, checks the frozen checksums) and the og card from the L6 hero |
| L6 | ~~Move the text into code~~ | Developer | **Done 2026-12-02:** `content/blog/loomis-method/index.ts` (draft, in `drafts.ts`), images in `public/blog/loomis-method/`, alt text and captions from the final diagrams. Verified: tsc, ESLint, production build, `check-seo.py`, draft preview on desktop and mobile, and a temporary published build (HTML, JSON-LD, sitemap) |
| L7 | **English edit** by a person | Editor | — |
| L8 | **The eye article published first**, then add its link (§1.6) | — | The sentence is left out of the code for now, so Loomis no longer depends on the eye article to build |
| L9 | Teammate review and merge | Teammate | — |

### 3.0 Publication approval (2026-12-02)

The owner approved both articles for publication, reviewed and approved all
illustrations, and confirmed the team's rights to them. Status of every
blocker:

| # | Status |
|---|---|
| E1 rights | Illustrations confirmed by the owner. **Flagged:** the eye set's source photo (if one was used) is still undocumented (`review-en.md`) |
| E2, L3 drawing review | Approved by the owner (own review) |
| E3, L7 English edit | Final AI-assisted editorial review done 2026-12-02; no separate native human edit recorded |
| E4 publish steps | Done: status, `publishedAt`, Loomis moved from `drafts.ts` to `index.ts` |
| L4 credit line | Not added; optional later |
| L8 eye first + §1.6 | Both publish together; the eye link is in the Loomis text |
| E5, L9 merge | **Teammate.** If the merge is not on 2026-12-02 (UTC), set both `publishedAt` (and the face tutorial's `updatedAt`) to the merge day |

### 3.1 Ready for editorial and publication review (2026-12-02, earlier)

| | Realistic eye (English) | Loomis method (English) |
|---|---|---|
| Text to review | `content/blog/how-to-draw-a-realistic-eye/en.ts` | `content/blog/loomis-method/index.ts` (the code is now the working copy; `loomis-method/draft.md` keeps the editor notes) |
| Read it rendered | Local draft preview (below) at `/blog/how-to-draw-a-realistic-eye` | Local draft preview at `/blog/loomis-method` |
| Images | Nine V2 stages, overview, social card: in place | L1–L8, hero, social card: in place; visual design frozen |
| Automated checks (2026-12-02) | tsc, ESLint, build, `check-seo.py`: pass | Same: pass; desktop and mobile checked |
| Still open, people | E1 photo rights (owner), E2 drawing review, E3 English edit | L3 drawing review, L4 credit line, L7 English edit |
| Still open, process | E4 publish steps, E5 merge | L8 eye first + §1.6 link, publish steps (`status`, `publishedAt`, move from `drafts.ts` to `index.ts`), L9 merge |

**Local draft preview** (never on Vercel or CI):

```bash
BLOG_DRAFT_PREVIEW=1 npx next build && BLOG_DRAFT_PREVIEW=1 npx next start -p 3000
```

**Reviewers, please record results** in
`how-to-draw-a-realistic-eye/review-en.md` and `loomis-method/review.md`. A
row stays open until it has a name, a date and a result.

### After publishing (not blockers)

- Apply link edits 1.2 and 1.3. The homepage link (1.1) appears by itself.
- Search Console and Bing: inspect both URLs and request indexing.
- Start the monthly measurement routine (`GEO-CHECKLIST-2026-12.md` §7.2).
- Site-wide, separate from these articles: fix `www` HTTPS (308 to the
  apex).
