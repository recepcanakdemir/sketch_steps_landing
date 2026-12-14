# Eight-stage demonstration: artwork spec and workflow (2026-12-14)

Status: **waiting for the reference portrait and stages 4–8 from the owner.** Nothing from this
sequence is in the article yet. The earlier AI sheet was rejected (see `ai-stage-sheet-review.md`)
and is not used, in whole or in part.

## Who makes what

| Stage | Title (HTML, outside the image) | Made by | How |
|---|---|---|---|
| 1 | AI-generated reference portrait | Owner (image generator) | Fixed identity and composition for every later stage |
| 2 | Loomis construction | **This repo**, `scripts/self-portrait-stages.py` | Loomis construction functions fitted to the reference's measured landmarks; no AI lines |
| 3 | Proportions | **This repo**, same script | Lines at the landmarks measured on the reference: eye line, eye widths, nose base, mouth, ears, halfway check |
| 4 | Features | Owner (image generator, from stage 1 / previous stage) | Light outline of eyes, brows, nose, mouth, ears over faint construction |
| 5 | Hair and contours | Owner | Hair masses, face contour, neck, shoulders, neckline: still line only |
| 6 | Base shadows | Owner | One flat light tone for the shadow shapes, light from the reference's side |
| 7 | Refined shading | Owner | Midtones, half-tones, darker accents |
| 8 | Finished pencil portrait | Owner | Full value range, hair and texture |

The technical lines in stages 2–3 are drawn from the measured reference. Image generators produce only the
reference and the rendering stages (4–8), and those stages carry no construction lines that teach anything.

## Requirements for the supplied files

- **Separate files.** PNG, or JPG at quality 92 or higher, sRGB, at least 1600 px on the long side.
  Recommended: 1600×2000 (4:5) for every stage. All files must be the same size; nothing gets upscaled.
- **No text, numbers, arrows, frames or watermarks** in any image.
- **Stage 1:**
  - a fictional adult, front view, camera at eye level (no visible underside of the jaw), neutral expression;
  - soft light from one side (the left, to match the article's shadow diagram), plain background;
  - both ears visible, hairline visible (hair not covering the forehead), head upright.
- **Stages 4–8:** the same person, pose, framing, face shape, hairstyle, facial hair and eye color as stage 1.
  Each stage adds to the previous one and changes nothing. Shadows follow the stage 1 light.
- Note the generator name and date for the `origin` field.

## Landmarks to measure on stage 1

Copy `assets/blog-source/2026-12-self-portrait-stages/manifest.example.json` to `manifest.json` and fill in
pixel coordinates on the stage 1 file (any image viewer that shows the cursor position works; I can also
measure them once the file is in the folder):

- pupils, inner and outer eye corners;
- brow line y (through the eyebrows), nose base y, nose wings, mouth corners, chin y;
- top of the skull under the hair (estimate);
- top and bottom of the ears;
- jaw angles and half the chin width (optional; otherwise the default Loomis jaw is used).

## Running it

```bash
python3 scripts/self-portrait-stages.py --check
python3 scripts/self-portrait-stages.py
```

`--check` validates and fits without publishing. It writes `review/stage-3-over-reference.png` (the
construction over the faded reference) and `fit-report.txt`. The script stops if a file is too small,
the sizes differ, the origin isn't stated as AI-generated, or the framing shifts by more than 1.5% of the
width between stages. The pipeline was tested on a rendered stand-in: fit within 0.014 R, and a 60 px
framing shift was caught.

## Review before integration (each item checked by eye and recorded here)

- [ ] **Identity:** stages 4–8 are recognizably the stage 1 person; face shape, nose, brows, hairline, facial hair and eye color are unchanged.
- [ ] **Pose and framing:** script check passes; no head tilt or rotation between stages.
- [ ] **Construction:** the overlay shows the stage 2 ball, brow line and center line landing on the reference's brow, midline and chin. The center line stops at the chin.
- [ ] **Proportions:** stage 3 lines sit on the reference's eyes, nose base, mouth and ears; any difference from the Loomis averages is described in the caption, not hidden.
- [ ] **Progression:** 4 is line only, 5 adds hair and contours with no shading, 6 is one flat shadow tone, 7 adds midtones, 8 is a full range. Each stage contains the previous one.
- [ ] **Light:** shadow shapes in 6–8 match the light direction in stage 1.
- [ ] **Anatomy:** eyes about one eye-width apart, ears between brow line and nose base, mouth corners under the pupils. Anything else that looks off is flagged by a person who draws.
- [ ] **Mobile:** each image is readable at 375 px width (shading steps 6/7/8 still distinguishable).
- [ ] **Labelling:** every caption says it is an AI-generated illustration (stages 2–3: computed construction over the AI-generated reference).
- [ ] **Human drawing review:** not done.

## Planned article integration

- **New section** after Step 7: H2 "One portrait, eight stages" with a short intro saying:
  - the reference portrait and the rendering stages are AI-generated illustrations of a fictional person;
  - they are not a photograph, not hand-drawn and not Sketch Steps output;
  - the construction and proportion lines in stages 2–3 were computed from measurements on the reference.
- **Eight `image` blocks**, each with an H3-free caption that starts with the stage name.
- **Files:** `self-portrait-stage-1-ai-reference-portrait.jpg` through `self-portrait-stage-8-finished-pencil-portrait.jpg`, published at most 2000 px, progressive JPG at quality 86, with explicit width and height.
- **Alt texts (draft):**
  1. "AI-generated reference portrait of a fictional adult, front view at eye level, lit from the left"
  2. "Loomis construction drawn over the reference proportions: ball, side planes, center line and brow line"
  3. "Proportion lines measured on the reference: eye line, eye widths, base of the nose, mouth and ears"
  4. "Light pencil outline of the eyes, brows, nose and mouth placed on the construction"
  5. "Hair masses, face contour, neck and shoulders added in line"
  6. "One flat shadow tone blocked in on the side away from the light"
  7. "Midtones and darker accents added to the face and hair"
  8. "Finished pencil portrait with the full range of values"
- **Unchanged:** the existing 3D diagrams stay as they are, still exactly one CTA, metadata and the Google Images settings.
- The AI-assistance disclosure becomes mandatory for this article.
