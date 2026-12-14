# Review: How to Draw a Self Portrait From a Photo

- **Article:** `/blog/how-to-draw-a-self-portrait` (en only, no hreflang)
- **Content:** `content/blog/how-to-draw-a-self-portrait/index.ts`
- **Images:** `public/blog/how-to-draw-a-self-portrait/` (10 in-article images plus a 1200×630 social card)
- **Generator:** `scripts/self-portrait-diagrams.py`
- **Status:** written and validated by Claude Code (AI-assisted). **No human review has happened yet.** Scheduled for 2026-12-14.

## Brief

| Item | Decision |
|---|---|
| Search intent | A beginner who wants to draw their own face by hand, working from a photo of themselves. |
| Primary query | how to draw a self portrait |
| Secondary queries | self portrait drawing; how to draw a portrait from a photo; how to sketch a face from a photo; easy self portrait drawing |
| Evidence | Google Trends, US, 2025-12-14 to 2026-12-14. Relative interest only; there are no volumes. "how to draw self portrait" scores 100 and "how to draw a self portrait" 99 among the related queries for "how to draw a portrait". "how to draw a portrait from a photo" scores 92 under "draw from photo". "self portrait drawing" averages 35.2 in its comparison set. Source: `TRENDS-DATA-PACK-US-2026-12.md` (owner's research folder). |
| Angle | The reader **draws** from their own photo. It is not "convert a photo into a drawing". Self-portrait-specific content: taking the reference photo (distance, height, light), mirror vs. photo, fitting the skull inside the hair, the photo beats the averages, checking the likeness in reverse. |
| Not covered | Full pencil rendering of every feature. That is linked instead: face article (9 stages), eye article. |
| Slug | `how-to-draw-a-self-portrait`. This targets the larger query; "From a Photo" is in the title. |

## Illustrations

All of them are computed by `scripts/self-portrait-diagrams.py` from the head model in `scripts/loomis-diagrams.py`, which the owner approved on 2026-12-02. The Loomis script is imported, not changed, and its frozen outputs are untouched. No image generator, photo, tracing or third-party reference was used, and no reference photo of a person is published.

| # | File | Shows | How it is made |
|---|---|---|---|
| Hero | `how-to-draw-a-self-portrait-from-a-photo-hero.png` (2400×1260) | Three stages on one three-quarter head | Model, turn 30°, tilt 4° |
| Social | `how-to-draw-a-self-portrait-og.png` (1200×630) | Hero, scaled down | |
| SP1 | `self-portrait-photo-setup-window-light-camera-distance.png` | Top-down photo setup | Schematic plan |
| SP2 | `self-portrait-mistake-arms-length-selfie-distortion.png` | Arm's-length selfie vs. about 5 ft | **Computed perspective** (pinhole camera), both heads scaled to the same height. Assumption: ball radius R = 8.5 cm, so arm's length is d = 5 R and 5 ft is d = 19 R. |
| SP3 | `self-portrait-mistake-camera-below-eye-level.png` | Camera below vs. at eye level | Orthographic tilt of 18°, standing in for a low camera |
| SP4 | `self-portrait-find-head-angle-center-line-brow-line.png` | Center/brow lines; ball inside the hair | Model |
| SP5 | `self-portrait-face-proportions-check-front-view.png` | Halfway, five eyes, nose, mouth, ear | Model plus feature guidelines (see below) |
| SP6 | `self-portrait-block-in-hair-neck-shoulders.png` | Hair mass, neck, shoulder lines | Model plus hair, neck and shoulders |
| SP7 | `self-portrait-shadow-shapes-light-and-shadow.png` | Light, shadow, cast shadows | Hair shadow computed from surface normals. Face shadow shapes **by eye** on the model. |
| SP8 | `self-portrait-mistake-eyes-too-high.png` | Eyes too high vs. halfway | Model; the mistake squashes the cranium |
| Overview | `how-to-draw-a-self-portrait-from-a-photo-overview.png` (2400×3000) | Six numbered panels | SP1, SP2, SP4–SP7, scaled down only |

**Feature guidelines used in the model** (stated as approximate in the text):
- the eye line is halfway between the top of the skull and the chin;
- the face is five eye-widths across at the eye line;
- the nose wings sit below the inner eye corners;
- the mouth corners sit below the pupils;
- the ears run from the brow line to the nose line.

**Hair and neck:**
- Hair: short hair on the cranium, grown by 0.08 R, with the hairline at the Loomis hairline. It is a design choice, kept gender-neutral and simple.
- Neck: `neck_silhouette` from the Loomis script.
- Shoulders: by eye.

## Checks done (automated or by Claude Code)

- [x] `npx tsc --noEmit`, `npx eslint . --max-warnings=0` and `npx next build` pass.
- [x] `python3 scripts/check-seo.py`: "ISSUES: none". The sitemap has 21 URLs, including the new one.
- [x] Local production build, at 1280 px and at 375 px:
  - HTTP 200, no horizontal overflow;
  - 10/10 article images load, 0 broken;
  - one H1, no skipped heading levels;
  - exactly **one** CTA (the standard end-of-article one; there is no inline `appCta`);
  - no console errors apart from the expected local 404 for `/_vercel/insights/script.js`.
- [x] SEO and structured data:
  - `<title>` is "How to Draw a Self Portrait From a Photo | Sketch Steps"; the meta description is 150 characters;
  - self canonical, `index, follow`;
  - no hreflang (English only, by design);
  - og:image is the 1200×630 card;
  - BlogPosting (2026-12-14, en) and BreadcrumbList (Home > Blog > article).
- [x] Every article image has descriptive alt text and a caption. The five empty-alt images on the page are the site-wide decorative logos and related-card thumbnails; the Loomis page has the same.
- [x] Internal links resolve: `/blog/loomis-method`, `/blog/how-to-draw-a-face`, `/blog/how-to-draw-a-realistic-eye`.
- [x] Each diagram was checked against its text: the text only claims what the diagram shows. Three claims were removed because no diagram shows them: larger nostrils, a "big nose" in the selfie mistake, and "necks come out too thin".
- [x] The app claim is limited to the verified list in `docs/editorial/standards.md` §4: it turns a photo into a step-by-step tutorial that starts with Loomis construction lines.

## Open: needs a person (do not tick on their behalf)

- [ ] **Drawing-accuracy review** of SP1–SP8 and the text by someone who draws. Points to look at:
  - SP7 face shadow shapes are by eye;
  - the hair shape;
  - SP3 uses a tilt to stand in for a lower camera;
  - the feature guidelines.
- [ ] **Owner approval of the visual style.** It extends the frozen Loomis style with hair, a neck and gray value fills.
- [ ] **Materials line:** "paper, a pencil and an eraser" is deliberately generic, because no team drawing was made for this article (standards §2).
- [ ] **AI disclosure:** owner decision (standards §2).
- [ ] **publishedAt:** set to 2026-12-14. If the merge happens on a later UTC day, change it to that day before merging.
- [ ] **Optional upgrade:** a finished pencil self portrait would strengthen the article. That means either real Sketch Steps stages from a rights-cleared self photo of a team member, or a hand-drawn sequence. It isn't available; nothing has been substituted.
- [ ] **After deploy:** URL Inspection in Search Console; Bing submission.
