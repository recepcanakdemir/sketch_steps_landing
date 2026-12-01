# Loomis diagrams: provenance and drawing review

There is one row per file. **No file is approved until its drawing-review row
is filled in.** Specs: [`diagram-specs.md`](diagram-specs.md). Accuracy
basis: [`accuracy-review.md`](accuracy-review.md).

## L7: common mistakes (construction drafts, 2026-12-01)

- **Status:** **draft, not approved, not published.**
  - The files are in `assets/blog-source/2026-12-loomis/l7-drafts/`, not in
    `public/`, so they aren't deployed with the site.
- **L7 is two images instead of one.** Four heads in one 2000 px image would
  be about 65 px wide each on a phone. As two 2000 × 1250 images, each pair
  stays readable at a 321 px display width; this was checked with a
  downscaled preview.

### How they were made

- **Builder:** `scripts/loomis-l7-mistakes.py`, written with AI assistance
  (Claude) on 2026-12-01.
  - The script **computes** every line from the construction geometry in
    `diagram-specs.md` §1.6: a sphere of radius R, the side-plane circle, the
    book's unit spacing, and a 40° turn projected at eye level. It then
    draws those lines with Pillow.
- **Not used:**
  - an image-generation model;
  - photos;
  - tracing;
  - any existing diagram.
- **Reproducible:** running the script again gives the same files.
- **Production-rule question for the owner:**
  - `diagram-specs.md` §1.1 says the diagrams are drawn by a person.
  - These drafts are computed construction, not hand-drawn and not
    AI-generated imagery.
  - **Two options:**
    - (a) accept them as the final L7, after the drawing review and any
      fixes it asks for;
    - (b) use them only as an exact underlay for an illustrator, who redraws
      them.
  - Either way, the credit line question (§4 of the specs) depends on this
    choice.

### What was checked so far (automated, not the drawing review)

| Check | Result |
|---|---|
| **Straight center line, mistake:** a vertical center line through the middle of a head whose side plane shows a 40° turn. The features are centered on it, so the near eye lands inside the side plane | Matches the mistake described in `draft.md` |
| **Straight center line, fix:** the face meridian. Over the ball it is an elliptical arc from the top (0, R) to the brow line at x = −R·sin 40° ≈ −0.64 R, then down the face plane to the chin. The eyes sit either side of it and the nose and mouth marks are centered on it | §1.6 three-quarter values |
| Side plane in the turned head | Ellipse at x = +0.57 R with semi-axes 0.43 R × 0.67 R (§1.6) |
| Ear in the turned head | Front edge on the side plane's middle line, extending back, between the brow and nose lines |
| **Chin on the ball, mistake:** the jaw closes on the ball's outline (chin at y = −R). The nose-to-chin space is half the other two | Matches "The ball drawn as the whole head" |
| **Chin on the ball, fix:** hairline +2/3 R, brow 0, nose −2/3 R, chin −4/3 R. Three equal brackets; the ball's lower edge is visible between the nose line and the chin | Book rule (Plates 1 and 18) |
| Style | White background; gray construction; ink contours; crimson only on the taught element; red ✕ / green ✓ drawn as shapes. The labels repeat the meaning, so color is never the only signal |
| Mobile | At 321 px wide, the "Mistake/Fix" titles and the two-line labels are readable; crimson lines about 1.4 px |

### Files

| File | Pixels | Labels | sha256 |
|---|---|---|---|
| `loomis-method-mistake-straight-center-line.png` | 2000 × 1250 | yes | `02979cfb26f4d4f7dcf513d8e2c8ca772909fdf35308aff666ea627aef6068bd` |
| `loomis-method-mistake-straight-center-line-unlabeled.png` | 2000 × 1250 | ✕/✓ marks only | `c5bb340e0b66e0bdcbdda61c2755e873ac91e13898ffabb9a9c1c9908ba8da39` |
| `loomis-method-mistake-chin-on-the-ball.png` | 2000 × 1250 | yes | `d793453b2750c720fac87411295b951e89acda38b057595118e58ad8820f0760` |
| `loomis-method-mistake-chin-on-the-ball-unlabeled.png` | 2000 × 1250 | ✕/✓ marks only | `3b808dee52071eaf68ed80e8e6a8a947c54828d291c0eef23c27d33bfcb6008c` |

### Known simplifications (for the reviewer to accept or fix)

1. **Orthographic, eye level.** The brow and nose lines are straight. Loomis
   often draws from slightly above eye level, where they curve gently.
2. **Simple marks only.** The ear is a simple C-shape and the eyes, nose and
   mouth are dashes.
3. **Jaw-corner height** (about −1.0 R) and the far cheek contour of the
   turned head are placed by eye. This is the open point Q3 in
   `accuracy-review.md`.
4. **The face plane below the brow is treated as flat**, from z = R at the
   brow to z = 0.75 R at the chin. That's why the fixed center line is
   straight below the brow line.

### Drawing review (to be filled in by a person who draws)

| Diagram | Reviewer | Date | Result | Changes asked |
|---|---|---|---|---|
| L7a straight center line | | | **Open** | |
| L7b chin on the ball | | | **Open** | |
