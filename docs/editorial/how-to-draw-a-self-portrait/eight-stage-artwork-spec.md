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

## Stage 1 received (2026-12-14): check results

File: `assets/blog-source/2026-12-self-portrait-stages/stage-1-reference.png`, 1122×1402 px PNG, sRGB, sha256 `0fa2335b…9b55c8`.

| Requirement | Result |
|---|---|
| At least 1600 px on the long side | **Fails: 1402 px.** Review output only; the script refuses to publish. A 1280×1600 or 1600×2000 export of the same image is needed. We do not upscale; an upscale done in the generator is the owner's call and must be recorded. |
| 4:5 framing | Pass (0.80) |
| No text or watermark | Pass |
| Fictional adult, front view, neutral expression | Pass. Roll is about −1°, which is negligible. |
| Camera at eye level | Pass: the underside of the jaw is not visible. The ears sit a little low (see below), which could mean a very slight downward head tilt or a slightly high camera. |
| Light from one side, **from the left** | **Partial.** The light is one-sided and soft, but it comes from the **image right**: the nose shadow falls to the image left and the head casts its shadow on the left wall. The article's shadow diagram has light from the left. Options: mirror the reference horizontally before stages 4–8 are made, or note in the caption that the light comes from the right. |
| Both ears visible | Pass |
| Hairline visible | Partial: hair falls over the upper forehead, so the Loomis hairline guide sits under the hair |
| Generator and date recorded | **Missing.** The `origin` field says "generator not recorded yet". |

### Landmarks measured (px, on the 1122×1402 file)

Measured by eye on a 50 px grid at 2× zoom; accuracy is about ±5 px. All values are in `manifest.json`.

- **Pupils:** (447, 499) and (683, 495).
- **Inner eye corners:** 510 and 620. **Outer eye corners:** 390 and 745.
- **Brow line:** y 437. **Nose base:** y 647. **Nose wings:** 503 and 643.
- **Mouth corners:** (473, 757) and (672, 757).
- **Chin:** y 935, at the bottom of the beard; the bony chin is probably 10–20 px higher.
- **Skull top:** y 150, an estimate under the hair.
- **Ears:** y 512 to 710.
- **Jaw angles:** (345, 840) and (790, 835). **Half the chin width:** 70.

### Fit

- **Ball radius from the middle third.** R comes from the distance between the brow line and the nose base (2/3 R): **R = 315 px**, center (565, 437). Using the chin instead gave R = 373, and that ball ran past the top of the hair and outside the cheeks.
- **Face width matches.** With R = 315, the side planes land on the temples and cheeks.
- **Jaw and chin follow the measurements.** They are drawn at the measured jaw angles and chin, not at the Loomis default. The center line runs from the top of the ball to the measured chin.

### Alignment with the reference (checked on `review/stage-3-over-reference.png`)

**Lines that sit on the reference features:**
- the eye line runs through the pupils;
- the eye-width ticks are on the corners, and the space between the eyes is close to one eye width (110 px versus 120 and 125 px);
- the nose-base line is at the bottom of the nostrils;
- the mouth line is at the lip seam;
- the dashed lines from the inner eye corners reach the nose wings;
- the dashed lines from the pupils reach the mouth corners;
- the jaw lines follow the edge of the beard.

**Where this face differs from the Loomis averages.** Stage 3 shows these differences; the caption should say so rather than hide them.
- **Lower third:** 288 px from nose base to chin, versus 210 px for the middle third (+0.25 R to the beard line; part of that is the beard).
- **Eye line:** 0.14 R above halfway between the skull top and the chin. This depends on the skull-top estimate and the beard.
- **Ears:** from y 512 to 710, about 0.2 R lower than "brow line to nose base". This fits a very slight forward tilt.

### Open before stages 4–8 are generated

1. Re-export stage 1 at 1600 px or more (1280×1600 minimum) and re-measure.
2. Decide on the light side: mirror the reference, or keep the light from the right and say so in the caption.
3. Record the generator and date.
4. Get a review of the stage 2–3 overlay from someone who draws.

## Decision 2026-12-14: mirrored reference

- **Mirrored, per the owner's decision.** The reference was flipped horizontally so the light comes from the viewer's left, matching the article's shadow diagrams. The mirrored file, `stage-1-reference.png` (sha256 `f7979bc6…e5c26d`), is the **final composition reference**. Stages 4–8 follow it.
- **The original is archived.** It is kept unchanged at `original/stage-1-reference-original-unmirrored.png` for comparison only.
- **Provenance:** AI-generated with OpenAI image generation on 2026-12-14; a fictional adult; mirrored on 2026-12-14. Not a photograph, not human artwork, not Sketch Steps output. This is recorded in `manifest.json`.
- **Landmarks mirrored** as x → 1121 − x; the y values are unchanged. The fit is the same: R = 315 px, ball center (556, 437). Roll is now +1°, which is negligible.
- **Overlay re-checked** in `review/stage-3-over-reference.png`. Every line sits on the same features as before: eye line, corners, nose base, mouth, the inner-corner-to-nose-wing and pupil-to-mouth-corner lines, the ears and the jaw.
- **Still not publishable**, because the file is 1122×1402, below 1600 px. No upscaling or recreation without approval. A compliant reference will be supplied before final integration. When it arrives:
  1. Mirror it the same way, unless it is already generated with light from the left.
  2. Re-measure the landmarks.
  3. Re-run `--check`.

## Specifications for stages 4–8 (from the mirrored reference)

**Common to every stage:**
- **Canvas.** Same pixel size as the final reference: 1600×2000 recommended; 1280×1600 is the minimum. Same 4:5 crop and the same framing, with the head at the same position and scale. The script rejects a shift of more than 1.5% of the width.
- **Subject.** The person in `stage-1-reference.png`, unchanged:
  - face shape and long lower third, nose, mouth, eye spacing and the slightly low ears;
  - dark curly hair with volume on top, falling onto the upper forehead;
  - a short full beard and mustache;
  - a crew-neck T-shirt;
  - front view, eyes to camera, neutral expression.
- **Medium.** Graphite pencil on light, warm-white drawing paper with even texture. No color, frame, signature, watermark, text, numbers or arrows.
- **Light.** From the viewer's left, as in the mirrored reference. The shadow side is the subject's left cheek, the right of the image. The nose casts its shadow to the right of the image.
- **Building up.** Each stage keeps everything from the previous stage and only adds to it. Construction lines from stage 3 may remain very faint in stages 4–5 and are gone by stage 7.
- **Labeling.** Record the generator, date and prompt for each stage in `manifest.json`. Every caption says "AI-generated illustration".

| Stage | File | Content | Values | Must not |
|---|---|---|---|---|
| 4 Features | `stage-4-features.png` | Light outline drawing of eyes (lids, iris), brows, nose (bridge hint, wings, nostrils), mouth (lip seam, upper and lower lip edges) and ears, placed exactly where stage 3 marks them. Faint construction still visible. | Line only, light pressure | No hair, beard, shading or face contour yet |
| 5 Hair and contours | `stage-5-hair-and-contours.png` | Adds the face contour along the jaw angles to the chin, the hair as large outlined masses (curls grouped, not single strands), the outline of the beard and mustache area, the neck, the trapezius slope and the T-shirt neckline | Line only; slightly firmer contour | No tone or texture |
| 6 Base shadows | `stage-6-base-shadows.png` | One flat, light tone for every shadow shape: the right side of the face (image right), the eye sockets, under the nose, under the lower lip, under the chin onto the neck, and the shadow side of the hair. Hair and beard get one flat mid tone. | Two values: paper and one light tone | No gradients, no dark accents, no texture |
| 7 Refined shading | `stage-7-refined-shading.png` | Midtones and half-tones that turn the form (forehead, cheekbones, nose sides). Darker values in the eye sockets, nostrils and lip seam. Hair and beard get value groups and direction. The construction is gone. | About 4–5 values | No pure black yet, no fine hair detail |
| 8 Finished portrait | `stage-8-finished-pencil-portrait.png` | Full range of values: darkest accents in the pupils, nostrils, lip seam and hair; highlights kept on the forehead, nose bridge and lower lip; curl and beard texture; the T-shirt toned dark | Full range | Must not change features, proportions or pose from stages 4–7 |

### Review for each delivered stage

1. Run `python3 scripts/self-portrait-stages.py --check` for size, framing and origin.
2. Compare each stage with `review/stage-3-over-reference.png`. Eyes, nose base, mouth, ears and jaw must sit on the stage 3 lines.
3. Check identity against the reference: hair shape, beard outline, face shape.
4. Check that the light comes from the viewer's left in 6–8.
5. Add notes to the review checklist above. The human drawing review is still open.

## Candidate review, stages 4–8 (2026-12-14): all five rejected

Five AI-generated pencil candidates (OpenAI image generation) were supplied. None was integrated, and the files are not committed.

Candidates are lettered in the order supplied. The files are on the owner's Desktop:

| | File | sha256 prefix |
|---|---|---|
| A | D5E64448-F969-4E2D-AE09-4FEA84AEC19A.png | 0b44d7476e59 |
| B | E40F1EBF-3A4B-453F-90BB-2792DBDAA6C1.png | e6031b5afbe2 |
| C | 21FE00FE-417F-4BE3-BE24-C488B699585A.png | 0d6e5fce49c7 |
| D | EAC3A842-4F9F-42CC-87BC-C731C1752CBE.png | 575b1b1f75c8 |
| E | D5F59916-5331-458C-83AD-5563DE9226E4.png | c6ad97a76d7d |

### Measured

| | Size | Framing shift vs reference | Face brightness, image left / right | Darkest 1% | Area darker than 80 |
|---|---|---|---|---|---|
| A | 1122×1402 | 0.3% / 0.3% | 203 / 145 | 63 | 3.9% |
| B | 1122×1402 | 0.3% / 0.0% | 232 / 229 | 91 | 0.5% |
| C | 1122×1402 | 0.0% / 0.3% | 168 / 95 | 33 | 20.7% |
| D | 1122×1402 | 0.7% / 1.0% | 237 / 236 | 128 | 0.0% |
| E | 1122×1402 | 0.3% / 0.7% | 163 / 89 | 24 | 27.3% |

**What passes in all five:**
- **Framing:** within the 1.5% limit.
- **Stage 3 lines:** eye line, eye corners, nose base, mouth line and ear marks fall on the drawn features in every candidate (see `candidates-stage3-lines-overlay.png`).
- **Mirroring:** the moles are on the image-left cheek, as in the mirrored reference.
- **Light:** the shaded candidates (A, C, E) are lit from the viewer's left.

### Findings

1. **Resolution: all fail.** Every candidate is 1122×1402, below the 1600 px minimum.
2. **Artifact: A, C and E fail.** A letter-like glyph pattern sits on the lower lip of all three (visible at 3× in `candidates-eyes-lips-detail.png`). The spec allows no text, and the pattern also reads as a defect.
3. **Texture: A, C and E.** The skin in A, C and E has a swirled, painterly noise texture rather than graphite strokes, which reads as a filter over the photo. This is acceptable only if it isn't visible at article size. Prefer visible pencil hatching.
4. **Identity: B and D drift.**
   - Eyes: light irises, rounder eyes, and in D larger, open lids. The reference has dark, heavy-lidded eyes.
   - Hair: tighter, defined ringlets, lifted off the forehead with no fringe. The reference's hair is looser and falls onto the forehead.
   - The beard shape and the face are otherwise consistent.
5. **Missing stages.** None of the five is a stage 4 (features only: no hair, beard or contour). None is a stage 6 (one flat shadow tone).
6. **Too detailed for their stage.** B and D are line drawings with stubble texture, single curls, iris detail and moles, which is too much for stage 5 ("line only, no texture"). A is already a fully textured portrait, which is too much for stage 7.
7. **Too similar.**
   - B and D are near-duplicates; they differ mainly in line weight.
   - C and E are near-duplicates; E is darker and copies the photo's wall-shadow shape.
   - With A, three of the five candidates are finished portraits.
8. **Progression.** The values jump from line-only (B, D: nothing darker than 80) straight to full renderings (A, C, E). There is no flat-tone step or midtone step, which is the part that teaches shading.

### Verdict per stage

| Stage | Candidate | Result | Action |
|---|---|---|---|
| 4 Features | none | **Fail: missing** | Generate |
| 5 Hair and contours | D (closest), B | **Fail** | Regenerate. Use D as the starting point, but: no stubble texture (beard as an outline only), hair as 4–6 outlined masses with the forehead fringe from the reference, dark heavy-lidded eyes drawn as outlines, iris not detailed |
| 6 Base shadows | none | **Fail: missing** | Generate from the new stage 5: one flat light tone on the image-right side of the face, eye sockets, under the nose, under the lip, under the chin and on the shadow side of the hair. Hair and beard get one flat mid tone. No texture. |
| 7 Refined shading | A (closest) | **Fail** | Regenerate from stage 6: 4–5 values, no black, no pore or single-hair texture, hair as value groups. Fix the lip artifact. |
| 8 Finished portrait | **C (best)**, E | **Fail as delivered** | Keep C as the target look. Regenerate or repair it at 1600 px or more without the lip artifact, and with a soft or no wall shadow (C's is acceptable, E's photo blob is not). E is rejected as a duplicate. |

### Recommended generation order

Generate each stage from the previous stage, not from the reference: 4 → 5 → 6 → 7 → 8. Each step only adds. Ask for 1600×2000 output, or 1280×1600 at minimum. State "no text, letters or symbols anywhere" in every prompt, and check the lips at full size before delivery.

## Workflow change (2026-12-14): stage 8 first, then simplify

The owner rejected all five earlier candidates. New order:

1. **Stage 8: one high-quality finished pencil portrait** of the mirrored reference, approved on its own before anything else is made.
2. **Stages 7 → 4: derived from the approved stage 8** by image editing. Each one removes something from the previous one:

| Stage | Derived from | Remove | Keep | Skill it teaches |
|---|---|---|---|---|
| 8 Finished | Reference | – | Full value range, hair and beard texture, edges | Finishing: darkest accents, highlights, texture |
| 7 Refined shading | 8 | Fine texture (pores, single hairs, stubble dots), the darkest blacks | 4–5 value groups that turn the forms; hair and beard as value groups | Modeling form with a limited value scale |
| 6 Base shadows | 7 | All gradation | Paper + one flat shadow tone (+ optional one flat tone for hair/beard) on the same shapes | Seeing and blocking shadow shapes |
| 5 Hair and contours | 6 | All tone | Clean contours: face, jaw, ears, neck, neckline; hair and beard as outlined masses | Big shapes and silhouettes |
| 4 Features | 5 | Hair masses, beard outline, contour emphasis | Light lines for eyes, brows, nose, mouth and ears on faint construction | Placing the features |

Stages 2–3 stay computed from the Loomis model (`scripts/self-portrait-stages.py`).

### Requirements (unchanged in substance)

- Same identity, proportions, framing (pixel size and position) and light from the viewer's left as the mirrored reference.
- No letters, symbols or text-like artifacts.
- **Native resolution first.** Ask the generator for 1600×2000 output.
- **Upscaling only if necessary.** It must be:
  - controlled and done once, on stage 8, before stages 7–4 are derived;
  - recorded in `manifest.json` as `"upscale": {"from": "WxH", "tool": "...", "factor": f}`;
  - checked at 100% for halos, invented texture and smeared edges;
  - described in the caption as "AI-generated illustration".
  Upscaled pixels are never described as extra drawing detail, and no caption or alt text claims fine detail that the upscaler made.

### Computed checks: `scripts/self-portrait-stage-qa.py`

Stage 8 is used only to derive masks. **Nothing is generated from it by code.** Posterizing stage 8 into flat tones was tried, but it reads as a screen print, not a pencil stage, so it was rejected.

The script checks:
- **Size and the darkness order:** each stage must be darker than the one before (4 < 5 < 6 < 7 < 8).
- **Tone coverage:** stage 4 at most 3%, stage 5 at most 6%.
- **Number of value plateaus:** stage 6 has 2–3, stage 7 has 4–6.
- **Darkest 1%:** at least 45 in stage 7 (no black), at most 50 in stage 8.
- **Agreement with stage 8:** stage 6 shadow shape IoU ≥ 0.55, stage 7 broad-value correlation ≥ 0.80, and for stages 4 and 5 the share of line pixels that lie on stage 8 edges.
- **Upscale suspicion:** a downscale-and-upscale round trip at 1.4×. Below about 0.20 the detail is not native and must be declared.
- **Artifact crops:** 1:1 crops of the eyes, mouth and background corners for the manual check of text-like artifacts. This step cannot be automated and must be done by a person.

**Dry run** (rejected candidates as stand-ins, scratchpad only; none of these files is used):
- The darkness order passed.
- Candidate D as stage 5 had tone 0.159, so its stubble texture was flagged.
- C as stage 8 and A as stage 7: correlation 0.93.
- The round trip separates native from upscaled pixels: C native 0.35, C upscaled 1.43× 0.14.

### Review order per delivery

1. **Stage 8:** run `self-portrait-stages.py --check` (size, framing), the stage 8 QA, the 1:1 crops, and an identity comparison with the reference. The owner approves it.
2. **Stages 7 → 4,** one at a time, each derived from the approved previous one: run the QA script and compare with the stage 3 overlay.
3. **Human drawing review of the full sequence.** This is still open.

## Stage 8 candidate 1 (2026-12-14): look approved, file FAILS on resolution

- **File:** `candidates/stage-8-candidate-1.png` (the owner's `stage-8-finished-portrait.png`). sha256 `5985061a9b21768f…`.
- **Origin:** AI-generated, OpenAI image generation, 2026-12-14.

| Check | Result |
|---|---|
| Pixel size | **FAIL: 1122×1402**, below 1600 px. Round-trip score 0.42, so the detail is native at this size and not upscaled. |
| Framing | PASS. Shift against the reference is 0.0% / 0.25%. |
| Stage 3 lines | PASS. The eye line, eye corners, nose base, mouth line, the inner-corner→nose-wing and pupil→mouth-corner lines, and the ear marks fall on the drawn features (`review/stage-8-candidate-1-over-stage-3.png`). |
| Identity | PASS. Face shape, brows, nose, mouth, beard and mustache outline, and the image-left cheek moles match. The hair has the same mass and forehead fringe, with slightly tighter curls. |
| Light | PASS. The face is brighter on the image left (178) than the right (113), the shadow is on the image-right side, and the soft wall shadow is on the right. |
| Pencil quality | PASS. Visible hatching on the background, shirt and hair, and full values (darkest 1% = 40). The skin is smooth graphite with some fine grain; the swirl filter look of the earlier candidates is much reduced. |
| Text-like artifacts | PASS at 100%. At 8× the lower lip shows vertical lip creases; no letter shapes like the earlier "CNNF" glyphs. The background corners are clean. |
| Correction (minor) | The irises are mid gray with a light ring, so the eyes read lighter than the reference's dark brown. Darken the iris to near the value of the brows, keeping the catchlights. |

**Verdict:**
- **Pass** for identity, proportions, light, pencil quality and artifacts.
- **Fail** for the resolution requirement, so it is **not yet the approved stage 8 file**.

Because stages 7–4 are derived from stage 8, they would all inherit 1122×1402. The resolution has to be fixed first. Options:
1. **Preferred:** regenerate or re-export the same image natively at 1600×2000.
2. **Controlled upscale** to 1280×1600 (×1.14) or 1600×2000 (×1.43), with owner approval. It must be recorded in `manifest.json` (`upscale`), checked at 100% for invented texture and halos, and never described as added detail.

Fix the irises in the same pass.

## Stage 8 approved (2026-12-14): controlled upscale of candidate 1

The owner approved a controlled upscale of the existing candidate; it was not regenerated.

- **File:** `stage-8-finished-portrait.png`, **1600×2000** px, sha256 `3c437faf44849f4a…`. Source: `candidates/stage-8-candidate-1.png`, 1122×1402.
- **Method:** `scripts/self-portrait-stage8-upscale.py`. Pillow LANCZOS, a single pass, with no sharpening, denoising or generative upscaler.
- **Scale:** x 1.42602, y 1.42653. 1122×1402 is not exactly 4:5, so the aspect changes by 0.04%.
- **Iris edit:** gamma 1.35 applied to values up to 175 inside feathered iris discs, cut at the upper lid. Catchlights are unchanged. 4,574 pixels differ from a plain LANCZOS upscale, all inside the iris discs.
- **Record:** `manifest.json` (`upscale.8`, `stage_8`).

**Checks:**

| Check | Result |
|---|---|
| Size | PASS. 1600×2000, same aspect as the reference within 0.5%. |
| Framing vs reference | PASS. Shift dx 0.0%, dy 0.3%. |
| Darkest 1% | 39. Full range, as expected for stage 8. |
| Upscale detection | Round trip 0.157, below 0.20, so the pixels are recognized as upscaled. It is **declared** in the manifest. |
| 100% inspection | Eyes, lips, beard, hair and the four corners: no halos, ringing, letters or symbols. The irises now read dark, close to the brows, with catchlights intact. Fine hatching is slightly softer than a native 1600 px drawing would be. That is expected and is not described as added detail anywhere. |
| Identity, stage 3 lines, light | Unchanged from candidate 1, which passed. Only resampling and the iris edit were applied. |

**Stage 8 is approved** as the fixed reference for deriving stages 7 → 4.

**Notes for those stages:**
- They are 1600×2000, the same size as stage 8.
- They inherit the upscale. Record `"upscale": {"7": "derived from upscaled stage 8", ...}` for each.
- Run `scripts/self-portrait-stage-qa.py` after each one is delivered.

**Pipeline change:** both scripts now accept stages that are larger than the 1122×1402 reference when the aspect matches. They analyze at reference scale and crop at full scale. The reference itself is still not publishable until a compliant version arrives.

## Stage 8 frozen as the master portrait (2026-12-14)

- `stage-8-finished-portrait.png` is frozen:
  - its sha256 is in `stage-8.frozen.sha256`;
  - the file is read-only in the working copy;
  - `self-portrait-stage-qa.py` stops if the file ever differs from that hash.
- Stages 7 → 4 are derived from it. Stage 8 itself is never edited.

## Stage 7 production workflow: refined shading

**Goal:** the same drawing one session earlier. The forms are modeled in 4–5 clear graphite values, before texture and the darkest accents are added.

**Skill taught:** modeling form with a limited value scale.

### Input

- `stage-8-finished-portrait.png` (1600×2000), the only visual input. Do not use the photo reference: a photo invites the editor to re-render instead of simplify.

### Value targets

These come from stage 8, measured after removing fine texture.

| | Stage 8 now | Stage 7 target |
|---|---|---|
| Paper / background | 250 | 245–250, unchanged |
| Lit skin (forehead, image-left cheek, nose bridge) | ~200–225 | **V1 ≈ 220** |
| Half-tone (turning planes, image-right forehead, under the cheekbones) | ~135–165 | **V2 ≈ 175** |
| Shadow side of the face, eye sockets, under the nose and chin | ~100–135 | **V3 ≈ 135** |
| Hair, beard, shirt, core shadows | ~60–100 | **V4 ≈ 100** |
| Darkest accents (pupils, nostrils, lip seam, deepest hair) | ~40–60 | **V5 ≈ 75**: no black; the darkest 1% stays at 45 or above |

### Remove

- skin pores and grain;
- single hairs and stray curls;
- stubble dots, with the beard shown as a toned mass with a soft edge;
- eyelash detail, the iris pattern and the darkest pupil value;
- the crisp hatching texture in the shirt and background;
- tiny highlights.

### Keep exactly

- **Shapes and placement:** the silhouette, the framing and every feature's position and shape (the stage 3 lines must still fit).
- **Light:** light from the viewer's left. The shadow shapes and their edges stay where they are, softened but not moved.
- **Hair:** the forehead fringe and the curl masses, as grouped values.
- **Beard:** the beard and mustache outline.
- **Shirt:** the shirt neckline.
- **Wall shadow:** the soft wall shadow on the right.
- **Medium:** graphite on paper. The strokes should be visible as broad, even hatching or blending. They must never read as flat digital fills, and there must be no hard-edged color bands.

### Not allowed

- posterizing, thresholding or "cutout/stamp" filters;
- any new feature, change of expression or retouching of the face;
- letters, symbols, signatures, watermarks or frames;
- resizing or cropping. The output is exactly 1600×2000.

### Suggested editing prompt (for an image-editing model, with stage 8 attached)

```
Edit this exact graphite pencil portrait into an earlier, less finished stage of the same drawing.
Keep the identical person, pose, framing, proportions, hairstyle, beard and mustache shape,
T-shirt, and the light coming from the viewer's left. Do not move or redraw any feature.
Reduce it to about five clearly separated graphite values: paper white, light, half-tone, shadow,
and a dark (not black) for hair and beard. Remove fine texture: no pores, no individual hairs,
no stubble dots, no eyelash detail. Show hair and beard as soft-edged toned masses with a few
broad stroke directions. Use broad even pencil hatching and blending, never flat digital fills,
posterization or screen-print bands. Keep the darkest tones medium-dark gray, with no pure black.
No text, letters, symbols, signature or watermark. Output exactly 1600x2000 pixels.
```

### Acceptance (run after delivery as `stage-7-refined-shading.png`)

1. **Run `python3 scripts/self-portrait-stage-qa.py`.** It must pass every one of these:
   - stage 8 unchanged;
   - size 1600×2000;
   - 4–6 value plateaus;
   - darkest 1% at 45 or above;
   - correlation with stage 8 of 0.80 or more (shadow shapes kept);
   - fine texture at most 0.70 of stage 8;
   - lighter than stage 8 overall.
2. **Run `python3 scripts/self-portrait-stages.py --review`.** The framing shift against the reference must stay within 1.5%.
3. **Check by eye** against the stage 3 overlay: eyes, nose base, mouth, ears and jaw sit on the lines.
4. **Check at 100%:** the eyes, mouth, beard, hair and corners from `review/qa/`. Look for text-like marks, any screen-print banding, and smeared or invented features.
5. **Record in `manifest.json`:**
   - the stage 7 file;
   - origin "AI-generated illustration, derived from stage 8 by image editing (tool, date)";
   - `upscale.7`, "derived from the upscaled stage 8".

Stage 6 is derived from the approved stage 7 in the same way.

## Stage 7 candidate 1 (2026-12-14): FAIL

- **File:** `candidates/stage-7-candidate-1.png`, the owner's `stage-7-refined-shading.png`, sha256 `356886c6de99715a…`.
- **Stage 8:** still frozen (`3c437faf44849f4a`).

| Check | Result |
|---|---|
| Size | **FAIL**: 1122×1402, not 1600×2000. The owner's Desktop copy of stage 8 is also the 1122 px candidate (`5985061a…`), not the master. |
| Framing | PASS. The shift is 0.0% against the reference and 0.25% against stage 8. |
| Identity, hair, beard, clothing | PASS. It is the same drawing. |
| Light | PASS. The face reads 184 on the image left and 121 on the right; light comes from the viewer's left. |
| Simpler than stage 8 | **FAIL.** Correlation with stage 8 is 0.985 and the mean difference is only 13.6 levels. It is stage 8 lightened by about 6 levels, with the blacks lifted (darkest 1% is 57, against 39 in stage 8). |
| 4–6 values | **FAIL.** The face histogram is still a continuous gradient; QA finds only 3 broad plateaus, not 4–6 separated values. |
| Fine texture reduced | **FAIL.** 0.83 of stage 8; the target is 0.70 or less. At 2× the hair still has single strands and stray curls, the beard has individual hairs, and the eyelashes and iris pattern are still there. |
| Artifacts | **FAIL.** The worm-like squiggle texture on the skin (cheek, forehead) is stronger than in stage 8 and reads as a generator pattern, not graphite. No letters or symbols. |
| Stage 3 lines | PASS, because the geometry is unchanged from stage 8. |

### Corrections for the next attempt

1. **Use the 1600×2000 master** (`stage-8-master-1600x2000.png` on the Desktop) as the input. If the editor can only output about 1122×1402, deliver that size. Once the look is approved, it is upscaled to 1600×2000 with the documented stage 8 method and recorded as `upscale.7`.
2. **Make a real simplification, not a lighter copy:**
   - **Hair:** hair is 4–6 large curl masses, each a smooth value with a few broad stroke directions. No single strands or flyaways.
   - **Beard and mustache:** one soft-edged toned mass with an irregular outer edge. No individual hairs.
   - **Skin:** smooth blended graphite planes. No pores, grain or squiggle texture.
   - **Eyes:** shaped by tone only. Iris as one mid-dark value with a catchlight; no lashes drawn individually.
3. **Separate the values.** The lit forehead and image-left cheek (about 220), the turning planes (about 175), the shadow side (about 135), and hair, beard and shirt (about 100) should be visibly different steps, with soft transitions between them. A continuous photographic gradient does not meet this.
4. **Keep the shapes.** The shadow shapes, the wall shadow, the neckline and every feature's position stay as they are.

**Prompt addition:**
"This must look clearly less finished than the input: replace every individual hair, eyelash, stubble mark and skin texture with smooth blended pencil tone; group the hair into a few large masses; no squiggly or worm-like texture; keep five distinct value steps."

## Stage 7 brief v2 (owner, 2026-12-14)

**Decision:** stage 7 candidate 1 is rejected. The target is a **visibly unfinished academic pencil drawing** before fine detailing, not a lighter version of stage 8.

**Input:** only the 1600×2000 stage 8 master (`3c437faf…`), which stays unchanged.

**Must have:**
- identical identity, proportions and framing;
- **4–6 large hair masses** and no individual strands;
- beard and mustache as **soft tonal masses**;
- smooth graphite shading with no pores and no individual stubble;
- simplified eyes, with no lash detail and no iris texture;
- about **five clearly distinguishable graphite values**;
- light from the viewer's left;
- no squiggly texture, letters or stray marks;
- a clearly unfinished look next to stage 8.

**Not allowed:** posterization, thresholding, or a global brightness or contrast change.

**QA, added:** `corr_vs_8` must be between 0.80 and 0.95. `copy_of_8` = true (above 0.95) means a lighter copy and is rejected automatically; candidate 1 scored 0.985.

### Full prompt (stage 8 master attached)

```
Redraw this graphite portrait as an earlier, visibly unfinished stage of the same academic pencil
drawing, before any fine detailing. Keep exactly the same person, face proportions, pose, framing,
T-shirt and the light from the viewer's left; do not move or redraw any feature.
Simplify, do not just lighten:
- hair: 4 to 6 large curl masses, each one smooth blended tone with a few broad stroke directions;
  no individual strands, no flyaway hairs;
- beard and mustache: soft-edged tonal masses, no individual hairs or stubble dots;
- skin: smooth blended graphite planes, no pores, no grain, no squiggly or worm-like texture;
- eyes: shaped with simple tones, iris as one mid-dark value with a small catchlight,
  no individual eyelashes, no iris pattern;
- values: about five clearly separate graphite steps (paper, light, half-tone, shadow, dark gray),
  no pure black;
- background and shirt: broad even hatching, the soft wall shadow on the right kept.
It must look clearly less finished than the input, like an academic drawing halfway through.
No posterization, no flat digital fills, no text, letters, symbols, signature or watermark.
```

## Stage 7 candidate 2 (2026-12-14): FAIL on texture artifacts; everything else close

- **File:** `candidates/stage-7-candidate-2.png`, sha256 `6223a765c33348c7…`.
- **Stage 8:** still frozen (`3c437faf…`).
- **Not upscaled.** The owner's rule is to upscale only after a visual pass.

| Check | Result |
|---|---|
| Size | 1122×1402, fails 1600×2000. This would be fixable by the approved LANCZOS workflow, but it is not applied because the candidate fails visually. |
| Framing | PASS. Shift is 0.0% / 0.5% against the reference and 0.25% against stage 8. |
| Identity, proportions | PASS. Brows, eyes, nose, mouth, beard outline, moles, ears and neck match. |
| Stage 3 lines | PASS. Eye line, corners, nose base, mouth, the diagonal guides and the ears all fit. |
| Light | PASS. The face is 183 on the image left and 123 on the right; the wall shadow is on the right. |
| Visibly less finished | PASS. Hair, beard and eyes are clearly simplified. |
| Hair masses | PASS, with a note. About 6 large wave masses; silhouette IoU with stage 8 is 0.91. The curls have become smooth swept waves, a slightly different texture of hair than stage 8's tight curls. Acceptable as a block-in, but the curl rhythm should be kept. |
| Beard, lashes, skin detail | PASS. No individual hairs, lashes or pores. |
| Values | PASS. 4 plateaus, darkest 1% is 78 (no black), lighter than stage 8. |
| Texture ratio | PASS. 0.543, at or below 0.70. |
| Copy guard | PASS. Hair-detail correlation is 0.125, at or below 0.30 (candidate 1 scored 0.413). |
| Artifacts | **FAIL.** A worm-like, vermiculated squiggle texture covers the whole image: hair, beard, skin, shirt and background, clearly visible at 2× (`stage7-cand2-vs-stage8-detail.png`). The spec explicitly forbids it. No letters or symbols. |
| Pencil quality | **FAIL.** The face and hair read as soft airbrush. There are no visible graphite strokes in the skin or hair, only in the background, so it does not look like an academic pencil drawing. |

### Corrections for candidate 3 (keep everything else as it is)

1. **Remove the squiggle texture everywhere.** Shading should be smooth blended graphite or visible parallel or cross hatching, never a vermiculated or worm-like grain.
2. **Show pencil strokes.** Broad directional hatching that follows the forms on the forehead, cheeks and neck. Hair masses get strokes that follow the curl direction. It should look drawn, not airbrushed.
3. **Keep the curl rhythm.** Use the same 4–6 masses, but give their edges the stage 8 curl silhouette (round, tight curl groups) rather than smooth swept waves.

**Prompt addition:**
"no vermiculated, squiggly or worm-like texture anywhere; render all tone with visible graphite hatching strokes that follow the forms; keep the hair as a few masses but with the same tight-curl edges as the input."

### QA correction (my error, fixed)

The candidate-1 "copy guard" (broad-value correlation above 0.95) was wrong. A good stage 7 keeps the same shadow shapes, so its broad correlation also stays near 0.98: candidate 2 scored 0.984 and would have been rejected for the wrong reason. It is replaced by the hair detail-band correlation (above 0.30 = copy), which separates the two candidates (0.413 vs 0.125). Broad correlation is now only a lower bound (≥ 0.80, shadow shapes kept).

## Stage 7 candidate 3 (2026-12-14): FAIL, artificial texture remains

- **File:** `candidates/stage-7-candidate-3.png`, sha256 `58f51ebc04329774…`, 1122×1402.
- **Not upscaled.**
- **Stage 8:** still frozen (`3c437faf…`).

| Check | Result |
|---|---|
| Framing / stage 3 | PASS. Shift is 0.25% / 0.25% against the reference and 0.25% against stage 8. Geometry is unchanged. |
| Identity | PASS |
| Light | PASS. The face is 189 on the image left and 127 on the right; the wall shadow is on the right. |
| Hair masses with a curly silhouette | PASS. About 5–6 masses with curly edges restored; silhouette IoU with stage 8 is 0.91. |
| Beard and mustache as tonal masses | PASS |
| Eyes simplified | PASS |
| Values | PASS. 4 plateaus; darkest 1% is 74. |
| Copy guard | PASS. Hair-detail correlation is 0.052. |
| Visible hatching that follows the forms | Improved. Stroke-direction coherence went up from 0.21–0.41 (candidate 2) to 0.32–0.59. Diagonal hatching is visible on the forehead, cheeks, neck and wall. |
| Texture ratio | **FAIL: 0.728**; the limit is 0.70 or less. |
| Artificial texture | **FAIL.** At 100%, and clearly at 3×, a dense pattern of small curly, glyph-like marks sits under the hatching on the forehead, cheeks, beard, neck and T-shirt (`stage7-cand3-forehead-texture-3x.png`). This is the vermiculated texture the owner said to reject. |

### Diagnosis

The squiggle pattern has appeared in every candidate from this generator, and it is also faintly present in the frozen stage 8. It is very likely the generator's own texture at this output size, not something the prompt asked for, so more prompt wording is unlikely to remove it.

### Options (owner decision)

1. **Try a different image tool** for the stage 7 edit, or ask the current one for "clean, smooth paper; strokes only; no background texture or noise". This keeps everything generated.
2. **Controlled clean-up of candidate 3:** an edge- and orientation-preserving smoothing that removes the small isotropic squiggles while keeping directional hatching. The method would be documented in the manifest like the upscale. It is a deterministic filter, not a redraw. It would also need to be checked so it doesn't erase real strokes, and stage 8's faint texture would stay as frozen.
3. **Accept slightly more texture in stage 7.** Not recommended: it is the explicit rejection criterion.

## Stage 7: texture clean-up experiment on candidate 3 (2026-12-14): both versions REJECTED

**Setup:**
- The owner approved the experiment.
- The source `candidates/stage-7-candidate-3.png` is unchanged (sha256 `58f51ebc…`).
- Stage 8 is unchanged (`3c437faf…`).

**Method (`scripts/self-portrait-texture-cleanup.py`):** deterministic and direction-aware.
1. Split the image into a base layer (Gaussian σ 2 px), which is not touched, and a detail layer.
2. Smooth the detail layer only along the local stroke direction, taken from the structure tensor with ρ 5 px.
3. Attenuate detail where coherence is low. Nothing is blurred across strokes; there is no posterization or thresholding.

**Variants:**

| | σ along stroke | Attenuation | File |
|---|---|---|---|
| mild | 2.5 px | 0.35·(1−c)² | `candidates/stage-7-candidate-3-clean-mild.png` |
| moderate | 4.0 px | 0.6·(1−c)² | `candidates/stage-7-candidate-3-clean-moderate.png` |

**Automated QA:**

| | Original | Mild | Moderate |
|---|---|---|---|
| Texture ratio vs 8 | 0.728 | 0.356 | 0.288 |
| Plateaus / darkest 1% | 4 / 74 | 4 / 76 | 4 / 76 |
| Broad corr vs 8 / hair detail corr | 0.982 / 0.052 | 0.982 / 0.052 | 0.982 / 0.053 |
| Framing shift vs reference | 0.0 / 0.5% | 0.0 / 0.5% | 0.0 / 0.5% |
| Face brightness L/R | 189 / 127 | 189 / 127 | 189 / 127 |
| Broad tone change vs original | – | 0.10 | 0.11 |

All the numbers pass: tone, light, geometry and framing are preserved.

**Visual review** (`stage7-cleanup-experiment-100pct.png`, `-2x.png`, `-300pct.png`):
- **Squiggles:** the worm-like squiggles are gone in both variants. The diagonal hatching on the forehead, cheeks and neck survives.
- **New texture: fail.** The filter replaces the squiggles with a new artificial texture, a flowing, brushed smear (the "oil-paint filter" look). It shows on the hair masses, the beard, the lips and the brows, and it is visible at 100% on the 1600 px upscale. In the beard and lips it reads as paint or airbrush, not graphite. Moderate is worse than mild.

**Verdict:** both versions are rejected under the owner's rule: "if both versions damage the pencil strokes or leave visible artificial textures, reject them".
- An upscaled `stage-7-refined-shading.png` was produced before the final 100% check. It was deleted after that check.
- `manifest.json` records the experiment as rejected. No stage 7 is approved.
- The two cleaned variants are kept in `candidates/` for the record only.

### What this shows

- The squiggle texture is built into this generator's output. Neither prompting (candidates 2–3) nor filtering removes it without adding a different artificial look.
- Realistic routes for stage 7:
  1. A different image model or tool for the stage 7 edit.
  2. A person draws stage 7 (and 6–4) over a print of stage 8. This is the most authentic route, and those stages would then be labeled as human-drawn.
  3. Accept that the sequence shows fewer stages, for example reference → 2 → 3 → 8, and leave the intermediate stages out.

## Final decision (owner, 2026-12-14): four-image sequence "From Photo to Finished Portrait"

The stage 7 experiments are stopped; stages 4–7 are not produced and not published. The article shows four images and never says "eight stages":

| # | Published file (1600×2000 JPEG) | Source | Origin |
|---|---|---|---|
| 1 | `self-portrait-sequence-1-ai-reference-portrait.jpg` | `stage-1-reference-1600x2000.png` | AI-generated fictional adult, mirrored; controlled LANCZOS upscale from 1122×1402 (×1.42602 / ×1.42653), `upscale.1` in the manifest |
| 2 | `self-portrait-sequence-2-loomis-construction.jpg` | `scripts/self-portrait-stages.py` | computed at 1600×2000 from the landmarks (measured at 1122×1402, `landmarks_size`, scaled per axis) |
| 3 | `self-portrait-sequence-3-face-proportions.jpg` | same | computed, same landmarks |
| 4 | `self-portrait-sequence-4-finished-graphite-portrait.jpg` | frozen stage 8 master (`3c437faf…`, unchanged) | AI-generated, owner-approved |

Checks: framing shift finished vs reference 0.0 / 0.3% of the width; fit R = 449.4 px (= 315 × 1.426, same as before); stage 3 red lines laid over the finished portrait land on the eye corners, nose, mouth and ears (`review/sequence-3-over-finished.png`); both portrait images are lit from the viewer's left (face left/right mean 143/73 reference, 177/113 finished).
