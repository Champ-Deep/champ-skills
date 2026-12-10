---
name: hibit-pixel-scenes
description: Use when Champ wants images in his hi-bit pixel art style (navy night, marigold light, cream): company or product scenes, card art, comic panels, heroes, or his pixel host mascot.
license: MIT
---

# Hi-bit pixel scenes

Champ's house illustration style, chosen 10 Dec 2026 for deependhq.com ("this style is bang on"). It reads like a key scene from a modern indie game: crisp square pixels, dithered skies, warm marigold light against a deep navy night. One palette for every image, so a page full of them looks like one world.

## What to make

- **A scene for a company or product.** Show what it actually does, with people doing the work, in one place you could walk into. Not a metaphor that needs a caption. Champ rejected the first round of company scenes because a bridge or an observatory did not say "enterprise data" or "data intelligence".
- **The host mascot.** Use Champ's own sprites in `references/host-sprites/` (five expressions) and the brief in `references/host.md`. For a new pose, pass a sprite as an image reference; never redraw him from text alone. Keep adult proportions, about 7.5 heads tall. A text-only sprite came out short and stout and was rejected.
- **Comic panels.** Same style, wider frames (16:9 or 3:2), one clear action per panel, leave space for a caption box.

## The locked look

Champ locked this style on 10 Dec 2026: every new image must look like the twelve company scenes. Two kinds of drift were rejected: a close-up of one cute, anime-style character (the first tool scenes) and a bright outdoor sunset (the first Champions Club scene). So every image is:

- A wide establishing shot from slightly above eye level, of an interior you could walk into, with tall windows onto a navy dusk sky, city or water.
- Several adults at small scale doing the work. No close-up faces, no anime or chibi styling.
- Marigold only for lamps, screens and highlights; the rest navy, cream and warm grey.
- Made with the LakeB2B scene as an image reference (see below), so pixel size and dithering match.

## The prompt

Every prompt is the reference line, the style block, the composition line and one scene line. Copy the first three word for word; only the scene line changes.

```text
Match the style of the reference image exactly: same pixel size, same dithering, same navy dusk palette, same wide view and small adult figures. Hi-bit pixel art illustration, like a key scene from a modern indie game. Crisp square pixels on a clean grid, ordered dithering in skies and shadows, 3 to 4 tone shading per colour, no blur, no text, no logos. Palette: deep navy night #0E1A33 and its blues, marigold #F4A62A for every lit lamp, screen and highlight, cream #F4EBD9, warm grey #A9ABA6. Dusk light with warm marigold sources. Composition: wide establishing shot from slightly above eye level, an interior you could walk into, several adult people at small scale busy with the work, no close-up faces, no anime style, tall windows onto a navy dusk city. Scene: <who is doing what, where, and the two or three objects that prove what the business is>.
```

Reference image: attach `references/style-sample-lakeb2b.png` (or, on Higgsfield, the LakeB2B job `d03876e8-6762-4c50-add5-b1513db888ff`) as the image reference on every scene. Without it the model drifts.

Writing the scene line:

1. Start with what the business is, in plain words ("a B2B data company at work").
2. Put people in it doing the core job, and name the props that prove it: contact lists and a funnel for data, headsets and desk phones for VoIP, server racks and a deploy screen for cloud.
3. Give one setting with depth: a glass office by a lake, a beach club terrace, a workshop floor.
4. Never ask for words, logos or brand names; models spell them wrong. Screens show shapes (rows, bars, funnels, maps), not text.

`references/style-sample-lakeb2b.png` shows the target look. `references/scenes.md` holds the scene lines used for the twelve Champions companies and the deependhq tools. Reuse and adjust them.

## Model and settings (Higgsfield)

Tested 10 Dec 2026 on the same LakeB2B scene, 1k, 1:1:

| Model (Higgsfield id) | Verdict |
|---|---|
| GPT Image 2.6 (`gpt_image_2_6`), quality high | **Default.** Holds the palette best, cleanest pixel grid, people and props read at card size, no stray text. About 2 credits at 1k. |
| Nano Banana 2.1 (`nano_banana_2_1`) | Good pixels and dithering. Drifts to purple skies and sometimes writes words on screens. Fine for backgrounds. |
| Nano Banana 3 (`nano_banana_3`) | Rich detail and nice isometric depth, but greys out the marigold. Use when depth matters more than palette. |
| Seedream 5.5 (`seedream_5_5`) | Softer, more painted than pixel, cyan screens off palette. Avoid for this style. |

- Scenes: `gpt_image_2_6`, `quality: high`, `resolution: 1k`, `aspect_ratio: 1:1` for cards, `16:9` or `3:2` for heroes and comic panels.
- Mascot pose: `gpt_image_2_6`, `quality: high`, `resolution: 2k`, `background: transparent`, `aspect_ratio: 2:3`, with one of the sprites in `references/host-sprites/` uploaded as an image reference.
- Higgsfield runs at most 4 jobs at once: batch in fours, wait, then the next four.
- Price a batch with `estimate_image_cost` first and say the credits in your report.

## Using the images on a page

- Save as WebP at 800 px for cards (about 100 to 150 KB each); keep the 1k original.
- On a dark card add a scrim from navy at the top and bottom so titles stay readable; do not put white text straight on the bright middle of a scene.
- A pixel sprite scales with `image-rendering: pixelated` at whole-number multiples (2x, 3x, 4x). A detailed scene does not need it.
- Screenshots of real product screens do not mix with these scenes. Champ called a row of screenshots "really bad" next to pixel cards. Give each product its own scene instead.

## Check before delivering

- Does the scene say what the business does without a caption? If you have to explain it, redo the scene line.
- Is every light source marigold and the night navy? Purple, teal or cyan means a drift: regenerate.
- No letters anywhere in the picture.
- People look like adults with normal proportions, at small scale. No close-up faces.
- Put it in a grid beside three of the company scenes. If it stands out, regenerate.
