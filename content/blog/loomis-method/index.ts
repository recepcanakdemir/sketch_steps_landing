import type { Article, BlogImage } from "@/lib/blog/types";

import ja from "./ja";

/**
 * What is the Loomis method? (English explainer, US market).
 *
 * Research: docs/research/US-SEO-KEYWORD-RESEARCH-2026-12.md (PR #20),
 * Article 2 and §8.0 (query ownership: the face tutorial keeps "loomis method
 * step by step" and "loomis method for beginners"; this page answers "loomis
 * method", "loomis method drawing" and "loomis head (method)").
 * Text: docs/editorial/loomis-method/draft.md. Construction facts checked
 * against Andrew Loomis, Drawing the Head and Hands (1956), Plates 1-3, 7 and
 * 18: docs/editorial/loomis-method/accuracy-review.md.
 *
 * Images: diagrams computed by scripts/loomis-diagrams.py from one 3D head
 * model (no image generator, photo or tracing), and the overview built from
 * them by scripts/loomis-overview.py. Visual design approved and frozen by
 * the owner on 2026-12-02 (assets/blog-source/2026-12-loomis/frozen.sha256).
 * Illustrations reviewed and approved by the owner on 2026-12-02:
 * docs/editorial/loomis-method/review.md.
 *
 * Published, approved by the owner on 2026-12-02. publishedAt = UTC date of
 * the production deploy. If the merge happens on a later day, update it to
 * that day.
 *
 * Japanese (ja): localized adaptation with Japanese-labeled diagrams (./ja.ts).
 */

const DIR = "/blog/loomis-method";

const png = (name: string, width: number, height: number, alt: string): BlogImage => ({
  src: `${DIR}/${name}.png`,
  alt,
  width,
  height,
});

const images = {
  hero: png(
    "loomis-method-head-construction-hero",
    2400,
    1260,
    "Loomis method head construction in front, three-quarter and profile view: a ball with the side plane outlined in red, a center line, brow, nose and chin guidelines, and the jaw down to the chin",
  ),
  sheet: png(
    "loomis-method-head-construction-front-three-quarter-profile",
    2400,
    1500,
    "Labeled Loomis head construction sheet: the same head in front, three-quarter and profile view, with the hairline, brow line, nose line and chin line running across all three and the side plane outlined in red",
  ),
  ball: png(
    "loomis-method-cranium-ball-and-side-plane",
    2000,
    1250,
    "A plain circle labeled cranium ball, and an arrow to the same ball turned to three-quarter view with an oval side plane cut off its side, shaded gray and outlined in red",
  ),
  sidePlane: png(
    "loomis-method-side-plane-front-three-quarter-profile",
    2400,
    1300,
    "The side plane in three views: thin curves at both edges of the ball in front view, a clear oval in three-quarter view and a full circle in profile, with the ear just behind the middle of the side plane",
  ),
  thirds: png(
    "loomis-method-front-view-guidelines-facial-thirds",
    1600,
    2000,
    "Front view of a Loomis head with the hairline, brow line, nose line and chin line in red, three equal spaces between them marked one third each, and the chin line below the ball",
  ),
  jaw: png(
    "loomis-method-jaw-construction-front-and-profile",
    2000,
    1250,
    "Loomis jaw construction in front and profile view: the jaw line in red comes down from the side of the head, turns at the corner of the jaw and meets the chin on the chin line; in profile the ear sits behind it",
  ),
  tilt: png(
    "loomis-method-head-tilted-up-and-down",
    2000,
    2300,
    "The same Loomis head tilted up and tilted down, each in three-quarter view and in side view on a still neck: tilted up, the brow and nose lines arch upward; tilted down, they sag",
  ),
  centerLine: png(
    "loomis-method-mistake-straight-center-line",
    2000,
    1250,
    "Mistake and fix on a head turned to three-quarter view: a straight vertical center line marked with a red cross, and a center line curving over the ball through the nose, marked with a green check",
  ),
  chin: png(
    "loomis-method-mistake-chin-on-the-ball",
    2000,
    1250,
    "Mistake and fix in front view: the jaw closing on the ball's outline, which makes the lower face too short, marked with a red cross, and the chin one unit below the nose line, below the ball, marked with a green check",
  ),
  overview: png(
    "loomis-method-at-a-glance-overview",
    2400,
    3000,
    "The Loomis method at a glance: six numbered diagrams in two columns, the cranium ball, the side planes, the brow, nose and chin lines, the jaw and chin, tilting the head, and the full construction in front, three-quarter and profile view",
  ),
};

const article: Article = {
  id: "loomis-method",
  campaignToken: "blog_loomis_method",
  category: "loomis-method",
  author: "team",
  related: ["how-to-draw-a-face", "how-to-draw-a-realistic-eye"],
  translations: {
    en: {
      slug: "loomis-method",
      title: "What Is the Loomis Method? A Beginner's Guide to Head Construction",
      seoTitle: "What Is the Loomis Method? Head Construction Explained",
      description:
        "What the Loomis method is and how it works: the cranium ball, side planes, center line, brow, nose and chin lines, and how to turn the head to any angle.",
      excerpt:
        "The cranium ball, the side planes and a few guidelines: how Andrew Loomis's head construction works, and how it helps you draw a head from any angle.",
      status: "published",
      publishedAt: "2026-12-02",
      heroImage: images.hero,
      socialImage: {
        src: `${DIR}/loomis-method-og.png`,
        alt: "Loomis method head construction in front, three-quarter and profile view",
        width: 1200,
        height: 630,
      },
      body: [
        {
          type: "paragraph",
          text: "The Loomis method is a way to draw the human head by building it from simple shapes first: a ball for the skull, two flat sides, a jaw and a few guidelines that tell you where the brow, nose and chin go. You only draw eyes, a nose and a mouth once that structure is in place. This guide explains each part of the construction, what it's for, and how the same lines let you draw a head turned or tilted in any direction.",
        },

        { type: "heading", level: 2, text: "Who was Andrew Loomis?" },
        {
          type: "paragraph",
          text: "The Loomis method is named after Andrew Loomis (1892–1959), an American illustrator who taught drawing through a series of instruction books. He describes the head construction most fully in *Drawing the Head and Hands* (1956). In that book's foreword, he says he first built his book *Fun with a Pencil* (1939) on the same plan. Art teachers and online courses still use his construction today, often in simplified or adapted forms. So two Loomis tutorials may not match each other line for line. This guide follows the measurements in *Drawing the Head and Hands* and says where common teaching versions differ.",
        },

        { type: "heading", level: 2, text: "Why the Loomis method works" },
        {
          type: "paragraph",
          text: "Proportion mistakes are easiest to fix while the head is still a ball and a few light lines. The Loomis method makes you decide the size, angle and proportions of the head before you commit to any detail.",
        },

        { type: "heading", level: 2, text: "The parts of the Loomis head" },
        {
          type: "image",
          image: images.sheet,
          caption:
            "The same construction in three views. The ball, the side plane and the guidelines turn together with the head.",
        },

        { type: "heading", level: 3, text: "1. The cranium ball" },
        {
          type: "paragraph",
          text: "Start with a circle. It stands for the cranium, the rounded upper part of the skull, not for the whole head: the face and jaw hang below it. Draw it light and loose. Several overlapping strokes are fine, because you'll adjust it.",
        },
        {
          type: "image",
          image: images.ball,
          caption: "The cranium ball, then the same ball with a flat side plane sliced off.",
        },

        { type: "heading", level: 3, text: "2. The side planes" },
        {
          type: "paragraph",
          text: "A skull is narrower from side to side than a ball, so Loomis \"slices\" a flat area off each side. On the drawing, that cut is an oval (or circle) on the side of the ball. How much of it you see depends on the view:",
        },
        {
          type: "list",
          items: [
            "**Front view:** you see the side planes almost edge-on, as narrow curves near the outline.",
            "**Three-quarter view:** you see one side plane as a clear oval.",
            "**Profile:** the side plane faces you as a full circle.",
          ],
        },
        {
          type: "paragraph",
          text: "The side plane is your best clue to which way the head is turned. It also tells you where the ear goes. Draw a vertical line through the middle of the side plane: the ear attaches just behind it, between the brow line and the nose line (both explained below).",
        },
        {
          type: "image",
          image: images.sidePlane,
          caption: "How much of the side plane you see tells you how far the head is turned. The ear sits just behind its middle.",
        },

        { type: "heading", level: 3, text: "3. The center line" },
        {
          type: "paragraph",
          text: "Draw a line down the middle of the face, from the top of the ball to below it, where the chin will be. It divides the face into left and right halves. Because it lies on the surface of a round form, it curves when the head turns and leans when the head tilts. Every feature you place later is centered on it.",
        },

        { type: "heading", level: 3, text: "4. The brow, nose and chin lines" },
        {
          type: "paragraph",
          text: "Four horizontal guidelines cross the center line:",
        },
        {
          type: "list",
          items: [
            "**Brow line:** where the eyebrows sit. Loomis draws it around the middle of the ball, like an equator. The eyes sit just below it.",
            "**Hairline:** the top of the forehead, about halfway between the brow line and the top of the ball.",
            "**Nose line:** the bottom of the nose. Measure the forehead (hairline to brow line) and mark the same distance below the brow line, on the center line. That puts the nose line inside the ball, above its bottom edge.",
            "**Chin line:** the same distance again below the nose line. It falls below the ball.",
          ],
        },
        {
          type: "paragraph",
          text: "So the spaces from hairline to brow, brow to nose, and nose to chin are equal in Loomis's construction: the facial thirds.",
        },
        {
          type: "image",
          image: images.thirds,
          caption: "The facial thirds are a starting point. Measure the real face you're drawing and adjust.",
        },
        {
          type: "paragraph",
          text: "Many tutorials place the hairline and the nose line at the top and bottom of the side-plane circle. That's a teaching shortcut, not a rule from the book. It gives the same result only when the circle is drawn that size, about two-thirds of the ball's width. If your circle is bigger or smaller, measure the thirds along the center line instead.",
        },
        {
          type: "paragraph",
          text: "Real faces vary, and many tutorials (including ours) move these lines to match a particular face. Use the thirds to check your drawing, not as a rule it must obey.",
        },

        { type: "heading", level: 3, text: "5. The jaw and chin" },
        {
          type: "paragraph",
          text: "The jaw attaches to the side of the head about halfway around the ball, just in front of the ear. From the front, the two jaw lines come down from the sides of the head, turn at the corners of the jaw and meet at the chin on the center line. In profile, the jaw line runs down from in front of the ear to the corner of the jaw, then forward to the chin.",
        },
        {
          type: "image",
          image: images.jaw,
          caption: "The jaw from the front and in profile. Both views end on the same chin line.",
        },

        { type: "heading", level: 2, text: "How to draw the head at an angle" },
        {
          type: "paragraph",
          text: "This is where the method earns its keep. Because every guideline is drawn on a ball, you turn the head by turning the ball. All the lines follow.",
        },
        {
          type: "list",
          items: [
            "**Turning left or right:** the center line moves toward the side the head turns to and curves with the ball. The side plane on the far side disappears, and the near one grows into an oval.",
            "**Tilting up:** the front of the face moves up, so the brow, nose and chin lines bow upward in the middle, like an arch. You see more of the underside of the jaw.",
            "**Tilting down:** the lines sag in the middle, like a bowl. You see more of the top of the head.",
          ],
        },
        {
          type: "image",
          image: images.tilt,
          caption:
            "Tilted up, the guidelines arch; tilted down, they sag. The side views show the same tilt against a level line: the neck stays still and the head turns on top of it.",
        },
        {
          type: "paragraph",
          text: "Try drawing three balls side by side: one facing you, one turned partway, one in profile. Put the side plane and the center line on each before you add anything else.",
        },

        { type: "heading", level: 2, text: "Common Loomis method mistakes" },
        {
          type: "list",
          items: [
            "**A flat center line on a turned head.** If the head is turned, the center line curves with the ball. A straight line makes the face look pasted onto the head.",
            "**The side plane on the wrong side.** The visible side plane is always on the side the head turns away from. Check it against your reference before you place the ear.",
            "**The ball drawn as the whole head.** The face and jaw continue below the ball. A chin drawn on the circle makes the face too short.",
            "**Following the diagram instead of the face.** The thirds are averages. Measure your reference and move the lines.",
            "**The \"Loomis look\".** Heads built only from the construction can all start to look alike. Use the method for structure, then draw the features you actually see.",
          ],
        },
        {
          type: "image",
          image: images.centerLine,
          caption:
            "On a turned head, the center line curves over the ball. Drawn straight down the middle, it pulls the features off the face.",
        },
        {
          type: "image",
          image: images.chin,
          caption:
            "The chin sits one unit below the nose line, below the ball. Closing the jaw on the ball makes the lower face too short.",
        },

        { type: "heading", level: 2, text: "Is the Loomis method good for beginners?" },
        {
          type: "paragraph",
          text: "Yes, for most beginners it's a useful place to start. It breaks a complex form into a few shapes you can check one at a time, and it gives you a way to draw heads at angles, which is hard to do by copying features alone. Its limitations are worth knowing too: it is a simplification, the proportions are idealized, and it says little about individual likeness. Other construction approaches exist, such as the Reilly method (which focuses on the rhythms of the features) or a planar head model like the Asaro head. Many artists combine them.",
        },

        { type: "heading", level: 2, text: "Is the Loomis method outdated?" },
        {
          type: "paragraph",
          text: "It's old, but the problem it solves hasn't changed: getting the structure and angle of a head right before the details. That's why it's still taught. What has changed is how people learn it. Many artists now use it loosely, as a quick structure, rather than as an exact set of measurements.",
        },

        { type: "heading", level: 2, text: "The method at a glance" },
        {
          type: "paragraph",
          text: "Here are the six parts on one page, in the order you draw them. Keep it next to your paper while you practice.",
        },
        {
          type: "image",
          image: images.overview,
          caption:
            "The Loomis method in six diagrams. [Open the full-size overview](https://sketchsteps.app/blog/loomis-method/loomis-method-at-a-glance-overview.png) (2400 × 3000 px).",
        },

        { type: "heading", level: 2, text: "See the method in a full drawing" },
        {
          type: "paragraph",
          text: "The construction above is the first part of a portrait. To see it carried through to a finished pencil drawing, follow [how to draw a face step by step](/blog/how-to-draw-a-face). It starts with the same ball, center line and side planes and ends with shading. When you know [how to draw a realistic eye](/blog/how-to-draw-a-realistic-eye), you can place it into the construction.",
        },
        {
          type: "paragraph",
          text: "Sketch Steps applies the same idea to your own photos: each portrait tutorial starts with Loomis construction lines and builds up to a finished sketch, one step at a time.",
        },

        { type: "heading", level: 2, text: "Sources" },
        {
          type: "list",
          items: [
            "Andrew Loomis, *Drawing the Head and Hands* (New York: The Viking Press, 1956): foreword, Plates 1–3 and 18 (the ball, the cross, and the proportions of the head), and Plate 7 (the action of the head on the neck).",
          ],
        },
      ],
    },
    ja,
  },
};

export default article;
