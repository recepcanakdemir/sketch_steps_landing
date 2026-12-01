# Loomis method diagrams: final production specifications

- **Version 2, 2026-12-01.**
  - Design approved by the owner (2026-12-01) for L1–L6 and L8.
  - Accuracy questions Q1–Q6 resolved in
    [`accuracy-review.md`](accuracy-review.md).
- **Nothing has been drawn or generated.**
- **Still required, unchanged:** a person who draws signs off each finished
  diagram. Design approval is not accuracy approval.
- **Related files:**
  - the article: [`draft.md`](draft.md), already updated to match these
    specs;
  - the requirements summary: [`assets.md`](assets.md).

**Changes from v1:**
- Exact construction geometry from the book (§1.6). The nose line is inside
  the ball, not at its bottom.
- The jaw starts in front of the ear.
- The ear sits just behind the side plane's middle line.
- Decisions on L7 and the credit line (§4).

---

## 1. Shared rules

### 1.1 Production method

- **Method:**
  - vector line drawings (Figma, Illustrator or Inkscape), drawn by a
    person;
  - the geometry is laid out from §1.6, not by eye.
- **3D model (allowed):** for the turned and tilted views (L2, L5, L6), the
  artist may build a simple 3D construction of a sphere, two cut planes and a
  jaw block (for example in Blender) and draw over its render.
  - That is the team's own construction, not a copied plate.
  - Record it in `review.md`.
- **Not allowed:**
  - AI image generators, as the source or as an underlay;
  - tracing Loomis's plates or any other tutorial's diagrams.
- **Script-computed candidates (owner decision, 2026-12-01):**
  `scripts/loomis-diagrams.py` computes every line from §1.6 (a 3D
  construction, projected) and draws it. No image model, photo, tracing or
  existing diagram is used.
  - The owner accepted these files as **candidates for the final
    illustrations**. They are redrawn by hand only if the drawing review
    finds a clear educational, anatomical or visual problem.
  - **Status of every candidate: pending drawing review** (`review.md`).
    Automated checks alone never make a diagram final.
- **A layout sketch from any source is fine** for composition only. The
  reference sheet shared on 2026-12-01 is treated this way
  (`accuracy-review.md`, last section).

### 1.2 Head model

- One generic adult head in every diagram:
  - bald;
  - neutral;
  - features as simple marks only (brows, eye lines, nose base, mouth line);
  - not a likeness of anyone.
- **Same proportions everywhere** (§1.6). The ball's radius R is the unit of
  every measurement.

### 1.3 Lines and color

| Element | At 2,000 px width | Color |
|---|---|---|
| Construction (ball, guidelines) | 4 px solid | Graphite gray `#8C8C8C` |
| The one concept the diagram teaches | 9 px solid | Crimson `#C81E3C` |
| Contours (head, jaw, ear) | 6 px | Ink `#2B2B2B` |
| Hidden edges | 4 px, dashed 12/8 | `#B5B5B5` |

- **Widths changed 2026-12-01** from 3 / 5 / 5 px, first for L7, now for
  every candidate, so the lines stay visible at a 321 px display width
  (about 0.6 / 0.8 / 1.4 px there). The reviewer confirms.
| Side-plane fill | flat | `#EDEDED` |
| Background | flat | White `#FFFFFF` |

- No shading beyond the side-plane fill.
- No pencil texture.
- Scale stroke widths with image width.

### 1.4 Labels

- **Font:** M PLUS Rounded 1c Bold (`assets/fonts`). Ink color.
- **Size:** cap height ≥ 3.2 % of image width (64 px at 2,000 px).
  - With this font (cap height 0.73 × font size) that is a font size of at
    least 88 px at 2,000 px, 70 px at 1,600 px and 105 px at 2,400 px.
    The script sizes every label this way.
- **Count:** at most 6 labels per diagram, plus view titles.
- **Wording:** sentence case, glossary terms only: "Cranium ball", "Side
  plane", "Center line", "Hairline", "Brow line", "Nose line", "Chin line",
  "Jaw line".
  - Never label the brow line as the eye line. The eyes sit below it.
- **Leader lines:** 2 px, ending in a dot.
- **Layers:** labels sit on their own layer, and every diagram is exported
  twice:
  - **labeled:** used in the article;
  - **`-unlabeled`:** master, and candidate for `og:image`.

### 1.5 Files

| Item | Spec |
|---|---|
| Format | PNG, sRGB (flat line art). `assets.md` names change from `.jpg` to `.png` |
| Sources | Vector files (and any 3D file) in `assets/blog-source/2026-12-loomis/`. Script candidates: `assets/blog-source/2026-12-loomis/candidates/`, built by `scripts/loomis-diagrams.py` |
| Output | `public/blog/loomis-method/` |
| Record | Per file: author, tool, date, sha256, reviewer → `docs/editorial/loomis-method/review.md` |

### 1.6 Construction geometry (all diagrams)

R = the ball's radius. Positions are measured from the ball's center, with
**y up and x toward the viewer's right**.

The book's unit is **u = 2/3 R** (Plate 18: the head is 3½ units high and
the ball's top is 1½ units above the brow line).

**Level head, front view:**

| Element | Position | Rule (see review) |
|---|---|---|
| Ball | circle, radius R | Book |
| Top of the head | y = +R | Book |
| Hairline | y = +2/3 R | Book |
| Brow line | y = 0 (equator) | Book |
| Eye line (simple marks) | y ≈ −1/6 R; eyes centered at x = ±1/3 R | Book (Plates 18–19) |
| Nose line | y = −2/3 R (**inside the ball**) | Book |
| Mouth (simple mark) | y ≈ −0.9 R (about one-third of the way from nose to chin) | Convention |
| Chin line | y = −4/3 R (1/3 R below the ball) | Book |
| Side planes | edge-on at x = ±0.745 R; drawn as narrow ovals about 0.1 R wide, from y = +2/3 R to −2/3 R | Convention: the circle's diameter = hairline to nose = 4/3 R, so it sits √(1 − 4/9) R ≈ 0.745 R from the center |
| Ears | outside the side planes, from x = ±0.75 R to about ±0.95 R; top at y ≈ 0, bottom at y ≈ −2/3 R | Book (between the brow and nose lines; front width about 3u ≈ 2R including the ears) |
| Jaw | from the side of the head at x = ±0.745 R, y ≈ −1/3 R, down to the corners at about (±0.55 R, −1.0 R), then in to a flat chin about 0.4 R wide at y = −4/3 R | Book (start halfway around, in front of the ear); corner height is an open point, placed by eye |
| Face width | about 4/3 R (2 units) across the cheeks | Book (Plate 19) |

**Profile (facing the viewer's left):**

| Element | Position |
|---|---|
| Ball and lines | same heights as above |
| Side plane | full circle, radius 2/3 R, centered on the ball's center |
| Ear line | the vertical line through the center |
| Ear | front edge on the ear line, extending back about 1/3 R; top at the brow line, bottom at the nose line |
| Face front | brow point at x ≈ −R; chin at about (−0.75 R, −4/3 R) |
| Jaw | from just in front of the ear (x ≈ −0.05 R, y ≈ −0.4 R) down to the corner (about x = 0, y = −1.0 R), then forward to the chin |

**Three-quarter view:**
- **Turn:** the head is turned 40° to the viewer's left; eye level; the
  projection is drawn without perspective.

| Element | Position |
|---|---|
| Side plane | ellipse centered at (+0.57 R, 0); horizontal semi-axis ≈ 0.43 R, vertical semi-axis 2/3 R |
| Center line | over the ball, an ellipse arc from the top to the brow line at x ≈ −0.64 R (= −R·sin 40°); below the brow, down the face plane: nose line x ≈ −0.56 R, chin line x ≈ −0.48 R |
| Guidelines | horizontal at the heights above (straight at eye level) |
| Ear | just behind the vertical middle line of the side-plane ellipse, between the brow and nose lines |

**Tilt (L5):**
- **Angles:** ±20° tilt on top of a 20° turn.
- **Front arcs:** the brow, nose and chin lines become arcs. Their middle
  rises or sinks against their ends by:
  - about R·sin 20° ≈ 0.34 R, measured to where the arc meets the head's
    outline;
  - only about 0.09 R across the face itself (center line to cheek edge),
    so the curve must not be exaggerated.
- **Direction:**
  - **∩ (arch) when tilted up;**
  - **∪ (bowl) when tilted down.**
- **Around the side:** the arcs turn back toward the ear in the other
  direction.
- **Build:** use the 3D construction, or plot the arcs, rather than
  guessing.

---

## 2. The six diagrams

### L1: Cranium ball and side plane

| | |
|---|---|
| **Purpose** | The method starts with a ball for the cranium, and its sides are flattened |
| **Principle** | A: a plain ball. B: the same ball turned 40° to the viewer's left, with the side plane cut |
| **Elements** | **A:** circle (ink). **B:** circle; equator (gray, not labeled here); side-plane ellipse per §1.6 in **crimson** with fill; the far plane as a dashed ellipse near the left edge; a gray arrow from A to B |
| **Size** | 2000 × 1250 px (16:10) |
| **Labels** | "Cranium ball" (A), "Side plane" (B) |
| **Brief** | *Two panels on white. Left: a circle in dark ink. Right: the same sphere turned 40° to the viewer's left; on its right side a crimson ellipse with light gray fill marks the flat cut, about two-thirds as wide as it is tall (§1.6); a dashed gray ellipse near the left edge marks the hidden cut. Thin gray arrow between panels. No face, no shading.* |
| **In the article** | End of "1. The cranium ball". Caption: "Start with a ball for the cranium, then slice a flat plane off each side." |
| **File** | `loomis-method-cranium-ball-and-side-plane.png` |

### L2: Side plane by view, with the ear

| | |
|---|---|
| **Purpose** | Read the head's turn from the side plane; place the ear |
| **Principle** | Front, three-quarter (40° to the viewer's left), profile (facing left); same scale; lines aligned across the three |
| **Elements** | Each view: ball, center line, brow and nose lines (gray); side plane in **crimson** with fill (narrow ovals / ellipse / full circle per §1.6); ear (ink) in the three-quarter and profile views per §1.6; in profile, the vertical ear line through the center (gray) |
| **Size** | 2400 × 1300 px |
| **Labels** | "Front", "Three-quarter", "Profile"; on the profile only: "Side plane", "Ear" |
| **Brief** | *Three heads built from a sphere at identical scale with aligned horizontal guidelines. The side plane is crimson with light fill: thin ovals at both edges in front view, one ellipse on the viewer's right in three-quarter view, a full circle two-thirds the ball's diameter in profile. A simple ear sits just behind the side plane's vertical middle line, between the brow and nose lines. No shading, no hair.* |
| **In the article** | After the list in "2. The side planes". Caption: "The side plane shows which way the head is turned. The ear attaches just behind its middle." |
| **File** | `loomis-method-side-plane-front-three-quarter-profile.png` |

### L3: Front-view guidelines and facial thirds

| | |
|---|---|
| **Purpose** | The proportion reference: hairline, brow, nose and chin lines, and three equal spaces |
| **Principle** | Front view, level head, exact §1.6 positions |
| **Elements** | Ball and center line (gray), continuing to the chin; side-plane ovals; jaw (ink); **the four lines in crimson**, extended to the left; brackets on the right for the three spaces, each "1/3"; light gray marks for the eyes (below the brow line), the nose base and the mouth; the ball's lower edge clearly visible between the nose line and the chin |
| **Size** | 1600 × 2000 px (4:5) |
| **Labels** | "Hairline", "Brow line", "Nose line", "Chin line", "1/3" ×3. "Center line" only if it fits within six labels; otherwise it goes in the caption |
| **Brief** | *Portrait-format front view on white: a circle for the cranium; the center line continues below it to a small flat chin. Crimson horizontal lines at the hairline (two-thirds of the radius above the center), brow (center), nose (two-thirds of the radius below the center, inside the circle) and chin (one-third of the radius below the circle). Brackets mark three equal spaces. Simple gray marks for the eyes just below the brow line. Gray construction, ink jaw, no hair.* |
| **In the article** | "4. The brow, nose and chin lines". Caption: "Hairline to brow, brow to nose, nose to chin: three equal spaces in Loomis's construction. Measure the real face and adjust." |
| **File** | `loomis-method-front-view-guidelines-facial-thirds.png` |

### L4: Jaw construction, front and profile

| | |
|---|---|
| **Purpose** | The jaw attaches halfway around the ball, in front of the ear, and the face continues below the ball |
| **Principle** | Front and profile, same scale |
| **Elements** | **Jaw in crimson** per §1.6, in both views (start, corner, chin); ball, center line, nose and chin lines (gray); ear (ink); in profile, the side plane (gray fill) and the face contour (ink) |
| **Size** | 2000 × 1250 px |
| **Labels** | "Jaw line" (both views), "Chin line", "Ear" (profile) |
| **Brief** | *Two panels: front view and left-facing profile of the same sphere-based head. The jaw is crimson: in front view, from the sides of the head down to rounded corners and in to a flat chin below the sphere; in profile, from just in front of the ear down to the corner of the jaw and forward to the chin. Gray construction lines, ink ear and face contour, no shading.* |
| **In the article** | "5. The jaw and chin". Caption: "The jaw starts halfway around the ball, just in front of the ear, and reaches below the ball to the chin." |
| **File** | `loomis-method-jaw-construction-front-and-profile.png` |

### L5: Tilted up and tilted down

| | |
|---|---|
| **Purpose** | The guidelines are circles around a round form, so they curve when the head tilts |
| **Principle** | §1.6 tilt: 20° turn to the viewer's left; A tilted up 20°, B tilted down 20° |
| **Elements** | Ball, side plane (fill), center line (gray); **brow, nose and chin arcs in crimson**: ∩ in A, ∪ in B, turning back toward the ear around the side; A shows the underside of the jaw; B shows more of the top of the ball; small gray tilt arrows. **Revision 3 (owner review, 2026-12-01):** 2 × 2 layout, with three-quarter views on top and side views of the same tilt below (dashed level line); face marks; a fixed neck column with the head turning on a pivot inside it (Plate 7); brow and nose arcs only (the chin ellipse floats outside a tilted head). See `review.md` |
| **Size** | 2000 × 2300 px (revision 3; was 2000 × 1250) |
| **Labels** | "Tilted up", "Tilted down" (titles); "Lines arch" (A), "Lines sag" (B) |
| **Brief** | *Two panels of the same head built from a sphere, turned slightly to the viewer's left. Left: tilted up 20°, the brow, nose and chin guidelines are crimson arcs whose middles rise like an arch, and the underside of the jaw shows. Right: tilted down 20°, the arcs sag like a bowl and more of the top of the head shows. Arcs follow a 3D construction. No features, no shading.* |
| **In the article** | After the list in "Turning and tilting the head". Caption: "Tilt the head up and the guidelines arch; tilt it down and they sag." |
| **File** | `loomis-method-head-tilted-up-and-down.png` |

### L6: Front, three-quarter and profile construction (main illustration)

| | |
|---|---|
| **Purpose** | The whole method in one image. It is the article's main illustration and the source of the social card |
| **Principle** | §1.6 front, three-quarter and profile, same scale; the hairline, brow, nose and chin lines run across the whole sheet as faint gray lines so the views line up |
| **Elements** | Each view: ball, side plane (**crimson** with fill), center line, the four lines, jaw (ink), ear (three-quarter and profile), simple feature marks; title strip "The Loomis Method: Head Construction"; view names; small wordmark bottom right; credit line bottom left (§4) |
| **Size** | 2400 × 1500 px. Social card 1200 × 630 made from it, scaled down only |
| **Labels** | Title; "Front", "Three-quarter", "Profile"; on the front view only: "Brow line", "Nose line", "Chin line", "Side plane" |
| **Brief** | *A wide reference sheet: the same bald sphere-based head in front, three-quarter (40° to the viewer's left) and left-facing profile at identical scale. Faint gray lines for the hairline, brow, nose and chin run across the sheet. Crimson side planes: thin ovals, an ellipse, a full circle. The nose line sits inside the sphere and the chin below it. The ear sits just behind the side plane's middle, between the brow and nose lines. Title on top, view names below. No shading, no hair.* |
| **In the article** | `heroImage` plus social card. Intro caption: "The same construction in three views…". The unlabeled export is the `og:image` candidate |
| **Files** | `loomis-method-head-construction-front-three-quarter-profile.png`, `-unlabeled.png`, `loomis-method-og.png` |

**L6 lead-image variation (requested by the owner, 2026-12-01):**
`loomis-method-head-construction-hero.png`, 2400 × 1260 px (1.905:1, so a
1200 × 630 social card is a plain scale-down).
- The same three views as L6, larger, with the same faint guidelines and
  crimson side planes.
- Labels: only "Front", "Three-quarter", "Profile". The `-unlabeled` export
  has no text.
- Small wordmark bottom right. No title (the article's H1 carries it).
- **Social card (owner decision, 2026-12-01):** made from the minimally
  labeled hero, scaled down only, as `loomis-method-og.png` (1200 × 630).

---

## 3. L8: combined overview (approved)

- **What it is:** a composite of the approved L1–L6, made only after all six
  pass the drawing review.
  - Six numbered panels, 2 columns × 3 rows, in teaching order.
  - A one-line title under each panel.
  - Sheet title "The Loomis Method at a Glance", wordmark, credit line.
- **Size:** 2400 × 3000 px (4:5). Panels are scaled down only.
- **Built by:** a script like `scripts/blog-overview-realistic-eye.py`. The
  panels are composed, never redrawn.
- **Layout model:** the reference sheet shared on 2026-12-01 (numbered cards
  and captions), with our diagrams in place of its panels.
- **Placement:** a short "The method at a glance" section before "See the
  method in a full drawing".
  - Lazy-loaded.
  - The caption links to the full-size file.
  - Not the hero, not `og:image`.
- **File:** `loomis-method-at-a-glance-overview.png`.

## 4. Decisions on L7 and the credit line

**L7, common mistakes: approved by the owner on 2026-12-01.**
- It **supplements** L1–L6 and replaces none of them.
- Both mistakes follow directly from the book's rules and from geometry, so
  they can be drawn accurately.

| Pair | Mistake | Fix |
|---|---|---|
| (a) | A straight vertical center line on a head turned 40° | The center line curving with the ball (§1.6) |
| (b) | The chin drawn on the ball's outline (the ball as the whole head) | The chin one unit below the nose line, below the ball |

- **Not included:** "side plane on the wrong side". It is harder to show
  without a reference photo and adds less.
- **Two images, one per pair** (changed 2026-12-01 for phone legibility).
  - Each is 2000 × 1250 px, Mistake on the left and Fix on the right.
  - Red ✕ / green ✓ marks drawn as shapes.
  - Labels:
    - L7a: "Mistake" / "Fix", "Straight center line", "Curved center
      line" (shortened 2026-12-01 so it fits at the §1.4 size);
    - L7b: "Chin on the ball", "Chin below the ball".
  - Labels follow §1.4 (88 px; the earlier 68 px sub-labels were too small).
    Lines follow §1.3 (4 / 6 / 9 px).
- **Files:**
  - `loomis-method-mistake-straight-center-line.png` (L7a);
  - `loomis-method-mistake-chin-on-the-ball.png` (L7b);
  - plus a `-unlabeled` export of each.
- **Candidates exist** for L1–L7: made by `scripts/loomis-diagrams.py`
  (which replaces the earlier `scripts/loomis-l7-mistakes.py`), stored in
  `assets/blog-source/2026-12-loomis/candidates/`. Provenance, checks,
  deviations from this spec and the open drawing review are in
  [`review.md`](review.md).
- **Article:** both images follow the "Common problems" list in
  `draft.md`.

**Credit line:**
- **"Illustrations by Sketch Steps Team"** goes on L6 and L8 only if every
  diagram was drawn by team members.
- If an outside illustrator draws them, the wording is decided at delivery
  (for example "Illustrations commissioned by Sketch Steps").
- The answer is recorded in `review.md` before the line is added.

## 5. Production order and sign-off

1. Draw **L3 first.** It fixes the proportions every other diagram reuses.
2. A person who draws checks L3 against §1.6 and `draft.md`.
3. Draw L1, L2, L4, L5 and L6 from the same master head.
4. Drawing review of each diagram; record it in `review.md`.
5. Make the social card from L6, then L8 from all six.
6. Write the final alt text and captions from the finished images.
7. Nothing is published until the article's own review and the owner's
   approval (`assets.md`, "After the diagrams arrive").
