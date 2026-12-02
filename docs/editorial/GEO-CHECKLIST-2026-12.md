# GEO review: English eye and Loomis articles (2026-12-01)

**Scope:**
- `/blog/how-to-draw-a-realistic-eye`: English draft, in code.
- `/blog/loomis-method`: English draft, in code since 2026-12-02
  (`content/blog/loomis-method/index.ts`).
- How both relate to the homepage and the live face tutorial.

**Goal:** make the pages clear, accurate and easy to quote for AI-powered
search and answer systems (ChatGPT, Gemini, Perplexity, Google AI Overviews
and AI Mode), without writing for machines instead of readers.

**What this review is not:** a promise.
- Nothing here can make an AI system cite, recommend or rank these pages.
- The best we can do is be crawlable, correct, clear and genuinely useful.

**Evidence labels used below:**
- **Verified:** checked on 2026-12-01; the method is stated.
- **Repo:** true of the code in this branch; not yet seen in production
  because the pages are unpublished.
- **Assumption:** a reasonable belief about how AI systems behave. It is
  **not proven**, and none of the work depends on it being true.

---

## 1. Technical access (requirement 9)

| Check | Status | Evidence |
|---|---|---|
| robots.txt allows every crawler | **Verified** | Live `https://sketchsteps.app/robots.txt`: `User-Agent: * / Allow: /`, plus the sitemap. Source `app/robots.ts`. **Not changed** |
| AI and search user agents aren't blocked | **Verified (limited)** | GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot, Googlebot and bingbot user agents all got **200** on `/`, `/blog/how-to-draw-a-face` and `/ja/blog/riaru-na-me-no-kakikata`. `/blog/how-to-draw-a-realistic-eye` returned **404**, which is expected while it's a draft. *Limit:* this tests the user-agent string only. It can't show whether a firewall treats the real crawler IPs differently |
| Educational content is in server-rendered HTML | **Verified** for the live face tutorial (curl, no JavaScript: H1, all H2s, JSON-LD present). **Verified** for the eye article in a temporary published build (`IMAGE-SEO-CHECKLIST-2026-12.md` #8: all text and 11 images in the HTML). **Verified** for Loomis on 2026-12-02 in a temporary published build: H1, all 10 H2s, 5 H3s, every diagram and its alt text are in the static HTML |
| Drafts are not indexable | **Repo** | Drafts render only with `BLOG_DRAFT_PREVIEW=1` (local). They're absent from the sitemap and hreflang |
| `www.sketchsteps.app` | **Verified broken** | HTTPS fails (certificate doesn't cover www; curl exit 60). Known since November (`docs/SEO-GEO-STATUS.md`, P1). A link or citation to `www…` fails. Fix in Vercel: 308 to the apex. **Not part of this PR** |
| Google's position on AI features | **Verified (docs)** | Google's "AI features and your website" page says AI Overviews and AI Mode have no extra technical requirements beyond normal Search eligibility (indexed, eligible for a snippet). Their traffic is counted in Search Console's Web totals |

## 2. Structured data (requirement 8)

| Page | Types | Accurate? |
|---|---|---|
| Eye article (temporary published build) | BlogPosting, BreadcrumbList, Organization | **Verified** 2026-12-01. `headline` = H1; `image` = hero + social card; `inLanguage` en; author "Sketch Steps Team" (Organization); `datePublished` set at publication; hreflang en/ja/x-default reciprocal |
| Loomis article (temporary published build) | BlogPosting, BreadcrumbList, Organization | **Verified** 2026-12-02. `headline` = H1; `image` = hero + social card; `inLanguage` en; `datePublished` set at publication; English only, so no hreflang alternates. Draft build: noindex, no sitemap entry |
| Face tutorial (live) | Organization, BlogPosting, BreadcrumbList | **Verified** (live curl) |
| Homepage (live) | Organization, WebSite, WebPage, SoftwareApplication | **Verified** (live curl). See §5 for one fact to confirm |

- **Not added, on purpose:**
  - FAQPage schema;
  - HowTo schema;
  - `aggregateRating` or reviews;
  - `llms.txt`;
  - AI-only pages.
- **Possible addition, not made:** `citation` on the Loomis BlogPosting
  (pointing at the book). It is valid schema.org, but no AI system or Google
  feature is known to use it (**assumption**). The visible "Sources" section
  does the real work.

## 3. Article review (requirements 1–6, 10)

### 3.1 How to Draw a Realistic Eye (en.ts, draft)

| Requirement | Finding | Action |
|---|---|---|
| 1 Direct answers | The first paragraph answers "how do you draw a realistic eye" in one passage: nine stages, in order. Every step's H3 says what to do ("Step 5: Mark the catchlight") | None |
| 2 Concise, accurate concepts | Catchlight, lid thickness, the eyeball under the lids and the white of the eye are each explained where they're used. These are general drawing knowledge with no factual claims to cite. Drawing accuracy still needs the person who reviews drawings (`review-en.md`) | Open: drawing review |
| 3 Descriptive headings | "What you need", "How a real eye is built", "How to draw a realistic eye in 9 steps", "Common mistakes and how to fix them", "How to practice". Natural, with no stuffing | None |
| 4 Facts and sources | No dates, statistics or named methods. The image origin is disclosed in the text ("generated by Sketch Steps … not an artist's sketches"). The **source photo and its rights are unconfirmed** (open owner item) | Owner |
| 5 Product, not advertising | One sentence near the end plus the standard CTA. The product claim (a photo turned into a step-by-step tutorial) matches the homepage. No eye feature, no platform and no Android mention | None |
| 6 Standalone passages | Most steps make sense alone. A few sentences rely on the image ("In this drawing…", "If the eye in the image looks bigger…"). That's acceptable: they describe the figure next to them | Human editor may tighten |
| 10 Value beyond competitors | Competitors (PR #20 §9) show more and larger images (up to 1,200 px). Ours adds an honest stage-by-stage explanation, including where the framing changes, plus a labeled overview. **Weaker:** smaller images (629 px), and the stages are app-generated rather than an artist's demonstration | See §6 |

### 3.2 What Is the Loomis Method? (draft.md)

| Requirement | Finding | Action (in this PR) |
|---|---|---|
| 1 Direct answers | The first paragraph defines the method in two sentences. "Is it good for beginners?" and "Is it outdated?" are answered under question headings (normal sections, not FAQ schema) | None |
| 2 Concise, accurate concepts | Each part (ball, side planes, center line, guidelines, jaw) has its own short section. The rules were checked against the book (`loomis-method/accuracy-review.md`) | Done earlier |
| 3 Descriptive headings | Some headings were vague out of context | **Changed:** "Where the method comes from" → "Who was Andrew Loomis?"; "The idea in one sentence" → "Why the Loomis method works"; "Turning and tilting the head" → "How to draw the head at an angle"; "Common problems…" → "Common Loomis method mistakes" |
| 4 Facts and primary sources | The reviewer note on dates was still open | **Changed:** the origin paragraph now says the rules follow *Drawing the Head and Hands* (1956). The *Fun with a Pencil* link comes from Loomis's own foreword. Added a visible **"Sources"** section with plate numbers. Life dates: Wikipedia (secondary, consistent with the book). The book isn't linked to an online scan; whether to link a public-domain copy is the owner's decision |
| 5 Product, not advertising | One paragraph at the end. The claim ("each portrait tutorial starts with Loomis construction lines…") is from `standards.md` §4 and matches the homepage | None |
| 6 Standalone passages | The book's rules are stated with their units ("mark the same distance below the brow line…") so a quoted passage stays correct. Added a short note that the popular "top and bottom of the side-plane circle" shortcut matches the book only when the circle is drawn about two-thirds of the ball's width | **Changed** |
| 10 Value beyond competitors | Most Loomis tutorials don't cite the book and don't separate the book's rules from later shortcuts. One we read gives the chin position ambiguously. This article does both, and adds two mistake comparisons drawn from the same geometry | — |

## 4. Internal links (requirement 7)

| From → to | Status |
|---|---|
| Homepage → blog | **Verified:** the header and footer link `/blog`. The homepage **does not link the face tutorial** or any article |
| Homepage FAQ "What is the Loomis Method?" → Loomis explainer | **Prepared, gated.** The link renders only once the explainer is published, so the homepage is unchanged today. Built and tested both ways (`US-ARTICLES-PUBLISH-PLAN-2026-12.md` §1.1) |
| Face tutorial → eye article | **Repo:** automatic through "Related articles" (same category) once the eye article is published. A sentence link in the text is optional, as a separate edit to the live article |
| Face tutorial → Loomis explainer | **Recommended** ("why these lines work, and other angles"), as a separate approved edit to the live article |
| Eye article → face tutorial | **Repo:** in the text ("How to practice") and in `related` |
| Loomis → face tutorial and eye article | In the draft text. The eye link only works once the eye article is published (the build rejects links to drafts) |
| Blog index → both | Automatic on publication |

- **Publication order:** eye first, then Loomis, so every in-text link
  resolves on day one.

## 5. Product claims (requirement 5)

| Claim used | Where | Source |
|---|---|---|
| Sketch Steps turns a photo into a step-by-step drawing tutorial | Both articles | Homepage FAQ and `standards.md` §4 |
| Portrait tutorials start with Loomis construction lines and build up to a finished sketch | Loomis | `standards.md` §4 |
| The nine eye stages were generated by Sketch Steps | Eye | `assets/blog-source/2026-11-ja-v2/README.md` |

- **Not claimed anywhere:**
  - a dedicated eye feature;
  - ratings, awards or reviews;
  - prices;
  - any Android-specific or iOS-specific feature.
- **Android: resolved 2026-12-01.**
  - The owner confirmed the Android app was published on Google Play.
  - **Verified:** the listing `com.sketchsteps.app` is public with an Install
    button, and the homepage link resolves to it.
  - The homepage's Android claims match the listing (details in
    `docs/SEO-GEO-STATUS.md` §6, item 1).
  - The Google Play badge in the shared CTA is correct.
  - The articles still make no platform-specific claims. Feature parity is
    not assumed.

## 6. Original content opportunities (requirement 11)

| Opportunity | Article | Why it adds value | Effort |
|---|---|---|---|
| Cross-section diagram: the eyeball, with both lids wrapping it and the lids' thickness | Eye ("How a real eye is built") | It explains *why* the flat-almond mistake happens. Competitors mostly show only front views | One diagram, same style as the Loomis set |
| Larger step images (≥1,000 px) exported from the app | Eye | Closes the size gap with competitors | Depends on the owner having the exports |
| "Book rule vs. common shortcut" comparison: side-plane circle sized to fit vs. not | Loomis | Original and accurate. It answers a real confusion between tutorials | Can reuse the L7 geometry script |
| L1–L6 diagrams and the L8 overview | Loomis | Required anyway. They're original construction sheets | In progress (`diagram-specs.md`) |
| A worked example: the Loomis construction laid over one finished Sketch Steps face stage | Loomis | Connects the theory to a real drawing | Needs the photo-rights answer first |

## 7. Measuring AI referrals and discoverability, without GA4 (requirement 12)

GA4 stays off (`docs/analytics.md`). Everything below uses tools that are
already in place or are dashboards outside the site.

### 7.1 What already works (Repo)

- **ChatGPT referrals:**
  - OpenAI's publisher FAQ says ChatGPT adds `utm_source=chatgpt.com` to
    links it shows.
  - The site's existing attribution (`lib/attribution.ts`, mounted on every
    page via `components/root-document.tsx`) already turns a `utm_source`
    into a Vercel Web Analytics **`Visit`** event with `source` =
    `chatgpt.com`.
  - Store clicks after that visit carry the same source as a
    **`Store click`** event.
  - **No code change is needed.**
- **Other referrers:** Vercel Web Analytics → Referrers. Watch:
  - `chatgpt.com`, `perplexity.ai`, `gemini.google.com`,
    `copilot.microsoft.com`, `claude.ai`.
  - Some apps send no referrer, so their visits show as "direct". The
    referrer counts are therefore a **lower bound**.

### 7.2 After publication: a monthly routine (about 30 minutes)

1. **Indexing:**
   - Search Console → URL Inspection for both URLs;
   - request indexing once;
   - Performance → filter by page: queries, clicks and impressions. AI
     Overview / AI Mode traffic is included in these Web totals, so it can't
     be separated.
   - Repeat in **Bing Webmaster Tools**, which shows Copilot data if that
     report is available on the account.
2. **Referrals:** Vercel Analytics, last 30 days.
   - The pages: views for `/blog/how-to-draw-a-realistic-eye` and
     `/blog/loomis-method`.
   - Referrers: the AI domains above.
   - Custom events: `Visit` where `source` = `chatgpt.com`, and
     `Store click` by source.
3. **Prompt tests:** a fixed set, run logged out or in a fresh session, on
   ChatGPT (search on), Perplexity, Gemini and Google (watch for an AI
   Overview).
   - Record per prompt: date, engine, whether a sketchsteps.app page was
     cited, which URL, and whether the answer was correct.
   - **Answers vary from run to run.** Treat this as a sample, not a metric.
   - Prompts:
     - "What is the Loomis method?"
     - "Where does the nose line go in the Loomis method?"
     - "How do I draw a realistic eye step by step in pencil?"
     - "Why does my eye drawing look flat?"
     - "Is the Loomis method good for beginners?"
     - "Who was Andrew Loomis?"
     - "What app turns a photo into step-by-step drawing lessons?" (product
       prompt; record only what is said, and check it's accurate)
4. **Accuracy watch:** if an AI answer misstates Sketch Steps (platforms,
   price, features), note it and check the homepage facts. Fix the site, not
   the answer.
5. **Crawl check (optional):** Vercel → Logs, filtered by user agent:
   - `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `Perplexity-User`,
     `Googlebot`, `bingbot`;
   - check for requests to the two URLs;
   - log retention is short, so check soon after publication.

**Keep a simple log** (date, numbers, notes) next to
`docs/SEO-GEO-STATUS.md` or in the owner's private sheet.

### 7.3 What we will *not* conclude

- No AI citations in the first weeks doesn't mean failure. Indexing and
  retrieval take time and vary by system.
- A single citation is not a trend.
- Referral counts are a lower bound (missing referrers).

## 8. Assumptions, kept separate (not proven)

| Assumption | Why we act on it anyway | Risk if wrong |
|---|---|---|
| Clear, self-contained paragraphs are more likely to be quoted correctly | Also better for readers who skim | None |
| Citing the primary source helps AI systems trust the page | Required by our own standards anyway | None |
| Original diagrams help AI visibility | They clearly help readers and Google Images | Effort only |
| Question-style headings help matching | Used only where a real reader asks that question | None, with no stuffing |

**Not done, because there's no evidence and they break our rules:**
- `llms.txt`;
- FAQPage schema;
- keyword-repeated Q&A blocks;
- AI-specific pages.

## 9. GEO checklist for PR #21

**Verified now**
- [x] Crawlers allowed by robots.txt (unchanged)
- [x] AI and search user agents get 200 on live pages (user-agent test only)
- [x] Server-rendered text and images (face live; eye in a temporary build)
- [x] BlogPosting / BreadcrumbList accurate for the eye article (temporary build)
- [x] No FAQPage schema, no `llms.txt`, no ratings, no Android claim in the articles
- [x] Product claims match the homepage and `standards.md` §4

**Done in this PR (text)**
- [x] Loomis: question-style headings where natural
- [x] Loomis: primary-source citation and a visible Sources section
- [x] Loomis: note on the side-plane shortcut vs. the book's measurements
- [x] Loomis: construction rules corrected against the book (earlier commit)

**Open before publication**
- [x] Eye: owner confirmed the illustrations' rights (2026-12-02); source photo still undocumented, flagged
- [x] Eye and Loomis: illustrations approved by the owner; final editorial review (AI-assisted) 2026-12-02
- [x] Loomis: diagrams L1–L8 made; visual design approved and frozen (2026-12-02)
- [x] Loomis: diagrams approved by the owner (2026-12-02)
- [x] Loomis: moved into code; JSON-LD, server-rendered HTML and sitemap verified (temporary published build, 2026-12-02)
- [x] Loomis ↔ eye ↔ face links in place; hreflang en↔ja for the eye article verified in the production build (2026-12-02)
- [x] Android availability verified on Google Play; homepage claims consistent (§5)

**After publication**
- [ ] Search Console and Bing: inspect both URLs, request indexing
- [ ] Apply the prepared face-tutorial link edits (publish plan §1.2–1.3); the homepage FAQ link appears automatically
- [ ] Monthly routine in §7.2, with a dated log
- [ ] Separately: fix `www` HTTPS (308 to apex)

## Sources consulted

- Google Search Central, "AI features and your website":
  https://developers.google.com/search/docs/appearance/ai-features
- OpenAI Help Center, "Publishers and developers FAQ" (OAI-SearchBot;
  `utm_source=chatgpt.com`): https://help.openai.com/en/articles/12627856
- Andrew Loomis, *Drawing the Head and Hands* (Viking Press, 1956), via
  `docs/editorial/loomis-method/accuracy-review.md`
- Live checks of sketchsteps.app (robots.txt, user-agent requests, HTML and
  JSON-LD), 2026-12-01
