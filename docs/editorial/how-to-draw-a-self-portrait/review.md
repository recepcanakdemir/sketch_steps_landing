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

## Illustrations (revision 2, after the owner's artwork review on 2026-12-14)

All diagrams now come from **one 3D portrait bust**, `scripts/portrait_head.py`, rendered by `scripts/self-portrait-diagrams.py`.
- **Landmarks.** The bust is built on the Loomis landmarks: ball = unit sphere, brow line 0, eye line -1/6, bottom of the nose -2/3, chin -4/3, ears from the brow line to the nose line.
- **Anatomy.** It models a cranium, brow ridge, cheekbones, face mass, masseter, jaw, chin, nose (bridge, tip, wings), lips, eye openings with eyeballs, ears, hair, neck, trapezius, shoulders and a crew-neck shirt.
- **What is computed.** Ray marching gives outlines and overlaps, hidden lines, the form shadow (from the surface normals) and the cast shadows (by tracing toward the light). Feature lines are 3D curves on the surface, hidden where the model covers them.
- **Loomis overlays.** The ball, side plane and guidelines come from the Loomis script's own functions with the same projection, so they line up. The Loomis script is imported, not changed: all 19 frozen outputs match `frozen.sha256`.
- **Sources.** No image generator, photo, tracing or third-party reference was used.
- **What the images are.** They are diagrams of a computed model. They are not drawings of a real person and not pencil renderings, and the article does not present them as either.

| # | File | Shows | How it is made |
|---|---|---|---|
| Hero | `how-to-draw-a-self-portrait-from-a-photo-hero.png` (2400×1260) | 1. Build the head, 2. Place the features, 3. Map the shadows, on one bust | Bust, turn 30°, tilt 4° (orthographic) |
| Social | `how-to-draw-a-self-portrait-og.png` (1200×630) | Hero, scaled down | |
| SP1 | `self-portrait-photo-setup-window-light-camera-distance.png` | Top-down photo setup | Schematic plan (unchanged) |
| SP2 | `self-portrait-mistake-arms-length-selfie-distortion.png` | Arm's-length selfie vs. about 5 ft | **Computed perspective** (pinhole camera), both heads scaled to the same height. Assumption: R = 8.5 cm, so arm's length is d = 5 R and 5 ft is d = 19 R. |
| SP3 | `self-portrait-mistake-camera-below-eye-level.png` | Camera low and close vs. at eye level | **Now a computed perspective**, replacing the earlier orthographic tilt. Mistake: camera 24° below the head, d = 6 R. Fix: eye level, d = 19 R. |
| SP4 | `self-portrait-find-head-angle-center-line-brow-line.png` | Center/brow lines on the surface; ball inside the hair | Bust; center line traced on the face (it follows the nose and lips) |
| SP5 | `self-portrait-face-proportions-check-front-view.png` | Halfway, five eyes, nose, mouth, ear | Bust, front view. Marks use measured bust landmarks (see below). |
| SP6 | `self-portrait-block-in-hair-neck-shoulders.png` | Hair mass, neck, neckline, shoulders | Bust; the red lines are the edges of the hair and body |
| SP7 | `self-portrait-shadow-shapes-light-and-shadow.png` | Light, shadow, cast shadows | **Computed** form and cast shadows, replacing the earlier shapes placed by eye. Specks smaller than about 12 px removed. |
| SP8 | `self-portrait-mistake-eyes-too-high.png` | Eyes too high vs. halfway | Bust; the mistake squashes everything above the brow to 62% |
| Overview | `how-to-draw-a-self-portrait-from-a-photo-overview.png` (2400×3000) | Six numbered panels | SP1, SP2, SP4–SP7, scaled down only |

**Landmarks measured on the bust:**
- inner eye corners at x = ±0.15 and outer corners at ±0.44;
- nose wings out to ±0.17;
- mouth corners at ±0.29, with the pupils at ±0.30;
- top of the skull at 1.02 and chin at -1.34, so the eye line at -0.165 is halfway;
- ears from about 0.0 to -0.68.

**By eye** (average adult anatomy, not measured from people):
- the sizes of the cheekbones, jaw, lips, ears, neck and shoulders;
- the hair (short, side-parted, thin at the hairline and fuller on top) and the flow of the hair strokes.

**Before/after comparisons** of the hero, SP3, SP4, SP5, SP6 and SP7 were sent to the owner (not committed).

## Still missing: real reference and pencil stages (blocker for the requested 8-stage demonstration)

The owner asked for a sequence on one rights-cleared reference photo: photo → Loomis construction → proportions → features → hair and contours → initial shading → refined shading → finished pencil portrait. A search of the repo on 2026-12-14 found nothing usable:

| Candidate | Why it can't be used |
|---|---|
| `public/images/v2/demo/portrait-photo.webp` + `portrait-step-1…9.jpg` (homepage demo) | Photo origin and rights not recorded. Steps are 292×394 px, too small. It is an arm's-length selfie, which contradicts step 1 of the article. Already used on the homepage and in the face article. |
| `assets/blog-source/2026-11-ja-v2/` face set | No reference photo; source photo and rights unconfirmed (its README says so). 615×811 px. Reserved for the Japanese articles. |
| `public/images/drawing_effects/original_photo.jpeg`, `public/images/tutorialexample/` | No provenance. Not a step sequence, or too small (309×384). |

**Missing artwork:**
1. One reference photo of a consenting adult, with a written release for web publication. Take it the way the article says: about 5 ft away, camera at eye level, window light from one side, plain wall, three-quarter view, neutral expression. Full resolution.
2. Eight stages of one drawing from that photo, each at least 1600 px on the long side, with the same framing in every stage.

**Recommended route:** a team member photographs themselves (or a consenting colleague) following step 1, and someone on the team draws the eight stages by hand, scanning or photographing each stage under the same light. This is the only route that honestly shows "refined shading" and a "finished pencil portrait".

**Alternative:** Sketch Steps output (Realistic Paper Portrait) from the same photo. The owner would need to confirm:
- an export of at least 1600 px;
- how the app's 9 steps map to the 8 requested stages;
- that the article labels the stages as generated by the app, not drawn by hand. The face article sets the precedent for this.

Until one of these exists, the computed diagrams stay. The article does not claim a finished pencil portrait.

## Visual quality checklist (each revision)

- [x] One bust and one identity across every head image (same model, same hair, same features).
- [x] Features land on the stated guidelines (measured above).
- [x] No line runs through a surface that hides it (hidden-line test against the depth buffer).
- [x] The far eye and far cheek sit behind the nose bridge and cheekbone in 3/4 view.
- [x] Ears sit between the brow and nose lines and are hidden at arm's length (SP2, computed).
- [x] The hairline is thin at the skin, with volume on top. The hair is not a uniform shell.
- [x] Shadows are computed, and the cast shadows fall under the nose, lip and jaw.
- [x] Perspective claims match the render. SP3's "chin looks larger" now holds, because the camera is closer and lower.
- [x] Labels don't cross the drawing's key lines, and no label overlaps another.
- [x] Labels are legible at 375 px. Checked in the local build; hero stage labels are the smallest.
- [x] Loomis frozen outputs unchanged.
- [ ] Review by someone who draws (not done; see below).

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

- [ ] **Drawing-accuracy review** of the revised SP1–SP8, the hero and the text by someone who draws. Points to look at:
  - the bust's anatomy (by eye between the Loomis landmarks);
  - the hair shape and strokes;
  - the feature guidelines.
- [ ] **Owner approval of the revised artwork** (revision 2: 3D bust, computed shadows and perspective).
- [ ] **Materials line:** "paper, a pencil and an eraser" is deliberately generic, because no team drawing was made for this article (standards §2).
- [ ] **AI disclosure:** owner decision (standards §2).
- [ ] **publishedAt:** set to 2026-12-14. If the merge happens on a later UTC day, change it to that day before merging.
- [ ] **Optional upgrade:** a finished pencil self portrait would strengthen the article. That means either real Sketch Steps stages from a rights-cleared self photo of a team member, or a hand-drawn sequence. It isn't available; nothing has been substituted.
- [ ] **After deploy:** URL Inspection in Search Console; Bing submission.

## Images v2 (2026-12-18)

The owner replaced the ten computed diagrams with new illustrations (same file
names and sizes): AI-generated line drawings of a fictional man, with labels and
guide lines added in code. The social image was rebuilt from the new hero.
Captions that described computed camera perspective or 3D shadows were
corrected. The four "From Photo to Finished Portrait" images are unchanged.
The independent human anatomy/artwork review is still open.
