# Loomis method article: illustration requirements

- **Status (2026-12-01):** **none of the required diagrams exists.** The
  article stays a text draft ([`draft.md`](draft.md)) until they are made,
  checked by a person who draws, and their origin is recorded.
- **Nothing was generated or drawn as a placeholder.**
- **Production specifications (v2, design approved 2026-12-01):**
  [`diagram-specs.md`](diagram-specs.md).
  - The accuracy questions are resolved in
    [`accuracy-review.md`](accuracy-review.md).
  - These diagrams are flat line art, so every file below is a **`.png`**,
    not `.jpg`.
  - L8 (the combined overview) and L7a/L7b (mistakes) are approved.
  - Script-computed **candidates of L1–L7** exist (owner decision,
    2026-12-01), all **pending drawing review**: see [`review.md`](review.md).
  - **The specs take precedence over the table below where the two
    differ.**

## What already exists, and why it isn't enough

| Asset | Where | Size | Shows | Usable for this article? |
|---|---|---|---|---|
| English face tutorial stages 1–3 | `public/blog/how-to-draw-a-face/how-to-draw-a-face-step-{1,2,3}-*.jpg` | 292×394 | Front view: circle; center line + horizontal guide; side curves + jaw | **No.** Too small for Images; byte-identical to the homepage demo; front view only. The face tutorial already uses them, and reusing them would blur the two pages' intents |
| V2 face stages 1–3 (Japanese article) | `public/blog/kao-no-kakikata/face-drawing-step-0{1,2,3}-*.jpg` | 614–615×811 | Front view: circle; tilted cross; side planes + jaw. Provenance: `assets/blog-source/2026-11-ja-v2/README.md` (source photo and rights not confirmed by the owner) | **Only as a supporting "what this looks like in a real drawing" image.** None shows a 3/4 or profile view, a labeled guideline or the side-plane oval, so none can stand in for the diagrams below |
| Homepage demo images | `public/images/v2/demo/` | 292×394 | Same set as the English face tutorial | No (duplicates) |

**No existing image shows:**
- a 3/4 or profile Loomis construction;
- a side-plane oval;
- labeled brow, nose or chin lines;
- a tilted head.

## Diagrams to create

**Shared requirements:**
- **Origin:** original work, either drawn by a team member or produced with
  Sketch Steps. Record the origin for each file (who made it, how and when)
  in this folder's `review.md`, the way `assets/blog-source/2026-11-ja-v2/README.md`
  does. **No stock, AI image generators outside Sketch Steps, or traced
  copies of Loomis's book plates.**
- **Accuracy:** checked by a person who draws, against the article text and
  the glossary in `docs/editorial/standards.md` §3. The text is changed to
  match the approved diagrams, not the other way round.
- **Style:**
  - clean pencil or line drawing on a white or very light background;
  - construction lines in one consistent color (graphite gray, or one accent
    color for guidelines);
  - every diagram in the same style.
- **Size and format:**
  - at least 1,600 px on the long side (the overview at least 2,000 px);
  - JPEG for pencil/tonal work, PNG only for flat line art;
  - originals kept unscaled, never upscaled.
- **Labels:**
  - English, legible at 375 px phone width (at least about 28 px cap height
    in a 1,600 px image);
  - the same terms as the glossary: cranium ball, side plane, center line,
    hairline, brow line, nose line, chin line, jaw line, facial thirds.
- **Filenames:** descriptive English, lowercase with hyphens, in
  `public/blog/loomis-method/`. The proposed names are below.

| Id | Diagram | Must show | Proposed file | Priority |
|---|---|---|---|---|
| L1 | Ball and side-plane cut | (a) a plain ball; (b) the same ball with the side plane cut off as an oval, in 3/4 view so the cut is readable | `loomis-method-cranium-ball-and-side-plane.png` | **Required**. Script candidate, pending drawing review (`review.md`) |
| L2 | Side plane by view | The side plane in front view (edge-on curve), 3/4 view (oval) and profile (almost full), with the ear position marked toward the back of the side plane | `loomis-method-side-plane-front-three-quarter-profile.png` | **Required**. Script candidate, pending drawing review (`review.md`) |
| L3 | Front-view guidelines and thirds | Front view: ball, center line, hairline, brow line, nose line, chin line, jaw; the three spaces marked as roughly equal; labels | `loomis-method-front-view-guidelines-facial-thirds.png` | **Required**. Script candidate, pending drawing review (`review.md`) |
| L4 | Jaw construction | The jaw from the side planes to the chin line, front and profile | `loomis-method-jaw-construction-front-and-profile.png` | **Required**. Script candidate, pending drawing review (`review.md`) |
| L5 | Tilt up / tilt down | The same head tilted up (guidelines arch upward) and down (guidelines sag), with curving center line and guidelines | `loomis-method-head-tilted-up-and-down.png` (2000 × 2300 since revision 3) | **Required**. Script candidate, pending drawing review (`review.md`) |
| L6 | Overview sheet (hero + Images asset) | Front, 3/4 and profile construction side by side, same head, same scale, labeled. Must work as a standalone visual guide | `loomis-method-head-construction-front-three-quarter-profile.png` (≥2,000 px wide) | **Required**. Script candidate, pending drawing review (`review.md`) |
| L6-hero | Lead-image variation | L6's three views, larger, view names only (unlabeled export: no text); 2400 × 1260 so the social card is a plain scale-down. Added after the owner's visual review | `loomis-method-head-construction-hero.png` | Script candidate, pending drawing review (`review.md`) |
| L6-og | Social card | 1200×630, made from L6 scaled down only, the same way as `scripts/blog-og-ja-v2.mjs` | `loomis-method-og.png` | Required. **Candidate made** from the minimally labeled L6-hero (owner decision, 2026-12-01), scaled down only; pending drawing review |
| L7a | Mistake: straight center line | A straight center line on a turned head vs. one that follows the ball | `loomis-method-mistake-straight-center-line.png` | **Approved** (supplement). Script candidate, pending drawing review (`review.md`) |
| L7b | Mistake: chin on the ball | Chin on the ball's outline vs. chin one unit below the nose line, below the ball | `loomis-method-mistake-chin-on-the-ball.png` | **Approved** (supplement). Script candidate, pending drawing review (`review.md`) |

**Captions and alt text:** to be written from the final diagrams. The draft
has captions only where the content is certain (L6, L3).

## After the diagrams arrive

1. **Image review:**
   - record origin, size and checksum (sha256) for each file;
   - a person who draws signs off each diagram against the text.
2. **Move the text into code:** `content/blog/loomis-method/index.ts`, status
   `draft`, registered in `content/blog/drafts.ts` for local preview.
3. **Links:**
   - add the explainer link to the face tutorial ("why these lines work"), as
     a separate, approved edit of a live article;
   - link the homepage FAQ "What is the Loomis Method?" to the explainer
     (homepage change, owner approval).
4. **Publish:** the editorial standards §5 review, then publication with the
   owner's approval.
