# Loomis diagrams: provenance and drawing review

There is one row per file. **No file is approved until its drawing-review row
is filled in.** Specs: [`diagram-specs.md`](diagram-specs.md). Accuracy
basis: [`accuracy-review.md`](accuracy-review.md).

## Status: approved by the owner (2026-12-02) and published with the article

- The visual design is frozen (below) and the owner approved every file on
  2026-12-02 (table at the end).
  - Masters: `assets/blog-source/2026-12-loomis/candidates/`.
  - Since 2026-12-02 the labeled files, the L6 hero, L8 and the social card
    are also in `public/blog/loomis-method/`, used by the draft article. They
    become reachable only when PR #21 is merged.
  - Nothing is published.
- **Owner decision (2026-12-01):**
  - keep the script-generated L7a/L7b as candidates for the final
    illustrations, and make L1–L6 the same way;
  - redraw by hand only for a clear educational, anatomical or visual
    problem;
  - passing the automated checks does not make a diagram final.

## Design freeze (2026-12-02)

**Owner's third visual review (2026-12-02):** the owner approved the **visual
design and presentation** of L1, L2, L3, L4, L6, L7a, L7b, the L6 hero and the
social card. This is a visual approval only.
- **The drawing-accuracy review by a person who draws is still outstanding**
  for every file. The table at the end stays "Pending drawing review".
- The owner raised one concern, about L5 (below).

### L5 check: head-to-neck transition and pivot

The owner found the neck join mechanical, especially in the tilted-up head, and
asked whether the side-view neck orientation fits the head-pivot explanation.
Checked by computation and by eye, against Plate 7 (p. 29) and its text
(p. 23):

| Check | Result |
|---|---|
| Pivot inside the neck in all four L5 views | **Yes.** Pivot x / neck span, in R: up 3/4 −0.03 / −0.56…0.43; up side −0.10 / −0.67…0.27; down 3/4 0.13 / −0.40…0.59; down side 0.38 / −0.19…0.75 |
| Neck orientation in the side views | **Consistent.** The neck is the same still column in both tilts (15° forward lean); only the head turns about the pivot, as the book says |
| Tilted-up 3/4: chin corner lines up with the neck's left edge | A coincidence of that angle (−0.57 vs. −0.54 R), geometrically correct; not changed |
| **Tilted-up side view: the skull outline stopped short of the back of the neck** | **Genuine defect.** A gap in the contour let the gray ball show between the skull and the neck, which made the join look mechanical. The book has the neck meet the base of the skull |

- **Correction (minimal):** in the two L5 side views the skull's outline now
  runs on to the point where the back of the neck meets the ball. Code:
  `Panel.skull_end`, set from `neck_silhouette` in `L5`.
- **Unchanged:** the 3/4 views (pixel-identical), the guidelines, the pivot,
  the neck and every other file (checksums identical).
- **Not changed, by design:** a simple column, no muscles, crease or Adam's
  apple. A fuller neck is a matter for the drawing review, not a defect.
- **Before/after:** review package `loomis-diagram-review-v3/17-l5-neck-join-before-after.png`.
- L5's visual design is frozen with this one correction; the owner confirms it
  with the L8 review.

### What "frozen" means

- The approved designs are fixed by checksum in
  `assets/blog-source/2026-12-loomis/frozen.sha256` (labeled, unlabeled and
  the social card).
- `scripts/loomis-overview.py` (L8) stops if any of its six inputs differs
  from the frozen file.
- A later change to a frozen file needs a reason (the drawing review, or a
  genuine educational or anatomical problem), a new checksum here and the
  owner's look.
- Freezing is **not** the drawing review. It records the visual design that
  the drawing review will check.

### L8: combined overview (made 2026-12-02)

- `loomis-method-at-a-glance-overview.png`, 2400 × 3000 (spec §3).
- **Built by** `scripts/loomis-overview.py` from the six frozen, labeled
  L1–L6 files. Each is **scaled down only** (LANCZOS) into its panel; nothing
  is redrawn or cropped.
- **Added:** the sheet title, a numbered one-line title per panel (the
  article's section names) and the wordmark.
- **Deviations from spec §3:**
  - made before the drawing review, at the owner's request (2026-12-02); it
    is rebuilt if any panel changes;
  - **no credit line**, because the credit wording waits for the drawing
    review (§4).
- **Limitation:** the portrait panels (L3, L5) are small in the 2 × 3 grid;
  their labels are about 25 px high in the 2400 px file. The article links
  the full-size file, and each diagram also appears full size in the text.

## Revision 3: owner's second visual review (2026-12-01)

The five points the owner raised are handled as follows. Everything stays
**pending drawing review**; nothing is approved. L8 is not made.

### 1. L5 neck reference: investigated, added

- **Source checked:** *Drawing the Head and Hands*, **Plate 7, "Action of
  the head on the neck"** (p. 29), and its text (p. 23). The text says:
  - the head turns on a pivot at the top of the spine, at the base of the
    skull;
  - the pivot is "well inside the roundness of the neck and deep under the
    skull";
  - it is "a little back of the center line of the neck";
  - tipped back, the neck creases at the base of the skull; tipped forward,
    the Adam's apple drops into the neck.
- **What was drawn:**
  - a plain neck column that **stays still**;
  - the head turns about a pivot under the ear, inside the neck, a little
    behind its center line. The same model is used; only the neck is
    shifted to match the pivot.
  - Two contour lines only: no muscles, crease or Adam's apple.
- **Why it was kept (compared with and without):**
  - Without a neck, the tilted-up head read as a bowl and the direction of
    the tilt was easy to miss.
  - With it, the head visibly rides up off the neck (tilted up) or drops in
    front of it (tilted down). That is the book's point about this movement.
  - The guidelines are unchanged: brow and nose arcs on the head's surface,
    at the spec's ±20°.
- **Approximations (by eye from Plate 7, not measurements from the book):**
  - pivot at (0, −0.70 R, −0.15 R), under the ear at about the nose line;
  - neck center 0.10 R in front of the pivot;
  - neck half-width 0.50 R, half-depth 0.47 R;
  - a 15° forward lean of the column;
  - the neck ends without a base (no shoulders).

### 2. L5 side views enlarged: new 2 × 2 layout

- **Size:** L5 is now 2000 × 2300 px.
  - Top row: the three-quarter heads (ball radius 270 px).
  - Bottom row: side views of the same tilt (ball radius 230 px, up from
    88 px), each with a dashed level line through the ball's center.
- **At 321 px phone width,** a side-view ball is about 74 px across (it was
  about 30 px), plus its neck.
- **In the side views,** the brow and nose lines are straight and clearly
  tilted against the level line.
- Eye marks are left out of the side views, as in the other profile views.

### 3. Social card: the minimally labeled L6 hero

- `loomis-method-og.png` (1200 × 630) is `loomis-method-head-construction-hero.png`
  scaled down. No other change. The ratio is the same, so there is no crop.
- **Text on the card:** only "Front", "Three-quarter", "Profile" and the
  small wordmark. No title and no construction labels.
- **Status:** a candidate in `assets/blog-source/…/candidates/`, not in
  `public/`. It is not wired into the article.

### 4. L3 and L7b compared with the reviewed versions (commit `650fa96`)

| Check | Result |
|---|---|
| Hairline, brow, eye, nose, mouth and chin levels | **Identical** (same constants; the crimson level lines are the same pixels) |
| Flat side edges (x = ±0.745 R) above the jaw | Same line. In L3, a pixel diff shows 1 px anti-aliasing shifts along these edges from just above the brow down, because the outline now passes through slightly different points on the same straight edge. **Not a shape change** |
| Three equal thirds; brackets | **Identical** |
| Chin: height and flat width (±0.2 R) | **Identical** |
| Eyes, ears, side planes, center line | **Identical** |
| Jaw edge between the nose line and the chin (front view) | **Changed**. Half-width in R at each height, before → now: −0.80: 0.70 → 0.72; −0.90: 0.66 → 0.70; **−1.00: 0.60 → 0.66**; −1.10: 0.51 → 0.53; −1.20: 0.36 → 0.38; −1.33: 0.20 → 0.20 |
| L7b mistake panel | **Identical jaw** (the mistake head uses its own jaw) |

- **Conclusion:** the facial proportions the diagrams teach are preserved.
  - The only visible change is a slightly fuller lower face with rounder jaw
    corners: at most 0.06 R wider, at the corner.
  - It comes from the shared jaw that was reworked for L4.
- Side-by-side and overlay images are in the review package
  (`compare-L3-…`, `compare-L7b-…`).

### 5. Anatomical approximations (by eye; for the illustrator)

| Item | Where | Values (units of R) | Book basis |
|---|---|---|---|
| **Jaw corner** | All views | Corner at y = −1.0, half-width 0.66; rounded through (0.70, −0.88) → (0.66, −1.0) → (0.56, −1.08); lower jaw line via (0.42, −1.18), (0.28, −1.27) to the chin (0.2, −1.33). In profile, the back of the jaw goes from z = +0.12 at the start to 0.0 above the corner | Start in front of the ear and chin height are book rules (Plates 1–3, 18). Corner height and shape: **by eye** (open point Q3) |
| **Far cheek (three-quarter contour)** | L2, L5, L6, L6 hero, L7a | Face edge through (0.70, −0.30, 0.66), cheekbone (0.72, −0.44, 0.60), hollow (0.66, −0.74, 0.48), jaw (0.56, −1.08, 0.50), chin (0.2, −1.33, 0.70) | **By eye.** The book draws this contour freehand |
| **Nose wedge** | Three-quarter views | Ridge = the profile line (y from −0.1 to −2/3; tip at z = 1.16). Wing: one curve from the base center to (0.14, −0.65, 0.91), back up to (0.12, −0.56) | Nose between the brow and nose lines on the center line: book rule. Size, tip depth and wing: **by eye** |
| **Profile face line** | Profile views | 18 points between the hairline and the chin (`PROFILE_FACE`) | Levels are book rules; the shape is **by eye** |
| **Neck** | L5 only | See point 1 | Pivot rule: Plate 7 text. Sizes: **by eye** |

## Revision 2: owner's visual review (2026-12-01)

The owner reviewed the eight candidates.
- **Suitable:** L1 and L3. L7b communicates clearly.
- **To improve:** L2, L4, L5, L6, L7a, plus a lead-image variation of L6.

These are **visual review findings, not final anatomical judgments**. Every
change below is a candidate for the illustrator's or reviewer's check.

| Finding | Change in `scripts/loomis-diagrams.py` | Basis | Illustrator check |
|---|---|---|---|
| **L2, L6, L7a:** the three-quarter head looks like a geometric helmet | (1) The far contour below the side plane follows a **face edge**: cheekbone, a slight hollow, jaw, chin. Before, the convex hull drew it as one straight line. (2) The **nose** is a simple wedge: its ridge is the profile line already used in profile views; its base sits on the nose line | Construction: the nose between the brow and nose lines, on the center line (Plates 1–3). The face-edge shape and the nose wing are **by eye** | Face-edge points; nose size and wing |
| **L4:** jaw corner and transition to the chin too simple, especially in profile | The jaw curve now has a **rounded corner** at the same height (−1.0 R) and a lower jaw line rising gently to the chin. In profile the back of the jaw slopes slightly back before the corner. Same start (in front of the ear) and same chin height | Start and chin are book rules; the corner height is by eye (open point Q3), as before. No new measurement is presented as a rule | Corner rounding; slope of the lower jaw line |
| **L5:** up and down tilts not clear enough (the main correction) | (1) Face marks added: eyes, nose wedge, mouth. The face's direction now shows, and the ear sits lower than the nose when tilted up and higher when tilted down. (2) A **small side view** of the same tilt (same model, profile) beside each head, with a dashed level line, shows the orientation directly. (3) Brow and nose arcs only, both on the head's surface; their depth comes from the projection | Spec §1.6 tilt: 20° turn, ±20° tilt, **unchanged**. A 30° version was tried and rejected: the chin rises above the ball's lower edge, and without a neck the tilted-up head reads as a cup | Whether a neck (not in the approved geometry) should be added; whether the tilt should increase once a neck exists |
| **L6:** three-quarter clarity, plus a cleaner variation for the lead image and social preview | Three-quarter head improved as for L2. **New `L6hero`** (2400 × 1260 = 1.905:1, so a 1200 × 630 card is a plain scale-down): the three views larger, faint guide lines, crimson side planes, only the view names, small wordmark. The `-unlabeled` export has no text at all | Same geometry as L6 | Choice of labeled or unlabeled for social |
| **L7a:** check the center line and the difference from the mistake | Checked by computation (40° turn): brow −0.643 R, nose −0.562 R, chin −0.482 R (= spec §1.6); top of the meridian at the ball's pole. Eyes either side of the line, about equally foreshortened; nose and mouth centered on it. In the mistake the near eye (0.21–0.45 R) still lands in the side plane (edge at 0.14 R). The nose wedge now makes the fix's line visibly run down the nose | Spec §1.6 | None beyond the general review |

**Side effects, kept for consistency (one head model):**
- **L3 and L7b fix:** the shared jaw shape changed in the front views
  (rounded corners and a slightly wider lower face). The levels, the thirds
  and the chin position are unchanged. The owner approved the earlier look,
  so please compare.
- **L1:** unchanged (same checksum).

**Not made:** L8 and the social card (`loomis-method-og.png`).

## How they were made

- **Builder:** `scripts/loomis-diagrams.py`, written with AI assistance
  (Claude) on 2026-12-01. It replaces `scripts/loomis-l7-mistakes.py` and
  its `l7-drafts/` output, which are deleted.
- **One 3D construction** in units of the ball radius R, built from
  `diagram-specs.md` §1.6:
  - a sphere;
  - two side cuts (circles of radius 2/3 R at x = ±0.745 R);
  - the book's unit spacing (hairline +2/3 R, brow 0, nose −2/3 R, chin
    −4/3 R);
  - a jaw curve;
  - a face plane;
  - a profile face line.
- **Each view:** the model is rotated (tilt, then turn) and projected
  orthographically, then drawn with Pillow at 2× and reduced.
  - The head outline is the convex hull of the projected construction.
  - Lines on the far side are hidden.
- **Not used:**
  - an image-generation model;
  - photos;
  - tracing;
  - any existing diagram.
- **Reproducible:** run `python3 scripts/loomis-diagrams.py` (all) or
  `python3 scripts/loomis-diagrams.py L3 L7a` (some). It writes a labeled and
  an `-unlabeled` file for each diagram.

## Accuracy review of the candidates (2026-12-01, by the builder, not the drawing review)

### L7a and L7b: reviewed against the specs; problems found and fixed

| # | Found | Fix in the script |
|---|---|---|
| 1 | Sub-labels were 68 px: a cap height of 2.5 % of the width, below §1.4's 3.2 %. At phone width that is about 8 px | Every label is now sized from the rule: 88 px at 2000 px. L7a's fix label is shortened to "Curved / center line" so it fits |
| 2 | Eye marks on the turned head were flat dashes, not foreshortened | The eye ends are points on the sphere's surface, projected, so the far eye is shorter |
| 3 | A hull point below the chin made a false neck shape | The cheek point is moved inside the jaw (y = 0.86 × chin) |
| 4 | The jaw's start ran into the ear outline | The jaw starts slightly forward of the ear (z = 0.12 R) |
| 5 | In the spec, the three-quarter center line at the nose line said −0.48 R (the ball's own meridian). The drawing follows the face plane, at −0.56 R | Spec §1.6 corrected; the drawing was already right |

**Does each pair show the difference?**
- **L7a:** the mistake's straight red line runs down the middle of the ball,
  and its eyes are centered on it, so the near eye lands in the side plane.
  The fix's line curves over the ball and comes down the face, with the
  features around it.
- **L7b:** the mistake's jaw closes on the circle, and its red third bracket
  is visibly shorter than the two above. The fix's chin sits one unit below
  the nose line, with three equal brackets and the ball's lower edge visible
  above the chin.
- ✕/✓ marks plus the words "Mistake"/"Fix" carry the meaning, so color is
  not the only signal.

### L1–L6: first render, problems found and fixed

| Diagram | Found | Fix |
|---|---|---|
| L2, L3, L6 (front views) | The jaw was drawn twice, slightly offset (outline hull plus jaw curve), and angular at the cheeks | The jaw curve now runs along the side-plane edge and turns in at the corner, so the outline and the jaw coincide. The lower-cheek hull point is inside the front jaw |
| L1, L4 | Leader lines crossed the label text | A leader now starts at the side of the label facing its target |
| L2 | "Ear" was cut off at the right edge, and the views left a large empty band above the titles | New view positions and label places |
| L5 | The back halves of the nose and chin ellipses showed as extra arcs; the far jaw and the chord across the hidden side plane were drawn | Only the front half of a face ellipse is drawn; hidden jaw sides and hidden side-plane chords are skipped |
| L5 | The chin ellipse (0.55 R half-width) is wider than the chin, so on a tilted head it floats outside the outline | L5 shows the brow and nose arcs only (see deviations) |
| L6 | No guideline or side-plane labels | "Hairline", "Brow line", "Nose line", "Chin line" at the left ends of the sheet-wide lines, and "Side plane" |

### Checked against §1.6 (by computation)

| Item | Result |
|---|---|
| Levels | Hairline +2/3 R, brow 0, eyes −1/6 R, nose −2/3 R (inside the ball), chin −4/3 R (below it). Three equal spaces in L3 and the L7b fix |
| Side plane | Circle of radius 2/3 R at x = ±0.745 R: a narrow oval in front view, an ellipse centered at +0.57 R (semi-axes ≈ 0.43 × 0.67 R) at 40°, a full circle in profile |
| Ear | Front edge on the side plane's vertical middle line; from the brow line to the nose line |
| Jaw | Starts on the side plane at −1/3 R, in front of the ear (z = +0.12 R); corner at −1.0 R; flat chin at −4/3 R |
| Three-quarter center line | Brow −0.64 R, nose −0.56 R, chin −0.48 R |
| Tilt (L5) | 20° turn, ±20° tilt; the arcs arch (up) and sag (down). Because they are projected, their depth equals the §1.6 values without exaggeration |

### Phone width (321 px), checked with a downscaled preview of every labeled file

- Every label and view title is readable.
- Construction lines are faint but visible; crimson lines are about 1.4 px.
- The L6 wordmark is too small to read at that width. It is a logo, not a
  teaching label.

### Deviations from `diagram-specs.md` (for the reviewer to accept or change)

1. **L5** has no chin arc (the reason is in the table above). The spec lists
   brow, nose and chin arcs. The underside of the jaw shows only as the
   outline, not as a separate plane. Revision 2 adds face marks and a small
   side view of the same tilt; neither is in the spec.
2. **L6** labels the four sheet-wide guideline levels at their left ends (they
   cross the front view there). "Side plane" points to the three-quarter
   view, because the front view's side plane is too thin to point at. The
   spec says "on the front view only".
3. **L6** has no credit line. It waits for the credit decision
   (`diagram-specs.md` §4).
4. **L4** draws all four guidelines in gray. The spec lists only the nose and
   chin lines.

### Known limitations (remain after this review)

1. **Orthographic, eye level, no perspective.** The brow and nose lines are
   straight in level views. Loomis often draws from slightly above eye level,
   where they curve gently.
2. **Simple marks only.** The ear is a simple C-shape; the eyes, nose and
   mouth are dashes.
3. **Placed by eye within the book's levels:**
   - the jaw-corner height (−1.0 R) and its width;
   - the profile face line (brow, nose, lips, chin);
   - the far cheek contour of the turned head.
   This is open point Q3 in `accuracy-review.md`.
4. **The face below the brow is a flat plane,** from z = R at the brow to
   z = 0.75 R at the chin. So the three-quarter face edge and center line are
   straight below the brow, with no brow ridge or cheekbone.
5. **The outline is a convex hull,** so it can't show concave contours such
   as the temple or the dip under the cheekbone.
6. **The side plane's size** (radius 2/3 R) is a common teaching convention,
   not a rule from the book.
7. **Front-view side planes** are drawn as narrow ovals (a convention). Edge
   on, a true projection would be a line.
8. **Three-quarter face edge and nose wedge** (revision 2) are placed by eye
   within the book's levels; the nose has no nostril or wing detail beyond a
   single curve.
9. **Neck only in L5,** as a plain column (revision 3). No neck elsewhere.
   No muscles, crease or Adam's apple.
10. **Resolved in revision 3:** the L5 side views are now about 74 px
    across at phone width, up from about 30 px.

## Files (frozen designs, 2026-12-02; same as `frozen.sha256`, plus L8)

| File | Pixels | sha256 |
|---|---|---|
| `loomis-method-cranium-ball-and-side-plane.png` (L1) | 2000 × 1250 | `5db63b3b4e46d4f297cd1f94f66dcfaaf0e710142816ffaaef98949e8844dc86` |
| `loomis-method-cranium-ball-and-side-plane-unlabeled.png` | 2000 × 1250 | `7559373f5694edcb72adbe43402a3264609b3aa2b08e2d5238ca1f2fe6da3220` |
| `loomis-method-side-plane-front-three-quarter-profile.png` (L2) | 2400 × 1300 | `eeaceb2901e1b93f332a1d5b5d73a06c08b6a71a3b700a0a013d50e4aefd07c5` |
| `loomis-method-side-plane-front-three-quarter-profile-unlabeled.png` | 2400 × 1300 | `b0d5447e0607a0bdc39a900fdbf860d14b4a7706662d0d78e09d8835ff0083cc` |
| `loomis-method-front-view-guidelines-facial-thirds.png` (L3) | 1600 × 2000 | `c2e7700e576d177b52135b89f251cce8bf825818718ebbf1c44627e4abf40a7f` |
| `loomis-method-front-view-guidelines-facial-thirds-unlabeled.png` | 1600 × 2000 | `381d75b7847c3cbc9c4a9f98b01aa60107c4ea05b6b1e20aa8b6f6f79b5f9a38` |
| `loomis-method-jaw-construction-front-and-profile.png` (L4) | 2000 × 1250 | `96c206d98467f8563e6c4e33ccec65721a07eb633e2b6ea26b504aee507a8463` |
| `loomis-method-jaw-construction-front-and-profile-unlabeled.png` | 2000 × 1250 | `ea9f511940309de3df9f9b73d0b6e0ab63bee866744bfa43ddf2b343d489b0bf` |
| `loomis-method-head-tilted-up-and-down.png` (L5, neck join corrected 2026-12-02) | 2000 × 2300 | `d500dfe573407475df8b4941994667a8ec0293e07fab193f55f0999580efcb95` |
| `loomis-method-head-tilted-up-and-down-unlabeled.png` | 2000 × 2300 | `b8464b3c5b221aa6e993fd957c8b37373892801f01ecd143810697400943fd2c` |
| `loomis-method-head-construction-front-three-quarter-profile.png` (L6) | 2400 × 1500 | `6d42e7d74e7424b8642490f48bef29b3ffe0d173c58753b123e4017bc26a34bb` |
| `loomis-method-head-construction-front-three-quarter-profile-unlabeled.png` | 2400 × 1500 | `6b676658d5f51fc549291986876e22460d2c8015dbcfa1439d35fe38feaa5876` |
| `loomis-method-head-construction-hero.png` (L6hero) | 2400 × 1260 | `a210d884f9dd9aa3a2b0a13d9791da762c4662df2270966813603762a2ede0b1` |
| `loomis-method-head-construction-hero-unlabeled.png` | 2400 × 1260 | `68eee1a4de80cb3e7b0696bb00c9b98b7284b6946078399a1691f29db2db057f` |
| `loomis-method-mistake-straight-center-line.png` (L7a) | 2000 × 1250 | `8323b8c67f26c33f8afd7f18e3e734fd8ceb173f9fe8daf39ae2a21728bdb44b` |
| `loomis-method-mistake-straight-center-line-unlabeled.png` | 2000 × 1250 | `cdf64b97bbba351301cfb50e0cebf14a59f1efa15f6fe94e49dc18294bc558bf` |
| `loomis-method-mistake-chin-on-the-ball.png` (L7b) | 2000 × 1250 | `c0dbc6f7d2545e61c4c5e9a09ce551dc956a067fbc4bb7c7d4b22ad3574e2d2c` |
| `loomis-method-mistake-chin-on-the-ball-unlabeled.png` | 2000 × 1250 | `7a64521d6fd8c7819fd5d58ab8e986bb462ea49ec83486df62d062a6c0d6726b` |
| `loomis-method-og.png` (social card, from L6hero) | 1200 × 630 | `31a50cfedb4d4dd5f1a7046f4467c770e87aaba56476562592f9820e65b83790` |
| `loomis-method-at-a-glance-overview.png` (L8, from the frozen L1–L6) | 2400 × 3000 | `90986e0e2840a1fe523fa0440df62311892078310094020efa2150f0795b8508` |

## Drawing review (to be filled in by a person who draws)

| Diagram | Reviewer | Date | Result | Changes asked |
|---|---|---|---|---|
| L1 cranium ball and side plane | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L2 side plane by view | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L3 front-view thirds | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L4 jaw construction | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L5 tilted up and down | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L6 head construction (main) | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L6hero lead-image variation | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| Social card (`loomis-method-og.png`) | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L7a straight center line | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L7b chin on the ball | Owner | 2026-12-02 | **Approved** (owner's own review) | None |
| L8 combined overview | Owner | 2026-12-02 | **Approved** (owner's own review) | None |

- **Reviewer:** the owner reviewed and approved every illustration on
  2026-12-02 and confirmed that they belong to the team and may be
  published. No outside illustrator was involved.
- **Credit line** (`diagram-specs.md` §4): not added. The images ship as
  approved; "Illustrations by Sketch Steps Team" can be added to L6/L8 later
  (new checksums, rebuilt L8).
