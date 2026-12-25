# Blog editorial standards

Applies to every article on the Sketch Steps blog. Technical setup (content
files, slugs, SEO fields) is in `docs/blog.md`; this file covers what we write
and how it is checked before publication.

An article is published only when every box below is ticked by a person, and
the reviewers are recorded in the article's review notes.

## 1. Writing

- [ ] Opens with what the reader will draw and what they need, in the first
      two or three sentences. No warm-up paragraph.
- [ ] Natural American English: US spelling ("color", "gray"), inches
      where a size is needed, double quotes.
- [ ] Friendly and direct; second person ("you") for instructions.
- [ ] Sentence length varies; paragraphs are short where the content is a
      sequence of actions.
- [ ] Each instruction can be followed right away: what to draw, where, and
      roughly how big or how light.
- [ ] No filler sentences that only restate the heading.
- [ ] Each step is written for its own content; steps do not all follow the
      same sentence pattern.

Phrases to cut on sight (generic, promotional or empty):

| Avoid | Write instead |
|---|---|
| "In today's world…", "Whether you're a beginner or a pro…" | Start with the task. |
| "Unlock", "master", "dive in", "game-changer", "effortlessly" | Say what the reader does. |
| "Drawing a face can seem daunting, but…" | Name the specific difficulty, then solve it. |
| "In this comprehensive guide…" | Nothing; the headings show the scope. |
| "It's important to note that…" | State the point. |

## 2. Honesty and authorship

- [ ] No first-person experiences ("When I started drawing…"), invented
      artists, quotes, testimonials, credentials or classroom anecdotes.
- [ ] Author is "Sketch Steps Team" (organization). No personal byline
      unless a real person wrote or substantially edited the article and
      agreed to be named.
- [ ] AI assistance is not hidden or disguised. Whether to add a disclosure
      line is decided by the owner before publication.
- [ ] Materials, tools and techniques are only those the team confirmed were
      actually used for the article's drawings.
- [ ] A reference photo appears only after its publication rights are
      confirmed.
- [ ] No statistics, survey results, keyword volumes, rankings or "studies
      show" claims unless a citable public source is linked.
- [ ] No promises about results ("draw a realistic portrait in 10 minutes",
      "guaranteed improvement"). Describe practice, not outcomes.

## 3. Drawing accuracy

- [ ] Every instructional step matches a supplied image, in the same order.
      No step, line or detail that is not visible in the images.
- [ ] Unclear steps are flagged in the review notes, not guessed.
- [ ] Each step explains **what** to draw, **why** it matters, and **how to
      spot and fix** a common mistake, where that adds something.
- [ ] Loomis terms are used accurately and consistently (see glossary).
- [ ] Proportions are described as guidelines ("about", "roughly") that vary
      between faces, never as fixed rules.
- [ ] A team member with drawing experience has checked the instructions
      against the images (named in the review notes).
- [ ] All step images come from one drawing process (no mixing of image
      sets, no app demo images in a hand-drawn sequence).

### Loomis glossary (use these terms, consistently)

| Term | Meaning in our articles |
|---|---|
| Cranium ball | The sphere (drawn as a circle) that stands for the upper skull. |
| Side plane | The flat oval area on the side of the ball, where the sides of the head are "sliced off". |
| Center line | The vertical line down the middle of the face; it follows the head's turn and tilt. |
| Brow line | The horizontal line where the eyebrows sit. |
| Hairline | Top of the face area. |
| Nose line | The line at the bottom of the nose. |
| Chin line | The bottom of the jaw. |
| Facial thirds | Hairline to brow, brow to nose line, nose line to chin: roughly equal in the Loomis method. |
| Jaw line | The line from below the ear to the chin. |

Reviewer note: these definitions must be checked by someone who draws before
the first article is published; correct them here, not per article.

## 4. Claims about Sketch Steps

Only claims that are true in the current app and already stated on the
website may be used. Source of truth: `messages/en.json` (Home) and the store
listings. Currently verified (App Store and Google Play listings, version
2.1.0, checked 2026-12-23):

- Turns a photo into a step-by-step drawing tutorial; portrait tutorials
  start with Loomis construction lines and build up to a finished sketch.
- Steps can be viewed one at a time or as a scrolling list, with the original
  photo alongside.
- **Step counts:** in most styles the user chooses 9 steps, or 16 for more
  detail. The iOS 2.1.0 notes name Paper Portrait, Animal, Anime, Objects and
  Cars; Google Play says "most styles". Say "9 or 16 steps in most styles";
  never "every style". Exception: Digital Clean Portrait shows **9 steps** on
  iOS (owner, 2026-12-24, correcting an earlier note); don't give it 16.
- **Styles on both platforms:** Realistic Paper Portrait, Animal Drawing,
  Anime (pencil or color), Objects, Cars, Couples (couple portraits; both
  platforms confirmed by the owner, 2026-12-24). Digital Clean Portrait: named
  on iOS, 9 steps (owner, 2026-12-24; iOS 2.1.0 screenshot); Play lists
  "digital portraits" (same style assumed, not confirmed; no Android
  screenshots yet). The couple style is named "Couple" in the app ("Two people
  · 9 or 16 steps", iOS 2.1.0 screenshot, 2026-12-24).
- **iOS 2.1.0 app screenshots (owner, 2026-12-24) confirm:** style picker
  with Realistic Paper Portrait, Animal Drawing, Anime, Objects, Cars and
  Couple at "9 or 16 steps" and Digital Clean Portrait at "9 steps"; a
  9-or-16 step choice after the style; crop ratios 1:1, 4:5, 3:4 and 2:3;
  free tutorials including portraits, anime, couples and animals; the six
  Trace AI styles of the Play listing; in Draw with Camera a record button,
  an overlay lock, 1x/2x zoom, and opacity, scale, rotate, flip and
  flashlight controls (a grid control is not visible in that screenshot; the
  App Store text lists it). A failed generation returns the coin (app text);
  don't quote coin costs.
- **Tracing (both platforms):** Tracing Studio with Draw with Camera and
  Draw on Screen; opacity, size, rotation, flip and grid controls; ready-made
  templates (animals, anime, cars, fruits and vegetables, portraits).
  Trace AI turns a photo into a tracing reference in a drawing style. The
  Play listing (2.1.0) names the same six styles as the iPhone app screenshot
  (Clean Pencil, Bold Charcoal, Anime Ink, Architectural Line, Soft Sketch,
  Watercolor); the App Store description still lists five older names. Until
  this is settled, say the shown styles are from the iPhone app; don't claim
  the lists are the same or different. Update 2026-12-24: the iOS 2.1.0 app
  shows the same six styles as Play; only the App Store description text is
  outdated. "Trace AI" is the name used in the iPhone
  app; the Play listing describes the function without that name.
- **Free tutorials (iOS only):** free ready-made step-by-step tutorials are
  on iPhone and iPad and **not on Android** (owner, 2026-12-24). Always add the
  platform. Don't confuse them with Tracing Studio's ready-to-trace templates,
  which are a separate feature on both platforms.
- **Tracing Studio extras:** a photo of the finished drawing or a video of the
  drawing session. Each platform's own store listing states it (App Store,
  version 2.1: "Take a photo of your finished drawing or record a video of the
  session"; Play 2.1.0 says the same), checked 2026-12-24; not yet confirmed
  in app screenshots. Never infer an iOS feature from the Play listing or the
  other way round: each claim needs that platform's own source. Overlay lock
  and focus mode: Play only, unconfirmed on iOS, so name the platform. Torch
  (Play) and flashlight (iOS). My Generations keeps creations for 90 days (both
  listings; the privacy FAQ already says so, leave that text alone).
- **Paid:** free download; AI generation needs an active subscription or
  coins (in-app purchases). On iOS, coins can also be bought on the free plan,
  without a subscription (owner, 2026-12-24). Prices and coin packages are
  localized and differ by market: never quote prices, coin quantities or a
  cost per generation.
- **Platforms:** iPhone and iPad with iOS/iPadOS 18 or later; Android 7.0 or
  later. Languages: iOS 11, Android 15.
- **Account:** no account needed to start (both listings). Buying needs no
  Sketch Steps account: on Android the owner confirmed this (2026-12-24) and
  the Play listing (2.1.0) says you can buy without signing in and back up
  purchases with Google. The homepage account FAQ was corrected accordingly
  (2026-12-24, owner-approved); the privacy policies themselves were not
  changed. Keep three things apart in any wording:
  (1) an app account (none needed to start, on either platform);
  (2) Google Play billing (payment always goes through the Google Play
  account on the phone, which is not an app account); and (3) optional
  purchase backup or restore with Google sign-in. Don't write "you need an
  account to buy". Site wording (owner, 2026-12-24): "You can buy without
  signing up." (the Android privacy policy describes an anonymous account
  the app creates in the background at first purchase; "without signing up"
  stays true to that).
- **Site screenshots:** iOS is the visual reference for the website; Android
  screenshots are not required. Use only real app screenshots (status bar
  cropped, never redrawn or edited). Never use screens that show
  celebrities, copyrighted characters, failed generations or coin costs.
  Confirm usage rights for any person shown in sample photos before deploy.
  The gallery screenshot (`my-gallery.jpg`, 2.0) stays until a suitable
  2.1.0 gallery screen is available.
- **Android evidence:** there are no Android app screenshots yet. Android
  claims rest on the Google Play listing (2.1.0) and owner confirmations;
  say so in review notes, and don't describe Android screens.
- **Positioning:** Sketch Steps is a learn-to-draw app (AI step-by-step guides
  from your own photos, the Loomis method, portrait drawing). Tracing Studio
  and Trace AI are secondary features: mention them in feature sections and
  FAQs, never as the headline or the hero.
- **No dashes as sentence punctuation in site copy** (owner, 2026-12-24):
  no em dash (—) and no spaced en dash ( – ) in any language; use a comma,
  colon or full stop instead. Number ranges (9–16) are fine. Exception kept
  for now: the German hero H1 ("Porträts zeichnen lernen – mit deinen
  Fotos"), which is frozen while the homepage measurement runs.
- **Drawing styles on the homepage:** portraits, the Loomis method and the
  portrait demo come first; the "What would you like to draw?" strip
  follows the demo and shows the other styles with real final steps from the
  app. Tiles stay unlinked until a matching landing page exists.

For an article that shows a fixed set of stages (for example nine), describe
the set you show ("the nine stages below"); the 16-step option may be
mentioned once as an alternative, without changing what the images show.

Not allowed without verification: accuracy or quality claims about the AI,
speed of learning, number of users (other than the documented download
milestone), ratings, reviews, comparisons with other apps.

- [ ] Every app statement is on the list above or newly verified (note the
      source in the review notes).
- [ ] At most one in-article call to action (`appCta` block); the article
      page already ends with one. The article must be useful without the app.

## 5. SEO

- [ ] Answers the search intent first: a beginner who wants to draw a face
      step by step.
- [ ] Title and headings describe the content in plain words; the primary
      topic appears in the title, the first paragraph and where it is natural.
- [ ] No keyword stuffing: read the text aloud; if a phrase sounds forced,
      remove it.
- [ ] `description` (meta) is 140-160 characters and says what the reader gets.
- [ ] Slug is short and permanent.
- [ ] Every image has alt text describing what it shows (stage of the
      drawing), written for someone who cannot see it, not a keyword list.
- [ ] Internal links only where they help the reader (other articles,
      relevant app pages); the build checks blog links.
- [ ] Hero image works as a social card (shown cropped on cards).
- [ ] No FAQ schema or other structured data beyond what the blog emits.

## 6. Originality

- [ ] Competitor pages (e.g. RapidFireArt) were used only to understand what
      readers expect (topics, structure, depth), not as a text source.
- [ ] No sentence, step sequence or example is copied or closely paraphrased
      from another site. When in doubt, rewrite from our own images.
- [ ] All images are our own; the reference photo has the rights/consent
      needed for publication.

## 7. Workflow

| Stage | Output | Who |
|---|---|---|
| 1. Outline | `docs/editorial/<article>/outline.md` | Editor (can be AI-assisted) |
| 2. Images received | Files in `public/blog/<article-id>/`, original + exported sizes | Owner / artist |
| 3. Image review | Per-image notes, open questions flagged | Editor + person who draws |
| 4. Draft (English first; translations only after the English version is reviewed) | `content/blog/<article-id>/index.ts` with `status: "draft"` (never built, not linked) | Editor |
| 5. Human review | This checklist ticked, reviewers named in `review.md` | Reviewer(s) |
| 6. Publish | `status: "published"`, real `publishedAt`, added to `content/blog/index.ts` | Owner approval |

A draft is never published by changing only its status: stage 5 must be
complete.

## 8. Spanish (es)

Applies to every Spanish article in addition to sections 1-7. Section 1's
"American English" rules are replaced by the ones below; everything else
(honesty, drawing accuracy, app claims, SEO, originality, workflow) applies
unchanged.

### Writing

- [ ] Neutral Spanish that reads naturally in Spain and Mexico: "tú" for
      instructions, plural "ustedes" avoided (write to one reader), no
      "vosotros", no regional slang or idioms.
- [ ] Words understood in both markets: "lápiz", "goma de borrar", "papel",
      "hoja", "pelo" or "cabello" (both are fine). Avoid words that differ
      by country ("camiseta" in Spain, "playera" in Mexico): write "la ropa".
- [ ] Written as Spanish, not translated English: no calques ("hacer sentido",
      "es importante notar que", "en este tutorial vas a aprender cómo"),
      no English word order, no anglicisms when a common Spanish word exists
      ("boceto", not "sketch", outside the app name).
- [ ] Spanish punctuation and typography: opening "¿" and "¡"; straight
      double quotes for quoted terms (familiar in both markets; « » reads as
      Spain-specific to many Mexican readers); sentence case in headings
      ("Paso 1: dibuja un círculo"), not Title Case.
- [ ] Instructions in the imperative ("dibuja", "traza", "compara"), short
      sentences for actions, varied sentence openings.
- [ ] Accents and "ñ" everywhere in text, titles and alt text; never in slugs.

Phrases to cut on sight:

| Avoid | Write instead |
|---|---|
| "En el mundo actual…", "Tanto si eres principiante como experto…" | Start with the task. |
| "Desbloquea", "domina", "sumérgete", "sin esfuerzo", "revolucionario" | Say what the reader does. |
| "En esta guía completa…", "A continuación te mostramos…" | Nothing; the headings show the scope. |
| "Es importante destacar que…", "Cabe mencionar que…" | State the point. |
| Repeating the keyword in every heading or paragraph | Use it where a reader would expect it (title, intro, one H2). |

### Drawing terminology (Spanish glossary)

Use these terms consistently; they map to the English glossary in section 3.
To be checked by a Spanish-speaking person who draws before the first
Spanish article is published.

| English | Spanish (our articles) | Notes |
|---|---|---|
| Cranium ball | círculo (o esfera) del cráneo | "bola" only in the Loomis explanation, in quotes |
| Side plane | plano lateral | |
| Center line | línea central | |
| Brow line | línea de las cejas | classic Loomis horizontal on the middle of the ball |
| Eye-level guide | línea guía de los ojos | this drawing's step-2 horizontal, a little below the middle of the circle |
| Nose line | línea de la nariz | at the base of the nose |
| Chin line | línea del mentón | |
| Jaw / jaw line | mandíbula / línea de la mandíbula | |
| Hairline | nacimiento del pelo | |
| Facial thirds | tercios del rostro | approximate, never a rule |
| Construction lines | líneas de construcción | |
| Guideline | línea guía | |
| Hatching | rayado (también llamado achurado) | explain once: "grupos de líneas paralelas"; "achurado" is the usual term in Mexico |
| Values / tone | tonos / valores | prefer "tonos" for beginners |
| Iris, pupil, upper lid | iris, pupila, párpado superior | |

### Translation of an existing article

- [ ] The Spanish version says what the reviewed source version says, step
      for step: no step, line or detail added or removed; every open
      question in the source's review notes applies to the translation too.
- [ ] Each step text is checked again against its image (not only against
      the English text).
- [ ] Alt text is written in Spanish for the image, not a word-for-word copy.
- [ ] Reviewed by a native Spanish speaker (ideally one from Spain and one
      from Mexico, or one reviewer who checks both); named in the review notes.
- [ ] It is a translation of the same article: it goes in the same entry's
      `translations` (reciprocal hreflang). A new Spanish article on another
      topic gets its own entry and no hreflang to English.

## 9. Japanese (ja)

Applies to every Japanese article in addition to sections 1-7. Section 1's
"American English" rules are replaced by the ones below; everything else
(honesty, drawing accuracy, app claims, SEO, originality, workflow) applies
unchanged. Drafted 2026-11-29 (AI-assisted); **a native Japanese reviewer who
draws must check this section** before the first Japanese article is
published.

### Writing

- [ ] Polite です・ます style throughout, one reader addressed implicitly (no
      あなた in every sentence; use it only where it avoids ambiguity).
- [ ] Written as Japanese, not translated English: Japanese word order, no
      calques ("〜することが重要です" chains, "このチュートリアルでは〜を学びます"),
      natural sentence endings. Vary them; don't end every instruction with
      〜しましょう.
- [ ] Instructions are short and concrete (what to draw, where, how lightly).
- [ ] Full-width Japanese punctuation (、。「」『』（）：). Book titles in
      『』; quoted terms in 「」. Half-width digits for step numbers
      ("ステップ1", "9つの段階").
- [ ] Katakana loanwords only where they are the usual drawing term
      (アタリ, ハッチング, トーン); otherwise Japanese words (薄い線, 陰影).
- [ ] No anime/manga vocabulary for a realistic drawing (no キャラ, 萌え, デフォルメ
      unless the article is about that).
- [ ] Slugs are romanized (Hepburn, lowercase ASCII, `-`): `kao-no-kakikata`.

Phrases to cut on sight:

| Avoid | Write instead |
|---|---|
| 「初心者でもプロでも…」「今や誰でも…」 | Start with the task. |
| 「誰でも簡単に」「必ず上達」「たった○分で」 | Describe the practice, not a promised result. |
| 「徹底解説」「完全ガイド」「マスター」 | Nothing; the headings show the scope. |
| 「〜することが重要です」「〜と言えるでしょう」 | State the point. |
| The keyword in every heading | Title, intro, one H2. |

### Drawing terminology (Japanese glossary)

Use these terms consistently; they map to the English glossary in section 3.

| English | Japanese (our articles) | Notes |
|---|---|---|
| Loomis method | ルーミス式 | The form most Japanese tutorials use (`docs/research/JAPAN-SEO-GEO-2026-11.md` §4.7). Mention 「ルーミス法」 once as an alternative name. |
| *Drawing the Head and Hands* | 『Drawing the Head and Hands』（邦訳『やさしい顔と手の描き方』） | Japanese edition title: reviewer to confirm. |
| Construction lines / guidelines | アタリ（アタリ線）／ガイド線 | アタリ is the usual Japanese term for the whole construction. |
| Cranium ball | 頭蓋の円（球） | |
| Side plane | 側面（平らな面） | "切り落とす" for Loomis' slicing. |
| Center line | 中心線 | |
| Brow line | 眉の線 | classic Loomis horizontal on the middle of the ball |
| Eye-level guide | 目の高さのガイド線 | this drawing's step-2 horizontal, a little below the middle of the circle |
| Nose line | 鼻の線（鼻の下） | |
| Chin line | あごの線 | |
| Hairline | 髪の生え際 | |
| Facial thirds | 顔の三分割 | approximate, never a rule |
| Hatching | ハッチング | explain once: 平行な線を重ねて影をつける方法 |
| Values / tone | トーン／陰影 | |
| Iris, pupil, upper lid | 虹彩（黒目）、瞳孔、上まぶた | |
| Reference | お手本 | "your reference" = the drawing or the reader's own photo |

### Translation of an existing article

The four checks in section 8 ("Translation of an existing article") apply
with "Japanese" in place of "Spanish": same content step for step, each step
checked against its image, alt text written in Japanese, a named native
Japanese reviewer, and the same entry's `translations` (reciprocal hreflang).
An adaptation may reorder a sentence or choose the Japanese term readers
search for (アタリ, 顔のバランス), but must not add a step, line or claim that
the source and the images don't support.
