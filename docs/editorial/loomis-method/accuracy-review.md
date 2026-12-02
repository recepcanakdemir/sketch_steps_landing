# Loomis diagrams: technical accuracy review (Q1–Q6)

- **Date:** 2026-12-01.
- **Done by:** AI-assisted research from the primary source and secondary
  tutorials. **This is not the drawing review.** A person who draws still
  checks the finished diagrams against this file and `draft.md`
  (`assets.md`, shared requirements).
- **Owner decision this answers:** design approved for L1–L6 and L8; accuracy
  questions Q1–Q6 to be settled before production
  ([`diagram-specs.md`](diagram-specs.md) §4).

## Sources

| # | Source | Type | Used for |
|---|---|---|---|
| S1 | Andrew Loomis, *Drawing the Head and Hands*, The Viking Press, New York, 1956. Read in the Internet Archive scan (`archive.org/details/Andrew_Loomis_Drawing_the_Head_and_Hands`): Plates 1–3 and their text (pp. 21–25), Plates 10–11 (pp. 34–35), Plates 18–19 (pp. 43–44), Plate 26 (p. 55), the foreword (p. 20); Plate 7 (p. 29) and its text (p. 23), read 2026-12-01 for the L5 neck reference | **Primary** | Q1–Q5, Q6 (the book's own account) |
| S2 | Wikipedia, "Andrew Loomis" (read 2026-12-01) | Secondary, reference | Q6 dates |
| S3 | RapidFireArt, "How to Draw a Face from the SIDE (Loomis Method)", 2022 | Secondary, tutorial | Q1, Q5 (modern teaching convention) |
| S4 | Grid Maker Pro, "Loomis method step by step", updated 2026-05-15 | Secondary, tutorial | Q4 (tilt description) |

**How the primary source was read:**
- The plate text was taken from the scan's OCR and checked against the
  rendered page images of pp. 21–23, which are clean.
- The plate drawings were looked at, not measured. Where this file says what a
  drawing "shows", that is a visual reading, marked as such.

**Rule labels used below:**
- **Book rule:** stated in S1's text.
- **Geometry:** follows from drawing lines on a ball in perspective; true
  whatever the source.
- **Convention:** common in modern teaching, compatible with the book, but
  not stated in it.
- **Open:** not settled; documented instead of invented.

## Results

### Q1: Size of the side-plane cut

- **Book rule:**
  - the book only says to slice "a fairly thin slice" off each side of the
    ball (Plate 1 text);
  - it gives **no measurement**.
- **Visual reading of Plate 1:** the cut drawn on the ball (second row) is
  roughly two-thirds of the ball's diameter.
- **Convention (S3):** the side-plane circle spans from the hairline to the
  nose line.
  - With the book's spacing (Q2), that is 4/3 × the ball's radius, i.e. about
    two-thirds of its diameter.
  - So it matches the visual reading.
- **Decision for the diagrams:** use the convention.
  - The side-plane circle's top touches the hairline and its bottom touches
    the nose line.
  - It is labeled only "Side plane" and its size is never presented as a
    rule.
- **Decision for the article text:** no size is stated (already the case).

### Q2: Hairline, brow line and nose line

**Book rule (Plate 1 and its text, Plate 18):**
- The ball's **equator is the brow line.**
- The hairline is about halfway up from the brow line to the top of the ball.
- The middle line is dropped down off the ball. Two equal steps, each the
  height of the forehead, give the bottom of the nose and then the bottom of
  the chin.
- **Plate 18 (standard head):** the head is 3½ units high.
  - Half a unit from the top of the head to the hairline, then three equal
    units: forehead, nose, jaw.
  - The front view is about 3 units wide including the ears.
  - The eyes are at half the head's height, just below the brow line.

**What this means in the front view** (R = the ball's radius; one unit =
2/3 R, because the top of the ball is 1½ units above the brow line):

| Line | Position (from the ball's center) | Rule |
|---|---|---|
| Top of the head | +R | Book (ball) |
| Hairline | +2/3 R | Book (Plate 18; Plate 1 says "about halfway", which is close) |
| Brow line | 0 (equator) | Book |
| Eye line | just below 0 | Book ("the eyes … are below the brow line"; Plate 18: half the head's height) |
| Nose line | −2/3 R | Book (one unit below the brow) |
| Chin line | −4/3 R (1/3 R below the ball) | Book (one more unit) |
| Head width incl. ears | about 2R (3 units) | Book (Plate 18) |

**The draft was wrong:**
- It said the nose line sits "at the bottom of the ball". In the book it
  sits **one unit (2/3 R) below the brow line, inside the ball**.
- The chin falls below the ball.
- **Fixed in `draft.md`.**

**Also corrected (diagram-specs v1):**
- v1 tied hairline, brow and nose to "the top, middle and bottom of the
  side-plane circle". That is the convention from Q1.
- It agrees with the book only because the circle is sized to fit. The
  book's rule is the unit spacing along the middle line.

**The reference sheet the owner shared (2026-12-01), panel 2:** it labels the
brow line "(eyes)". In Loomis the eyes sit **below** the brow line. The L3
labels must not repeat this.

### Q3: Where the jaw starts

- **Book rule:**
  - the jaw line "connects about halfway around the ball on each side"
    (Plate 1);
  - Plate 3 repeats it;
  - the text on p. 23 says to locate the corner of the jaw and bring the jaw
    line down to the chin.
- **Book rule (ears, see Q5):** the ears attach along the same halfway line.
- **So:** the jaw starts at the side of the head, on the vertical line
  halfway around the ball, **in front of the ear**, not "below the ear"
  (draft v1).
  - It runs down to the corner of the jaw, then forward (profile) or inward
    (front) to the chin.
- **Open:** the height of the corner of the jaw.
  - The book shows it but gives no measurement.
  - **Decision:** place it near the mouth level, about halfway between the
    nose and chin lines, and keep it a soft corner. The drawing reviewer
    adjusts.
  - The article text does not state a height.
- **Fixed in `draft.md`.**

### Q4: Which way the guidelines curve on a tilt

- **Geometry:**
  - The brow, nose and chin lines are horizontal circles drawn around the
    head.
  - When the face tilts **up**, the front of each circle rises more than its
    sides. The visible front arc bows **upward in the middle (∩, arch)**, as
    a circle seen from below.
  - When the face tilts **down**, the visible arc sags (**∪, bowl**), as a
    circle seen from above.
  - This is the same eye-level principle the book applies in Plate 11
    (planes "seen from above or below the eye level").
- **Watch out for S4:** it says that on a tilt-up "the ear-line bends
  downward". That describes the part of the circle that runs back around
  the side of the head toward the ear, not the front arc across the face.
  It is consistent with the above, but easy to misread.
- **Decision:**
  - L5 draws the front arcs as ∩ (up) and ∪ (down).
  - Where they wrap around the side, the arcs turn the other way, toward the
    ear, which is the correct appearance.
- **The draft text** ("arch" / "bowl") **is correct.** No change.

### Q5: Ear position and size

- **Book rules:**
  - Plate 1: the ears attach along the halfway line (the vertical line
    halfway around the side of the ball). They are about as long as the
    distance from the brows to the bottom of the nose.
  - Plate 3: the ears are about parallel with the brow line and the nose
    line.
  - Plate 26: the nostrils line up with the base of the ear.
- **Convention (S3):** in profile, the ear sits just behind the vertical
  center line, in the lower back quarter of the circle.
- **Decision:**
  - The front of the ear sits on the vertical line through the middle of the
    side plane.
  - The ear extends backward from there.
  - Top about at the brow line, bottom about at the nose line.
- **The draft said** "toward the back of the side plane". That is too vague
  and puts the ear too far back. **Fixed in `draft.md`** ("just behind" the
  middle line of the side plane).

### Q6: The book facts in the article

| Claim in the draft | Source | Status |
|---|---|---|
| Andrew Loomis, 1892–1959, American illustrator | S2 (birth 15 June 1892, death 25 May 1959) | Confirmed (secondary reference) |
| *Drawing the Head and Hands* (1956) | S1 title page (The Viking Press, New York); S2 | Confirmed |
| *Fun with a Pencil* (1939) contains the method "more briefly" | S1 foreword (p. 20): Loomis writes that he made this plan the basis of his first book, *Fun with a Pencil*. S2 gives 1939 | Confirmed by the author's own statement |
| — | S2 says the method "was first described in *Drawing the Head and Hands*" | **Contradicted by S1.** The article follows Loomis's own account. Don't cite Wikipedia for that sentence |

## What changed in `draft.md`

1. **Side planes:**
   - front-view wording kept as "narrow curves" (as in Plate 2's first
     ball);
   - profile: "a full circle".
2. **Ear:** now "just behind" a vertical line through the middle of the side
   plane, between the brow and nose lines.
3. **Brow, hairline, nose and chin lines:** rewritten to the book's rule.
   - Equator = brow.
   - Hairline about halfway to the top.
   - Nose and chin each one forehead-height further down.
   - The nose line is inside the ball; the chin is below it.
   - The eyes sit below the brow line.
   - The reviewer note was removed.
4. **Jaw:** it starts halfway around the ball, in front of the ear.
5. **Editor notes:** point here instead of listing open wording.

## Still open (for the person who reviews the drawings)

- The corner-of-the-jaw height (Q3), placed by eye.
- The exact three-quarter turn angle and the side-plane ellipse proportions
  in L2 and L6 (drawn from a 3D construction or by eye; see specs §1.6).
- Whether the brow line should touch the eyebrows or the brow ridge.
  - The book uses "brow line" without separating the two.
  - **Decision:** label it "Brow line" only, as the book does.

## The reference sheet shared on 2026-12-01

Six panels: sphere, facial guidelines, facial proportions, front,
three-quarter, profile. Its origin is not recorded. If it came from an image
generator, it can serve **only as a layout reference**, not as a diagram
(`assets.md`: no outside AI generators; the owner: not to be relied on for
accuracy).

| Point | Finding |
|---|---|
| Layout (numbered cards, short captions) | Good model for **L8**. The finished L8 will use the L1–L6 diagrams in teaching order |
| Panel 1 | Brow line at the equator ✓; side plane on the side away from the turn ✓ |
| Panel 2 | Brow line labeled "(eyes)": wrong (eyes sit below it). The ball and face are merged into one egg shape, which hides the point that the face hangs below the ball. Adds a mouth line we don't teach |
| Panel 3 | Thirds equal ✓. The hairline is drawn slightly high (about 1/3 unit below the top of the head instead of ½), and the chin slightly low compared with Plate 18. Acceptable as "roughly", but L3 uses the exact book spacing |
| Panels 4–6 | Rendered realistic faces, outside the approved diagram style (no features beyond simple marks). Panel 6 places the ear in the lower back quarter of the side plane ✓ |
| Missing for our article | No jaw construction (L4), no tilt (L5), no side plane by view (L2) |
