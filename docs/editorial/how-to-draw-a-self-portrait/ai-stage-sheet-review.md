# Review: AI-generated 8-stage sheet supplied by the owner (2026-12-14)

**Not integrated into the article yet.** This file records why, and what a usable version needs.

- **What was supplied:** one image, 1199×1312 px (PNG/WebP), with eight panels and text baked in: 1 Reference Photo, 2 Loomis Construction, 3 Set the Proportions, 4 Add the Features, 5 Hair and Contours, 6 Add the Base Shadows, 7 Refine the Details, 8 Finished Portrait.
- **Origin (as stated by the owner):** AI-generated, the "reference photo" included. It is not a photograph of a real person, the stages were not drawn by a human, and they are not Sketch Steps app output.
- **The file is not committed** to the repo or to `public/`.

## Findings

| # | Stage | Problem | Why it matters for the article |
|---|---|---|---|
| 1 | All | Each panel is about 287×382 to 290×410 px; the whole sheet is 1312 px on its long side | The image standard is at least 1600 px on the long side, with no upscaling. At 287 px a panel is blurry on a phone (375 px at 2× needs about 750 px) and too small for Google Images. |
| 2 | All | Titles and captions are baked into the image | The text can't be indexed, translated or corrected, and it repeats what the article says |
| 3 | 1 | The "photo" is AI-generated and taken from below eye level: the underside of the jaw shows and the head is tipped back | It contradicts Step 1 of the article, "camera at eye level". It must never be described as a photograph. |
| 4 | 2 | The red center line runs past the chin, down the neck into the shirt | In the Loomis method the center line ends at the chin |
| 5 | 2 | The center line curves and a side-plane oval is drawn on one side, as for a turned head, but the reference and stages 3–8 are front views | The construction does not match the pose being drawn |
| 6 | 3 | The second red "1/3" line runs through the **eyes**, not the brow line; the third is below the base of the nose, through the upper lip area | The thirds are hairline–brow–nose base–chin. The diagram teaches the wrong landmarks. |
| 7 | 3 | The caption says "eyes on the center line" | The center line is the vertical midline; the eyes sit on the eye line, below the brow line |
| 8 | 4–5 vs 1, 7–8 | Stages 4–5 are clean-shaven with light eyes, and the hair is restyled and lighter in stage 5. The photo and stages 7–8 have stubble, a mustache and dark eyes. | Not the same person, so it fails "every stage follows the same reference" |
| 9 | 5–8 | The head pose changes: stages 6–8 have the chin raised and a different face shape from 3–5 | A sequence must keep the pose and proportions fixed |
| 10 | 8 | The nose, brows and hairline of the finished drawing differ from the photo | The "finished portrait" is not a likeness of the reference, which is the article's main lesson |

Items 4–7 are construction errors and must not be published as drawing instruction. Items 8–10 break the consistency requirement.

## What a usable version needs (regeneration brief)

1. **Separate files, no text.** One image per stage, each at least 1600 px on the long side (for example 1600×2000), PNG or high-quality JPG. Labels, captions and alt text go in the article.
2. **Reference that follows the article.** Camera at eye level, about 5 ft away, three-quarter or front view, neutral expression, light from one side, plain background. It is labeled "AI-generated reference portrait" in the caption.
3. **One identity and pose in all eight stages.** Same framing, pose, face shape, hair, beard and eye color as the reference. Stage N is stage N−1 with more added; nothing changes.
4. **Construction that matches the pose:**
   - the ball;
   - the side plane, only where that side is visible;
   - the center line from hairline to chin, no further;
   - the brow line through the brows.
5. **Proportions:** thirds marked at the hairline, the brow line, the base of the nose and the chin. Optionally, the eye line halfway between the top of the skull and the chin.
6. **Shading** that follows the reference's light direction in stages 6–8.

## Planned integration (once the regenerated files pass this review)

- A new section after Step 7: "One portrait, eight stages". It gets eight `image` blocks, or two 2×2 groups if the layout needs fewer images.
- Filenames: `self-portrait-stage-1-ai-reference-portrait.jpg` through `self-portrait-stage-8-finished-pencil-portrait.jpg` in `public/blog/how-to-draw-a-self-portrait/`.
- Each caption says the images are AI-generated illustrations (reference and stages), not a photograph, not drawn by a person, and not Sketch Steps output.
- The existing computed diagrams stay. They are what teaches the anatomy, proportions and perspective.
- Still exactly one CTA (the standard end-of-article one).
- The AI-assistance disclosure becomes required (standards §2), not optional.
