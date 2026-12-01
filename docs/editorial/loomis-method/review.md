# Loomis diagrams: provenance and drawing review

There is one row per file. **No file is approved until its drawing-review row
is filled in.** Specs: [`diagram-specs.md`](diagram-specs.md). Accuracy
basis: [`accuracy-review.md`](accuracy-review.md).

## Status: every diagram is **pending drawing review**

- The files are candidates, not final.
  - They live in `assets/blog-source/2026-12-loomis/candidates/`, not in
    `public/`, so the site doesn't deploy them.
  - Nothing is published.
- **Owner decision (2026-12-01):**
  - keep the script-generated L7a/L7b as candidates for the final
    illustrations, and make L1–L6 the same way;
  - redraw by hand only for a clear educational, anatomical or visual
    problem;
  - passing the automated checks does not make a diagram final.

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
   outline, not as a separate plane.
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

## Files (candidates, 2026-12-01)

| File | Pixels | sha256 |
|---|---|---|
| `loomis-method-cranium-ball-and-side-plane.png` (L1) | 2000 × 1250 | `5db63b3b4e46d4f297cd1f94f66dcfaaf0e710142816ffaaef98949e8844dc86` |
| `loomis-method-cranium-ball-and-side-plane-unlabeled.png` | 2000 × 1250 | `7559373f5694edcb72adbe43402a3264609b3aa2b08e2d5238ca1f2fe6da3220` |
| `loomis-method-side-plane-front-three-quarter-profile.png` (L2) | 2400 × 1300 | `79c3d1380f7931ffeb221352c00c1a484db793a79889bacad0dec3d2e4b32cbb` |
| `loomis-method-side-plane-front-three-quarter-profile-unlabeled.png` | 2400 × 1300 | `d5ac6ca0632d798e21ecd831d4dc87f747c734e740a874a7bdde4face5846e13` |
| `loomis-method-front-view-guidelines-facial-thirds.png` (L3) | 1600 × 2000 | `8d94fd7cf5e8cd30056fd13a76b9de2e1fd01d955dfefaa2573c00f168af2ccf` |
| `loomis-method-front-view-guidelines-facial-thirds-unlabeled.png` | 1600 × 2000 | `a933b1b2c5664d1fe36d94451b50eec5763eb0905dcd7a4b70ac86360d14fef2` |
| `loomis-method-jaw-construction-front-and-profile.png` (L4) | 2000 × 1250 | `71a00c96a92b7650bbd01aad75c0bf204961e168c689583a9f56419a4bbb83c1` |
| `loomis-method-jaw-construction-front-and-profile-unlabeled.png` | 2000 × 1250 | `44ae9b7fb5a96984a606257d88fb977a2edf603fad70434a0c1d3c0953e1c333` |
| `loomis-method-head-tilted-up-and-down.png` (L5) | 2000 × 1250 | `2b062315cb3481b137276ae92a060d00c9f3a012a6b588b106f2f1e4182915ea` |
| `loomis-method-head-tilted-up-and-down-unlabeled.png` | 2000 × 1250 | `08b203f9d6a30bcd7b2701b6a3b6206f2da6fc0f3a3a9fa84d619dc73cf6eec0` |
| `loomis-method-head-construction-front-three-quarter-profile.png` (L6) | 2400 × 1500 | `b9791054e3b7d8fbbda2dfba6c25a5b581de39292b909b1416aafad20d7dd050` |
| `loomis-method-head-construction-front-three-quarter-profile-unlabeled.png` | 2400 × 1500 | `603515096ee04cdfa14bafb847242ed26cf0e03863cb9b483639876bb3c51ba2` |
| `loomis-method-mistake-straight-center-line.png` (L7a) | 2000 × 1250 | `74d3fb674ee97e8ec5efd04cf49b2b57bc65ca1b385fc431d61f8ad48d77a868` |
| `loomis-method-mistake-straight-center-line-unlabeled.png` | 2000 × 1250 | `c4c1c8fec5332ff7e111c190149981a4991713427a14ae737ebec1a016b62062` |
| `loomis-method-mistake-chin-on-the-ball.png` (L7b) | 2000 × 1250 | `f3c27a6268c2e08e19f5f063243781337bd7d9935445bb267664645e7d27c771` |
| `loomis-method-mistake-chin-on-the-ball-unlabeled.png` | 2000 × 1250 | `5ecebccbf797bd1693de5f06afd7eb85be7e7c0db72bf9176a92691230089267` |

## Drawing review (to be filled in by a person who draws)

| Diagram | Reviewer | Date | Result | Changes asked |
|---|---|---|---|---|
| L1 cranium ball and side plane | | | **Pending drawing review** | |
| L2 side plane by view | | | **Pending drawing review** | |
| L3 front-view thirds | | | **Pending drawing review** | |
| L4 jaw construction | | | **Pending drawing review** | |
| L5 tilted up and down | | | **Pending drawing review** | |
| L6 head construction (main) | | | **Pending drawing review** | |
| L7a straight center line | | | **Pending drawing review** | |
| L7b chin on the ball | | | **Pending drawing review** | |

The credit line (`diagram-specs.md` §4) is decided after this review.
