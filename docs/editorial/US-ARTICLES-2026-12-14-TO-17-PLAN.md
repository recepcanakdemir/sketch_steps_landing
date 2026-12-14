# Four English articles, 14–17 December 2026: briefs and production plan

- **Owner request:** 2026-12-14.
- **Quality reference:** `/blog/loomis-method`.
- **Rules:** `docs/editorial/standards.md`, `docs/blog.md`.
- **Evidence:** Google Trends, US, 2025-12-14 to 2026-12-14, from `TRENDS-DATA-PACK-US-2026-12.md`.
  - Values are **relative interest only**: no volumes and no difficulty scores. Each 5-term comparison set is scaled separately.
  - Sets 7 and 9 below are the data pack's set numbers.
- **One branch and one Draft PR per article.** Nothing merges or deploys without the owner's approval of that PR.

| Date | Article | Slug (proposed) | Primary query | Status |
|---|---|---|---|---|
| Dec 14 | How to Draw a Self Portrait From a Photo | `how-to-draw-a-self-portrait` | how to draw a self portrait | **Draft PR open** (`feature/en-self-portrait-from-photo`) |
| Dec 15 | How to Draw a Side Profile Step by Step | `how-to-draw-a-side-profile` | side profile drawing / how to draw a side profile | Planned |
| Dec 16 | How to Draw a Nose Step by Step | `how-to-draw-a-nose` | how to draw a nose | Planned; artwork blocker (see below) |
| Dec 17 | How to Draw Lips Step by Step | `how-to-draw-lips` | how to draw lips | Planned; artwork blocker (see below) |

## What can be reused

- **Head model and renderer:** `scripts/loomis-diagrams.py`. Classes `View`, `Head`, `Panel`, `Canvas`; labels, mistake and fix marks, arrows. The owner approved the model on 2026-12-02.
  - Import it (as `scripts/self-portrait-diagrams.py` does); never edit it.
  - Its outputs are frozen (`assets/blog-source/2026-12-loomis/frozen.sha256`).
- **Self-portrait additions** in `scripts/self-portrait-diagrams.py`:
  - features placed by the guidelines;
  - a hair mass sampled from the surface, with normals;
  - neck and shoulders;
  - a perspective camera;
  - two-value shadow fills;
  - the overview sheet builder.

  Move these into a shared module only when a second article needs them.
- **Page features:** overview-sheet layout (2400×3000, six numbered panels), hero and social-card pattern (2400×1260, scaled to 1200×630), alt and caption conventions, internal links.
- **Not reusable as step images:** the nine V2 face and eye stages. They belong to their own articles, and the Japanese roadmap rules out reusing them as new step sequences.

## Dec 15: How to Draw a Side Profile Step by Step

- **Evidence:** "side profile drawing" averages 11.8 in Set 9, against "side face drawing" 4.4 and "3/4 face drawing" about 0. Related queries: "how to draw side profile", "side profile reference", "girl/woman/man side profile drawing". Under "how to draw a face", "how to draw a face looking up" is rising (+70%). Use "side profile" wording.
- **Angle:** the profile built on the Loomis ball, then the face line from brow to chin.
- **Outline:**
  1. The profile ball, with the side plane as a full circle.
  2. The ear behind the middle of the head.
  3. Brow, nose and chin lines; the facial thirds.
  4. The face line: brow ridge, nose, the area between nose and mouth, lips, chin.
  5. The jaw, the neck angle (the neck leans forward) and the back of the skull.
  6. Placing the eye in profile (a wedge set back from the face line).
  7. A tilted-up and tilted-down profile.
  8. Mistakes and fixes:
     - the eye drawn in front view inside a profile;
     - the ear too far forward;
     - the back of the skull too small;
     - a vertical neck.
  9. Overview.
- **Artwork:** about 9–10 diagrams. All can come from the existing model: `View(90)` and `PROFILE_FACE` already exist, and L4/L5 already draw profiles. New work: a profile eye, lips and nose detail, the neck angle and the mistake panels.
- **Blocker:** none for the diagrams. A finished pencil profile, if wanted, needs artwork (see "Blockers").
- **Feasibility:** achievable for Dec 15 if the owner reviews the PR the same day.

## Dec 16: How to Draw a Nose Step by Step

- **Evidence:** "how to draw nose" averages 8.0 in Set 7, steady all year (against "how to draw eyes" 36.9 in the same set). Related queries: "how to draw nose easy", "nose step by step", "realistic nose", "good nose" (+120%).
- **Angle:** the nose as simple forms (bridge, ball of the tip, two wings, the area under the nose), then light and shadow.
- **Outline:**
  1. Placing the nose on the face: the nose line, and the width against the inner eye corners.
  2. A box or wedge construction.
  3. The ball of the tip and the wings.
  4. The nostrils as shapes, not holes.
  5. The nose in front, three-quarter and profile view.
  6. The planes of the nose and its shadow shapes.
  7. Pencil stages to a finished, shaded nose.
  8. Mistakes and fixes:
     - nostrils drawn as two dark dots;
     - an outlined bridge;
     - a nose too narrow for the eyes.
  9. Overview.
- **Artwork:**
  - Construction, view and plane diagrams can be computed: a nose sub-model of a wedge, a tip sphere and wing spheres, placed by the existing model.
  - **Realistic shaded pencil stages cannot be computed honestly** with this tooling.

## Dec 17: How to Draw Lips Step by Step

- **Evidence:** "how to draw lips" averages 5.5 in Set 7. Related queries: "lips step by step", "lips realistic", "lips side view" (+80%), "thick lips" (+170%), "how to draw a smile" (+60%).
- **Angle:** the mouth as a curved form wrapped around the teeth.
- **Outline:**
  1. Placing the mouth: the corners below the pupils, about a third of the way from the nose to the chin.
  2. The line where the lips meet: the corners and the shape of its central dip.
  3. The upper lip: the dip in the middle of its top edge and the small ball shape at its center.
  4. The lower lip.
  5. The lips in three-quarter and side view.
  6. Light and shadow: the upper lip is usually darker, the lower lip lighter, with a shadow under it.
  7. Pencil stages to finished lips.
  8. Mistakes and fixes:
     - a hard outline all around;
     - a flat, straight mouth line;
     - corners that don't turn in.
  9. Overview.
- **Artwork:** construction and view diagrams can be computed (the curved line where the lips meet, the lip masses on a cylinder form). **Shaded pencil stages have the same blocker as the nose.**

## Blockers (need the owner)

1. **Pencil-stage artwork for the nose and lips** (and, optionally, finished examples for the self portrait and the profile). A step-by-step article on a single feature needs real shaded stages; computed line diagrams cannot show pencil rendering honestly. Options:
   - **a)** Hand-drawn stages by a team member: 6–9 scans per feature, plus a note on the materials used.
   - **b)** Sketch Steps output from a rights-cleared photo, cropped to the nose or lips.
     - Only if the owner confirms the app's stages are usable this way.
     - The app has no nose- or lips-only feature, and none may be claimed.
     - The source photo needs publication rights.
   - **c)** Publish the nose and lips articles as construction-and-shadow guides (diagrams only, like the Loomis explainer) and link the face article for rendering. This needs the owner's agreement, because the request asked for step-by-step drawing instruction.

   Without a decision on 1, the Dec 16 and Dec 17 articles can be written and illustrated as far as option c, and then stop.
2. **Review capacity.** Each PR needs a person who draws to check the diagrams (standards §3), plus the owner's approval, on the day it is meant to publish. `publishedAt` must equal the UTC deploy date.
3. **Style approval.** The self-portrait diagrams add hair, a neck and gray value fills to the frozen Loomis style. Approving that once covers all four articles.

## Release mechanics (each article)

1. Branch from current `main`: `feature/en-<slug>`.
2. Add the diagram script and its images, the article (`status: "published"`, the scheduled `publishedAt`), the registry entry, and `docs/editorial/<id>/review.md`.
3. Run `tsc`, eslint, `next build`, `check-seo.py`, and Playwright at 1280 and 375 px: images, overflow, one CTA, headings, links, canonical, BlogPosting and BreadcrumbList.
4. Open a Draft PR. The owner reviews, marks it ready, merges on the publish day, then verifies production.
5. Never put two articles in one PR. Never publish ahead of schedule.
