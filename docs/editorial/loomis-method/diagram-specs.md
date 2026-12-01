# Loomis method diagrams: visual specifications (for approval)

- **Status (2026-12-01):** proposal. **Nothing has been drawn or generated.**
  The owner approves or edits these specifications before production starts.
- **Article:** [`draft.md`](draft.md).
- **Requirements summary:** [`assets.md`](assets.md).

**How this file is organized:**
1. Rules shared by every diagram (§1).
2. One section per diagram, L1–L6 (§2).
3. The recommendation on an extra combined overview, L8 (§3).
4. Open accuracy questions that a person who draws must settle first (§4).

---

## 1. Shared rules (all diagrams)

### 1.1 Production method (recommended)

**Recommendation: vector line drawings** (Figma, Illustrator or Inkscape),
made by a team member or a commissioned illustrator. Why:
- The geometry has to be exact: equal thirds, aligned lines across views.
- Vector is easy to correct after the drawing review.
- Vector exports at any size, so nothing is ever upscaled.
- Labels stay real text: easy to fix, and legible.

**Alternatives:**
- **Sketch Steps itself:** generates stages from photos. It does not produce
  labeled construction diagrams of an idealized head, so it can't make these.
- **A general AI image generator:**
  - **not recommended**, and not allowed by `assets.md` unless the owner
    decides otherwise;
  - image models get construction geometry subtly wrong (unequal thirds,
    misplaced side planes) and garble text;
  - provenance is weaker.
  - **If the owner allows one:** generate only the unlabeled drawing, add
    every label and guideline in a vector editor, and the drawing review
    applies as for any other diagram.
- **Never:** trace or copy Andrew Loomis's book plates or any other
  tutorial's diagrams. Use original drawings only.

### 1.2 The head model

- **One generic adult head, used in every diagram:**
  - bald or hair only suggested;
  - neutral expression;
  - no features beyond simple marks;
  - not a likeness of any real person.
- **The same proportions in every diagram**, so readers can compare.
- **Scale:** ball diameter about 40–45 % of the image height in single-view
  diagrams.

### 1.3 Line and color system

| Element | Style (at 2,000 px width) | Color |
|---|---|---|
| Construction lines (ball, guidelines) | 3 px, solid | Graphite gray `#8C8C8C` |
| The concept taught in this diagram (one per diagram) | 5 px, solid | Crimson `#C81E3C` (brand accent) |
| Contour of the head / jaw | 5 px | Dark ink `#2B2B2B` |
| Hidden edges (far side plane, back of the ball) | 3 px, dashed 12/8 | Gray `#B5B5B5` |
| Flat areas (side plane) | Light fill, 10–12 % ink | `#EDEDED` |
| Background | Flat | White `#FFFFFF` (matches the eye overview) |

- No shading beyond the side-plane fill.
- No pencil texture: these are diagrams, not tutorial stages.

### 1.4 Labels

- **Font:** M PLUS Rounded 1c Bold (the site's card font, already in
  `assets/fonts`), or a plain sans-serif. Dark ink `#2B2B2B`.
- **Size:** cap height **≥ 3.2 % of the image width** (64 px at 2,000 px).
  - The figure shows at 321 px on a phone and up to about 640 px on desktop,
    so smaller labels are unreadable on phones.
  - The caption and the article text repeat every label's meaning.
- **At most 6 labels per diagram.**
  - Terms come from the glossary (`docs/editorial/standards.md` §3), with
    sentence case: "Cranium ball", "Side plane", "Center line",
    "Hairline", "Brow line", "Nose line", "Chin line", "Jaw line".
- **Leader lines:** 2 px, ending in a small dot on the element.
- **No brand mark** inside L1–L5. The wordmark goes only on L6 and L8, as on
  the eye overview.
- **Two exports for each diagram:**
  - labeled (used in the article);
  - unlabeled (kept as the master, and usable where Google advises
    against text in an image, e.g. `og:image`).

### 1.5 Files

| Item | Spec |
|---|---|
| Format | PNG (flat line art; smaller and sharper than JPEG here). Keep the vector source (`.fig`/`.ai`/`.svg`) in `assets/blog-source/2026-12-loomis/` |
| Color | sRGB |
| Folder | `public/blog/loomis-method/` |
| Names | As below; labeled version without a suffix, unlabeled version `-unlabeled` |
| Record per file | Author, tool, date, sha256, reviewer, kept in `docs/editorial/loomis-method/review.md` |

---

## 2. The six diagrams

### L1: Cranium ball and side plane

| | |
|---|---|
| **Educational purpose** | Shows that the method starts with a ball for the cranium (not the whole head), and that the sides of that ball are treated as flat. This is the core idea readers need before any guideline makes sense |
| **Angle / principle** | Panel A: plain ball. Panel B: the same ball in a three-quarter view (turned about 35–45° to the viewer's left), with one side plane cut off |
| **Visual elements** | **A:** one clean circle (contour ink), with a faint second sketch stroke to show it may be loose. **B:** the same circle; on the side facing the viewer (viewer's right), an oval or circle marking the cut side plane, in crimson with the light flat fill; the far side plane as a dashed oval just inside the left edge (mostly hidden). A small arrow between A and B. No center line, no features |
| **Size / ratio** | **2000 × 1250 px (16:10)**; A on the left, B on the right, equal size |
| **Labels** | "Cranium ball" (A), "Side plane" (B), "Hidden side plane" (B, dashed, optional) |
| **Brief** | *Two-panel line diagram on white. Left: a single circle representing the cranium of a human head, drawn in dark ink. Right: the same sphere seen in three-quarter view, turned to the viewer's left; on its right side a crimson oval with a light gray fill shows where the side of the sphere is sliced flat; the opposite side plane is indicated with a dashed gray oval near the left edge. A thin gray arrow from left to right. No face, no hair, no shading except the flat fill. Clean vector lines, generous white space.* **Size of the side-plane oval: see §4 Q1.** |
| **Use in the article** | Under "1. The cranium ball" (end of section 2 intro). Caption: "Start with a ball for the cranium, then slice off the sides: the flat area is the side plane." Alt text describes both panels |

### L2: The side plane in three views, with the ear

| | |
|---|---|
| **Educational purpose** | Teaches readers to read the head's turn from the side plane, and where the ear goes. It also supports the text "the visible side plane is on the side the head turns away from" |
| **Angle / principle** | Same head (ball + side plane + center line + brow and nose lines) in **front**, **three-quarter** (turned to the viewer's left) and **profile** (facing left) |
| **Visual elements** | Each view: ball (gray), center line (gray; curved in 3/4, at the edge in profile), brow line and nose line (gray, short), side plane in **crimson with fill**. **Front:** side planes as two narrow curves near the left and right edges. **3/4:** one clear oval on the viewer's right; the far one hidden. **Profile:** the side plane almost a full oval. **Ear:** a simple C-shaped mark at the back part of the side plane, top near the brow line, bottom near the nose line (dark ink), in the 3/4 and profile views. Same scale and same horizontal line heights across all three views |
| **Size / ratio** | **2400 × 1300 px (about 1.85:1)**; three equal columns. On phones each head is about 105 px wide, so the labels go only on the profile view |
| **Labels** | View titles under each: "Front", "Three-quarter", "Profile". On the profile view only: "Side plane", "Ear" |
| **Brief** | *Three-column line diagram on white showing one generic bald head built from a sphere: front view, three-quarter view turned to the viewer's left, and left-facing profile, all at the same scale with horizontal guidelines aligned. In each view, the flat side plane is a crimson oval with light gray fill: two thin slivers at the edges in front view, one clear oval in three-quarter view, an almost full oval in profile. A simple ear shape sits at the back of the side plane, between the brow and nose lines, in the three-quarter and profile views. Gray construction lines, dark ink contours, no shading, no hair.* |
| **Use in the article** | Under "2. The side planes", after the bullet list. Caption: "The side plane shows which way the head is turned. The ear sits toward the back of it." |

### L3: Front-view guidelines and facial thirds

| | |
|---|---|
| **Educational purpose** | The reference diagram for proportions: where the hairline, brow, nose and chin lines go, and the idea of roughly equal thirds. Also the strongest stand-alone Images candidate for "face proportions" |
| **Angle / principle** | Straight front view, level head |
| **Visual elements** | Ball (gray); center line (gray) through the ball and down to the chin; side-plane edges as narrow curves; jaw contour (dark ink) to a small flat chin on the center line. **Four horizontal lines in crimson, extended beyond the head on one side:** hairline, brow line, nose line, chin line. On the right side, a bracket for each of the three spaces, each marked "1/3". Simple marks for brows, nose base and mouth, so the lines read as features (optional, gray) |
| **Size / ratio** | **1600 × 2000 px (4:5, portrait)**: fills the phone width and gives the most label space. Good Images shape |
| **Labels** | "Hairline", "Brow line", "Nose line", "Chin line", "Center line", "1/3" ×3 |
| **Brief** | *Portrait-format front-view construction diagram of a generic adult head on white: a circle for the cranium, a vertical center line continuing below the circle to a small flat chin, jaw lines from the sides of the circle down to the chin. Four crimson horizontal guidelines (hairline, brow line, nose line, chin line) extend to the left with text labels; on the right, three brackets mark the three spaces between them as roughly equal, each labeled "1/3". Gray construction lines, dark ink jaw contour, optional light gray marks for eyebrows, nose and mouth. No hair, no shading.* **Line positions: see §4 Q2** (this is the one that must match the article text exactly) |
| **Use in the article** | Under "4. The brow, nose and chin lines". Caption: "Hairline to brow, brow to nose, nose to chin: roughly equal thirds. Measure the real face and adjust." Candidate for a later "face proportions" section in the face tutorial (separate approval) |

### L4: Jaw construction, front and profile

| | |
|---|---|
| **Educational purpose** | Shows how the jaw hangs from the ball and side planes, and that the face continues below the ball (a common beginner mistake is putting the chin on the circle) |
| **Angle / principle** | Front view and left-facing profile, side by side, same scale |
| **Visual elements** | **Front:** ball and center line (gray); jaw lines in **crimson** from the lower ends of the side-plane curves down and inward to a small flat chin on the center line, at the chin line (gray horizontal). **Profile:** ball, side plane (gray fill); jaw line in **crimson** from below the ear (back of the side plane, around nose-line height) down and forward to the chin; front of the face from brow down to chin as a simple profile contour (dark ink); chin line gray. The ear as in L2 |
| **Size / ratio** | **2000 × 1250 px (16:10)** |
| **Labels** | "Jaw line" (both views), "Chin line", "Ear" (profile) |
| **Brief** | *Two-panel line diagram on white: a front view and a left-facing profile of the same generic bald head built from a sphere. In both, the jaw is drawn in crimson: in front view, two lines run from the sides of the sphere down and inward to a small flat chin on the vertical center line; in profile, the jaw runs from just below the ear, at the back of the flat side plane, down and forward to the chin. Gray construction lines (sphere, center line, chin line), dark ink face profile, simple ear shape, no hair, no shading.* **Jaw start point: see §4 Q3** |
| **Use in the article** | Under "5. The jaw and chin". Caption: "The jaw hangs below the ball: from the side planes in front view, from below the ear in profile." Also illustrates the mistake "the ball drawn as the whole head" |

### L5: Tilted up and tilted down

| | |
|---|---|
| **Educational purpose** | Shows that the guidelines are drawn on a round form, so they curve when the head tilts. This is the main reason the method works for angles. It also illustrates the article's "arch" and "bowl" description |
| **Angle / principle** | The same head, slightly turned (about 15–20° to the viewer's left, so the curves read as three-dimensional): **A** tilted up (chin raised about 20°), **B** tilted down (chin lowered about 20°) |
| **Visual elements** | Ball, side plane (gray fill), center line (gray). **Brow, nose and chin lines in crimson, drawn as curves following the ball:** in A they **bow upward in the middle (∩, arch)**, the underside of the jaw is visible, and the chin is closer to the nose line in projection. In B they **sag in the middle (∪, bowl)**, more of the top of the ball shows above the hairline, and the chin tucks in. Small curved arrows show the direction of tilt |
| **Size / ratio** | **2000 × 1250 px (16:10)** |
| **Labels** | "Tilted up", "Tilted down" (titles); "Guidelines arch" (A), "Guidelines sag" (B) |
| **Brief** | *Two-panel line diagram on white of one generic bald head built from a sphere, turned slightly to the viewer's left. Left: head tilted up about 20 degrees; the brow, nose and chin guidelines are crimson curves that bow upward in the middle like an arch, and the underside of the jaw is visible. Right: the same head tilted down about 20 degrees; the guidelines sag in the middle like a bowl, and more of the top of the head is visible. Gray sphere and center line, light gray side plane fill, small gray arrows showing the tilt direction, no features, no hair, no shading.* **Curve direction: see §4 Q4** |
| **Use in the article** | Under "Turning and tilting the head", after the bullet list. Caption: "Tilt the head up and the guidelines arch; tilt it down and they sag." |

### L6: Front, three-quarter and profile construction (hero)

| | |
|---|---|
| **Educational purpose** | The one-image summary of the method: the full construction of the same head in the three most-drawn views. It's the article's hero image and the main Google Images asset for "loomis method" / "loomis head", where construction sheets dominate (PR #20 §9) |
| **Angle / principle** | Front, three-quarter (turned to the viewer's left about 40°), left-facing profile; level head; same scale; **horizontal guidelines aligned across all three views** (this alignment is itself a lesson) |
| **Visual elements** | Each view: ball, side plane (crimson with fill), center line, hairline / brow / nose / chin lines (gray, continuous across the sheet as faint lines behind the heads), jaw (dark ink), ear (3/4 and profile), simple feature marks (gray). Title strip at the top: "The Loomis Method: Head Construction". View names under the heads. Wordmark small at the bottom right, and the line "Original diagram by Sketch Steps" at the bottom left (wording to confirm with the owner) |
| **Size / ratio** | **2400 × 1500 px (16:10).** The social card is made from it, scaled down only (`scripts/blog-og-ja-v2.mjs` pattern) |
| **Labels** | Title; "Front", "Three-quarter", "Profile"; on the front view only: "Brow line", "Nose line", "Chin line", "Side plane" (four, kept short) |
| **Brief** | *Wide reference sheet on white showing the Loomis construction of one generic bald adult head in three views at identical scale: front view, three-quarter view turned to the viewer's left, and left-facing profile. Each head: a sphere for the cranium, the flat side plane as a crimson oval with light gray fill (slivers in front view, one oval in three-quarter view, almost full in profile), a vertical center line that curves around the sphere in three-quarter view, the jaw down to a small flat chin, a simple ear at the back of the side plane. Faint gray horizontal lines for hairline, brow, nose and chin run across the whole sheet so the three views line up. Title at the top, view names below each head, a few labels on the front view only. Clean vector lines, no shading, no hair.* |
| **Use in the article** | `heroImage` (top of the article) and source of the social card. Caption-equivalent text in the intro: "The same construction in three views…". The **unlabeled** export is the candidate for `og:image` if the owner later follows Google's no-text advice for preferred images |

---

## 3. Recommendation: an additional combined overview (L8)

**Recommendation: yes, but as a composite of the six approved diagrams,
not a new drawing.** Make it only after L1–L6 have passed the drawing review.

| | |
|---|---|
| **Why** | For "loomis method", Google Images shows construction diagrams and sequences (PR #20 §9, chips "Step by step", "Construction", "Front", "Profile"). A single sheet that walks from the ball (L1) to the angles (L6) works as a standalone reference in Images, the way the labeled 9-step eye overview does. Each panel is already reviewed, so it adds no new accuracy risk |
| **Content** | Six numbered panels, 2 columns × 3 rows, in teaching order: 1 Ball and side plane (L1), 2 Side plane by view (L2), 3 Guidelines and thirds (L3), 4 Jaw (L4), 5 Tilt (L5), 6 Three views (L6). One short title per panel, under it (as on the eye overview). Sheet title "The Loomis Method at a Glance", wordmark, origin line |
| **Size / ratio** | **2400 × 3000 px (4:5)**. Panels scaled **down** only from the approved masters; the labels inside the panels get small, so the panel titles carry the meaning |
| **Built by** | A script like `scripts/blog-overview-realistic-eye.py` (compose, never redraw) |
| **Use** | Near the end of the article, in a short "The method at a glance" section before "See the method in a full drawing", with a caption and a link to the full-size file, as in the eye article. **Not** the hero (L6 stays the hero) and not `og:image` |
| **Costs / risks** | About 0.6–1 MB extra (lazy-loaded, below the fold). It repeats content already on the page, which is acceptable for a summary graphic but is a reason to keep it to one. It has text in the image, which is fine for an in-article image (Google's no-text advice is about the *preferred* image metadata) |

**Not recommended:** a collage built before the panels are approved, or a
second overview in another layout. One overview per article keeps the image
set free of near-duplicates.

L7 (common mistakes) stays **optional**. Brief, if wanted later: two
before/after pairs (a straight vs. a curved center line on a turned head; the
side plane on the wrong vs. the correct side), 2000 × 1250 px, red ✕ and
green ✓ marks, labels "Mistake" / "Fix".

---

## 4. Accuracy questions to settle before drawing

A person who draws must answer these. Then the text in `draft.md` and these
specifications are aligned, and only after that does drawing start.

| # | Question | Why it matters |
|---|---|---|
| Q1 | **How big is the side-plane cut** relative to the ball? Many Loomis-based teaching versions show it as a circle roughly two-thirds of the ball's diameter, but this varies by source | L1, L2 and L6 must use one consistent size |
| Q2 | **Where exactly do the hairline, brow line and nose line sit?** The draft says the brow line crosses the middle of the ball and the nose line sits at the bottom of the ball. Many Loomis-based explanations instead tie hairline, brow and nose to the **top, middle and bottom of the side-plane circle**, with the chin one equal unit below the nose line. These are not identical, because the side plane is smaller than the ball | L3 must show one version, and the article text must say the same thing. **The draft text may need correcting** |
| Q3 | **Where does the jaw start** in profile: at the back-bottom of the side plane, below the ear? And in front view, at the lower ends of the side-plane curves? | L4 and L6 |
| Q4 | **Curve direction on tilt:** tilted up = guidelines bow upward in the middle (arch); tilted down = they sag (bowl). This follows from the geometry (the front of the face moves up or down while the sides stay), but the reviewer should confirm it against the diagrams | L5 and the text under "Turning and tilting the head" |
| Q5 | **Ear height:** top near the brow line, bottom near the nose line, at the back of the side plane. Confirm for the generic head | L2, L4, L6 |
| Q6 | **The book facts** in the article (Loomis 1892–1959; *Drawing the Head and Hands*, 1956; *Fun with a Pencil*, 1939) need a citable source | Article text (standards §2) |

## 5. Approval checklist (owner)

- [ ] Production method (§1.1): vector by a person (recommended), or other
- [ ] Head model, line and color system, label size (§1.2–1.4)
- [ ] L1–L6 specifications (§2), including sizes and ratios
- [ ] L8 combined overview: yes / no (§3)
- [ ] L7: now / later / never
- [ ] Who answers Q1–Q6 (§4), and who reviews the finished diagrams
- [ ] Origin line wording on L6/L8 ("Original diagram by Sketch Steps"?)
