import type { Article, BlogImage } from "@/lib/blog/types";

/**
 * How to draw a self portrait from a photo (English, US market).
 *
 * Research: Google Trends, US, 2025-12-14 to 2026-12-14 (relative interest
 * only, no volumes): "how to draw a self portrait" is the top related query
 * for "how to draw a portrait"; "self portrait drawing" and "how to draw a
 * portrait from a photo" are related queries for "draw from photo".
 * Data pack: TRENDS-DATA-PACK-US-2026-12.md (owner's research folder).
 * Brief and review notes: docs/editorial/how-to-draw-a-self-portrait/.
 *
 * Images: diagrams computed by scripts/self-portrait-diagrams.py from one 3D
 * portrait bust (scripts/portrait_head.py) built on the Loomis landmarks of
 * scripts/loomis-diagrams.py: outlines, hidden lines, form and cast shadows
 * and both camera comparisons are computed (no image generator, photo or
 * tracing). They are diagrams of a model, not pencil drawings of a person.
 * No photo of a real person is used or published.
 *
 * "From Photo to Finished Portrait" (four images, scripts/self-portrait-stages.py,
 * provenance in assets/blog-source/2026-12-self-portrait-stages/manifest.json):
 * 1 an AI-generated reference portrait of a fictional adult (OpenAI image
 * generation, 2026-12-14, mirrored, LANCZOS upscale 1122x1402 -> 1600x2000);
 * 2-3 the Loomis construction and proportion checks computed from landmarks
 * measured on it; 4 the owner-approved AI-generated finished graphite-style
 * portrait. Not human artwork and not Sketch Steps app output. The planned
 * intermediate stages were rejected and are not published.
 *
 * Scheduled for 2026-12-14. publishedAt = UTC date of the production deploy:
 * if the merge happens on a later day, update it to that day.
 */

const DIR = "/blog/how-to-draw-a-self-portrait";

const png = (name: string, width: number, height: number, alt: string): BlogImage => ({
  src: `${DIR}/${name}.png`,
  alt,
  width,
  height,
});

const jpg = (name: string, alt: string): BlogImage => ({
  src: `${DIR}/${name}.jpg`,
  alt,
  width: 1600,
  height: 2000,
  // Portraits readers compare in detail: shown 640 x 800 on desktop instead of 512 x 640.
  displayMaxHeight: 800,
});

const images = {
  seqReference: jpg(
    "self-portrait-sequence-1-ai-reference-portrait",
    "AI-generated reference portrait of a fictional young man with short curly dark hair, a short beard and mustache and a dark T-shirt, in front view against a light wall, lit from the viewer's left so the right side of his face and the wall behind him are in shadow",
  ),
  seqConstruction: jpg(
    "self-portrait-sequence-2-loomis-construction",
    "Loomis construction on blank paper, fitted to the reference portrait: a gray cranium ball with the two side planes, the hairline and nose guide lines, the brow line and the center line in red, and the jaw drawn from the side planes down to the chin",
  ),
  seqProportions: jpg(
    "self-portrait-sequence-3-face-proportions",
    "Proportion checks on blank paper over a light gray Loomis construction, in red: the eye line with tick marks at the corners of both eyes, a nose line and a mouth line, dashed lines from the inner eye corners to the sides of the nose and from the pupils to the corners of the mouth, short marks at the top and bottom of the ears, and two brackets from the top of the skull to the eye line and from the eye line to the chin, the lower one longer",
  ),
  seqFinished: jpg(
    "self-portrait-sequence-4-finished-graphite-portrait",
    "AI-generated finished portrait in a graphite pencil style of the same fictional young man, same framing and pose, with curly hair, short beard, dark T-shirt and the shadow on the right side of the face and on the wall",
  ),

  hero: png(
    "how-to-draw-a-self-portrait-from-a-photo-hero",
    2400,
    1260,
    "Three stages on the same three-quarter head and shoulders: a red cranium ball, side plane, center line and brow line over a faint outline; then the head drawn in lines with the eyes, nose, mouth, ears and hair placed; then the same drawing with the shadow side and the cast shadows under the nose, lip and jaw shaded gray",
  ),
  setup: png(
    "self-portrait-photo-setup-window-light-camera-distance",
    2000,
    1400,
    "Top-down plan of a photo setup: a person in front of a plain wall, window light coming from one side and a little in front at about 45 degrees, and a camera at eye height at least 5 feet away",
  ),
  distance: png(
    "self-portrait-mistake-arms-length-selfie-distortion",
    2000,
    1300,
    "The same head shown at the same height in two photos. Marked as a mistake, an arm's-length selfie: the face looks narrower and the ears almost disappear behind the cheeks. Marked as the fix, a photo from about 5 feet away, zoomed in: the ears and the width of the face look normal",
  ),
  height: png(
    "self-portrait-mistake-camera-below-eye-level",
    2000,
    1300,
    "The same three-quarter head from two camera positions, computed with a real camera perspective. Marked as a mistake, a camera below eye level and close: the underside of the jaw shows, the chin looks large and the red brow and nose lines arch upward. Marked as the fix, a camera at eye level: the brow and nose lines run straight across",
  ),
  angle: png(
    "self-portrait-find-head-angle-center-line-brow-line",
    2000,
    1300,
    "Two copies of a three-quarter head with short hair. On the left, the center line runs in red from the hairline down the bridge of the nose and through the lips to the chin, and the brow line runs in red along the eyebrows. On the right, over a light gray head, a red cranium ball sits inside the hair outline, with the oval side plane in red in front of the ear",
  ),
  proportions: png(
    "self-portrait-face-proportions-check-front-view",
    1600,
    2000,
    "Front view of a face with proportion checks: brackets show the eye line halfway between the top of the skull, drawn dashed inside the hair, and the chin; the eye line is divided into five equal eye-widths; dashed lines drop from the inner eye corners to the sides of the nose and from the pupils to the corners of the mouth; dashed lines show the ear between the brow line and the bottom of the nose. Labels: Ear, Nose, Mouth",
  ),
  blockIn: png(
    "self-portrait-block-in-hair-neck-shoulders",
    1600,
    2000,
    "A three-quarter head and shoulders over light gray construction lines, with the hair mass, the neck and the shoulders blocked in in red: the hair as one shape around the skull with the hairline across the forehead, two neck lines from under the jaw and behind the ear, the neckline of the shirt and the shoulder lines sloping down from the neck",
  ),
  shadows: png(
    "self-portrait-shadow-shapes-light-and-shadow",
    1600,
    2000,
    "A three-quarter head and shoulders lit from the viewer's left. The side of the face and the cheek on the right, the side of the nose, part of the hair and the far side of the neck are shaded light gray as the shadow; the cast shadows under the nose, under the lower lip and under the jaw on the neck are a darker gray",
  ),
  eyesHigh: png(
    "self-portrait-mistake-eyes-too-high",
    2000,
    1300,
    "Two front-view heads. Marked as a mistake, the eyes sit above the middle of the head and the skull above them is too small, shown by unequal red brackets. Marked as the fix, the eyes sit halfway between the top of the skull and the chin, shown by two equal brackets",
  ),
  overview: png(
    "how-to-draw-a-self-portrait-from-a-photo-overview",
    2400,
    3000,
    "Self portrait from a photo in six numbered panels: 1, light from one side with the camera at least 5 feet away; 2, an arm's-length selfie next to a photo taken from about 5 feet; 3, the center line, brow line, cranium ball and side plane; 4, the proportion checks in front view; 5, the hair mass, neck and shoulder lines; 6, the light and shadow shapes",
  ),
  og: png(
    "how-to-draw-a-self-portrait-og",
    1200,
    630,
    "How to draw a self portrait from a photo: build the head, place the features, map the shadows",
  ),
};

const article: Article = {
  id: "how-to-draw-a-self-portrait",
  category: "portraits",
  author: "team",
  related: ["how-to-draw-a-face", "loomis-method", "how-to-draw-a-realistic-eye"],
  translations: {
    en: {
      slug: "how-to-draw-a-self-portrait",
      title: "How to Draw a Self Portrait From a Photo, Step by Step",
      seoTitle: "How to Draw a Self Portrait From a Photo",
      description:
        "Draw a self portrait from your own photo: take a photo that's easy to draw, find your head's angle, check proportions, then block in hair and shadows.",
      excerpt:
        "Take a photo that's easy to draw from, find the angle of your head, check the proportions against the photo, then block in the hair and the shadow shapes.",
      status: "published",
      publishedAt: "2026-12-14",
      heroImage: images.hero,
      socialImage: images.og,
      body: [
        {
          type: "paragraph",
          text: "A self portrait from a photo is a drawing of your own face made by looking at a picture of yourself instead of a mirror. This guide covers the whole process: taking a photo that's easy to draw from, finding the angle of your head, building it with the [Loomis method](/blog/loomis-method), checking the proportions against the photo, and blocking in the hair and the shadow shapes. You need a photo of yourself, paper, a pencil and an eraser.",
        },
        {
          type: "paragraph",
          text: "The goal is a drawing you make by hand from the photo, not a traced or filtered copy of it. Tracing gets an outline, but it skips the decisions that make a portrait work: how the head turns, which shapes are in shadow, and what makes your face different from a generic one.",
        },

        { type: "heading", level: 2, text: "Why draw from a photo instead of a mirror" },
        {
          type: "list",
          items: [
            "**A photo holds still.** In a mirror, the view changes every time you look down at the paper and back up. In a photo, the angle, the expression and the light stay the same for as long as you draw.",
            "**You can measure on a photo.** Hold a pencil against a print, zoom in on a screen, or turn the photo upside down to see shapes instead of features.",
            "**The trade-off:** a photo can distort your face if it's taken too close, and it flattens the light. Step 1 is about avoiding both.",
          ],
        },
        {
          type: "tip",
          title: "Why your drawing may look \"off\" to you",
          text: "You mostly see your face in a mirror, which shows it reversed. A photo shows it the way other people see it, so an accurate drawing can still feel slightly wrong to you. Some phones save front-camera photos mirrored and some don't. Pick one version of the photo and draw from it all the way through.",
        },

        { type: "heading", level: 2, text: "Step 1: Take a photo that's easy to draw from" },
        { type: "heading", level: 3, text: "Stand back and zoom in" },
        {
          type: "paragraph",
          text: "At arm's length, your nose is much closer to the camera than your ears. The middle of the face gets enlarged and the sides shrink: the face looks narrower and the ears can almost disappear behind the cheeks. From about 5 feet away, the difference between near and far parts of the head is small. Put the camera on a shelf or tripod with the timer on, or ask someone to take the picture, then zoom in or crop until your head fills the frame. Zooming changes the framing, not the perspective. Only the distance does that.",
        },
        {
          type: "image",
          image: images.distance,
          caption:
            "The same head in both pictures, computed with a real camera perspective and shown at the same height. At arm's length (left) the face narrows and the ears almost vanish; from about 5 feet (right) the proportions look normal.",
        },
        { type: "heading", level: 3, text: "Keep the camera at eye level" },
        {
          type: "paragraph",
          text: "A camera held below your eyes shows the head from below: the brow and nose lines arch upward, the chin looks bigger and the forehead looks smaller. It's a valid view, but it's harder to draw and easy to misread as a long chin. For a first self portrait, put the camera at the height of your eyes and look into it, or just past it.",
        },
        {
          type: "image",
          image: images.height,
          caption:
            "Computed with a real camera perspective: a camera held low and close (left) shows the underside of the jaw and bends the brow and nose lines upward. At eye level (right) they run straight across the face.",
        },
        { type: "heading", level: 3, text: "Use window light from one side" },
        {
          type: "paragraph",
          text: "Sit next to a window so the light reaches your face from one side and a little in front, at roughly 45 degrees. Turn off the flash and the room lights. Light from one direction splits the face into clear light and shadow shapes, which you'll draw in step 6. A flash on the camera lights everything from the front and flattens the face into outlines. A plain wall behind you keeps the edge of the head and hair easy to see.",
        },
        {
          type: "image",
          image: images.setup,
          caption:
            "The setup from above: window light from one side and a little in front, a plain wall behind you, and the camera at eye height at least 5 feet away.",
        },
        {
          type: "paragraph",
          text: "Two more choices make the drawing easier. A relaxed, neutral expression is simpler than a wide smile, which changes the shape of the eyes, cheeks and mouth. And a slight turn of the head, a three-quarter view, shows the side of the face and makes the head read as a solid form; a straight front view is easier to measure. Either works.",
        },

        { type: "heading", level: 2, text: "Step 2: Prepare the photo and the paper" },
        {
          type: "list",
          items: [
            "**Crop to head and shoulders.** Leave a little space above the hair and below the shoulders.",
            "**Show it at drawing size.** Print the photo, or put it on a tablet next to your paper, so the head is about as big as the one you'll draw. Comparing is much easier at the same size.",
            "**Make a black-and-white copy.** Without color, it's easier to see which areas are light and which are dark (step 6).",
            "**Mark the top and bottom first.** Put a light mark for the top of the hair and one for the chin on the paper before drawing anything else, so the head fits and leaves room for the neck and shoulders.",
          ],
        },

        { type: "heading", level: 2, text: "Step 3: Find the angle of your head" },
        {
          type: "paragraph",
          text: "Before drawing a single feature, find two lines on the photo. The **center line** runs from the middle of the forehead down the bridge of the nose, through the middle of the lips to the middle of the chin. The **brow line** runs through both eyebrows. Together they show the pose: if the center line sits to one side of the face and curves, the head is turned that way; if the brow line slopes, the head is tilted. Draw both lightly on your paper at the same angle.",
        },
        {
          type: "paragraph",
          text: "Then fit the Loomis construction to those lines: a ball for the cranium, the oval side plane on the side you can see, and the jaw down to the chin. [What is the Loomis method?](/blog/loomis-method) explains each part. One rule matters most for a self portrait: size the ball to your skull, not to your hair. Hair sits on top of the skull and can add a lot of height and width. If you fit the ball to the outside of the hair, the face ends up too small.",
        },
        {
          type: "image",
          image: images.angle,
          caption:
            "Left: the center line and the brow line show how the head turns and tilts. Right: the cranium ball fitted to the skull, inside the hair, with the side plane in front of the ear.",
        },

        { type: "heading", level: 2, text: "Step 4: Check the proportions against your photo" },
        {
          type: "paragraph",
          text: "These guidelines help you check a drawing. They are averages, not rules:",
        },
        {
          type: "list",
          items: [
            "The eyes sit about **halfway between the top of the skull and the chin**. Hair adds height on top, so in your photo the eyes can look lower than the middle of the whole shape. That's expected.",
            "At the eye line, the face is about **five eye-widths** across, with about one eye-width between the eyes.",
            "The sides of the nose fall roughly below the **inner corners of the eyes**.",
            "The corners of the mouth fall roughly below the **pupils**.",
            "The ears sit between the **brow line and the bottom of the nose**.",
          ],
        },
        {
          type: "image",
          image: images.proportions,
          caption:
            "Proportion checks in front view. The dashed arc inside the hair is the top of the skull: measure from there, not from the top of the hair.",
        },
        {
          type: "paragraph",
          text: "Wherever your photo differs from these averages, trust the photo. Eyes a little closer together, a longer nose, a wider jaw: those differences are what makes the drawing look like you. To check a distance, compare it with another one on the photo instead of measuring in inches. For example, hold your pencil against the photo to see whether the brow line to the bottom of the nose is as long as the bottom of the nose to the chin, then check the same two distances on your drawing.",
        },

        { type: "heading", level: 2, text: "Step 5: Block in the hair, neck and shoulders" },
        {
          type: "paragraph",
          text: "Draw the hair as one big shape before any strands. Find where the hairline crosses the forehead, where the hair meets the temples and the tops of the ears, and the outside edge of the hair around the skull. Then draw the neck: two lines from under the jaw and from behind the ear down toward the shoulders. Check the width of the neck against the width of the jaw in your photo before you commit to it. Finish the block-in with the shoulder lines sloping down from the neck.",
        },
        {
          type: "image",
          image: images.blockIn,
          caption:
            "The block-in in red: the hair as one mass that sits on the skull, the neck, and the shoulder lines. Keep these lines light; you'll refine them later.",
        },

        { type: "heading", level: 2, text: "Step 6: Map the light and shadow shapes" },
        {
          type: "paragraph",
          text: "Squint at the photo until the details blur. The face breaks into a few large light and dark shapes. With light from one side, the shadow usually covers the side of the head and the cheek away from the light and part of the eye socket on that side. Darker cast shadows sit under the nose, under the lower lip and under the jaw on the neck.",
        },
        {
          type: "paragraph",
          text: "Outline these shapes lightly, then fill the shadow with one even, light tone and leave the light side as bare paper. Two values are enough at this stage. Add the darker cast shadows only after the big shapes look right next to the photo.",
        },
        {
          type: "image",
          image: images.shadows,
          caption:
            "Light from the left, with the shadows computed on a 3D model: the shadow side (light gray) and the darker cast shadows under the nose, the lower lip and the jaw.",
        },

        { type: "heading", level: 2, text: "Step 7: Refine the features and build up the tones" },
        {
          type: "list",
          items: [
            "**Work on the whole face at once.** Bring both eyes, the nose and the mouth along together instead of finishing one feature before the next. That keeps them in proportion to each other.",
            "**Darken gradually.** Build each tone in light layers. Dark pencil is hard to erase.",
            "**Draw edges, not outlines.** In the photo, most edges are where a light shape meets a darker one. A dark line around the face or the nose makes the drawing look flat.",
            "**Draw the shapes you see, not symbols.** An eye isn't an almond with lashes all around. Look for the shape of the eyelids, the shadow the upper lid casts on the eye, and the lashes as a dark edge. [How to draw a realistic eye](/blog/how-to-draw-a-realistic-eye) goes through this in nine stages.",
            "**Check the likeness in reverse.** Look at your drawing in a mirror, or take a photo of it and flip it. Mistakes you've gotten used to, like a tilted mouth or one eye higher than the other, jump out when the image is reversed.",
          ],
        },
        {
          type: "paragraph",
          text: "To see a portrait carried from construction lines to finished shading, follow [how to draw a face step by step](/blog/how-to-draw-a-face). It shows nine pencil stages of one drawing.",
        },

        { type: "heading", level: 2, text: "From Photo to Finished Portrait" },
        {
          type: "paragraph",
          text: "Here are the construction and proportion steps applied to one face, and the kind of result they lead to. The portrait and the finished drawing are **AI-generated illustrations of a fictional person**: not a photo of a real person, and not a drawing made by hand. The construction and proportion lines are computed from measurements of that portrait. The work in between, blocking in the hair and mapping the shadows, is covered in steps 5 and 6 above.",
        },
        {
          type: "image",
          image: images.seqReference,
          caption:
            "1. The reference, standing in for your photo: an AI-generated portrait of a fictional person, in front view at eye level, with light from the viewer's left.",
        },
        {
          type: "image",
          image: images.seqConstruction,
          caption:
            "2. The Loomis construction, computed from measurements of the reference: the cranium ball sized to the skull inside the hair, the side planes, the brow line and center line in red, and the jaw down to the chin (step 3).",
        },
        {
          type: "image",
          image: images.seqProportions,
          caption:
            "3. The proportion checks, computed from measurements of the same reference (step 4). Here the bracket from the eyes to the chin is a little longer than the one from the top of the skull to the eyes, because this face has a long lower third. The drawing follows the face, not the average.",
        },
        {
          type: "image",
          image: images.seqFinished,
          caption:
            "4. The finished portrait: an AI-generated illustration in a graphite pencil style, made from the same reference with the same framing and light. It shows where the steps lead; it was not drawn by hand.",
        },

        { type: "heading", level: 2, text: "Common self-portrait mistakes" },
        {
          type: "image",
          image: images.eyesHigh,
          caption:
            "Eyes placed too high leave too little room for the skull (left). Check that the eyes sit about halfway between the top of the skull and the chin (right).",
        },
        {
          type: "list",
          items: [
            "**Eyes too high.** Placing the eyes high on the head leaves too little room for the skull, and the face starts to look like a mask. Check the halfway point from step 4.",
            "**An arm's-length selfie as the reference.** The distortion goes straight into the drawing: a narrow face and ears that almost disappear. Retake the photo from farther away (step 1).",
            "**Fitting the head to the hair.** The skull is inside the hair. Fitting the construction to the outside of the hair makes the face too small (step 3).",
            "**Outlining everything.** Dark outlines around the face and features flatten the drawing. Let shapes of light and shadow make the edges (step 7).",
            "**Going dark too early.** Strong darks before the proportions are checked make every correction harder.",
          ],
        },

        { type: "heading", level: 2, text: "Self portrait at a glance" },
        {
          type: "image",
          image: images.overview,
          caption:
            "The process in six panels. [Open the full-size guide](https://sketchsteps.app/blog/how-to-draw-a-self-portrait/how-to-draw-a-self-portrait-from-a-photo-overview.png) (2400 × 3000 px).",
        },

        { type: "heading", level: 2, text: "Keep practicing" },
        {
          type: "paragraph",
          text: "Draw yourself from a few different photos: a front view, a three-quarter view, light from the other side. Each one trains a different part of the process, and comparing them shows which mistakes you repeat.",
        },
        {
          type: "paragraph",
          text: "Sketch Steps can help with practice: it turns your own photos into step-by-step drawing tutorials. Each portrait tutorial starts with Loomis construction lines and builds up to a finished sketch, one step at a time.",
        },
      ],
    },
  },
};

export default article;
