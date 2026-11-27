---
name: sprite-art-pipeline
description: Build layered sprite art and prove every spec renders.
---

# Sprite Art Pipeline

Turn a 2D game's hand-drawn or procedural character art into real pixel art by compositing
layers from an attribution-licensed base library, then prove with a test that every
combination the game can produce actually exists on disk. The pipeline is data-driven:
game specs drive the art, never the other way round.

## When to Use

Building or replacing character, enemy or item art, or the scene drawn behind those sprites, in a game or interactive app; a sprite
editor or character customiser; a gallery of rendered asset combinations. Triggers on
"make the sprites look real", "replace the procedural art", "add a character creator",
"sprite test", "every outfit/weapon/hair variant".

Don't use for: generated illustrations or photos (image generation skills), motion-graphics
compositions (`hyperframes-*`), or layout verification of the surrounding UI (`visual-verify`).

## Prerequisites

- A base asset library with per-layer PNG strips plus JSON definitions carrying z-order,
  coordinates and an attribution `credits` block per asset (the Liberated Pixel Cup
  generator is the reference shape: `body`, `hair`, `beard`, `eyes`, `ears`, `head`,
  `clothes`, `feet`, `legs`, `weapon`, plus a monster/enemy set).
- Pillow for the builder (`terminal: python3 -c "import PIL"` to confirm).
- License check before committing: base libraries ship CC-BY-SA 3.0 and/or GPL 3.0, which
  force attribution on the whole app. Serve the credit file, see `references/licensing.md`.

## Procedure

0. **Audit the art you were handed before you commit to compositing it.** Measure
   every supplied file's pixel dimensions and unique colour count before treating it
   as sprite material:
   ```bash
   python3 -c "from PIL import Image; im=Image.open('ref.png').convert('RGB'); print(im.size, len(im.getcolors(maxcolors=1<<24) or []))"
   ```
   A file that is tall, high-resolution and carries tens of thousands of unique colours
   is an illustration, not pixel art: it cannot be sliced into a layered, palette-swappable
   sheet without being redrawn, and forcing it into the pipeline produces mush on downscale.
   Classify it as art direction and keep it out of the asset set.
1. **Inventory the base library into scratch, not the repo.** Clone or download it to the
   scratch directory (the cache prunes it, the repo does not), and read its sheet
   definitions to learn layer names, z-order, animation rows and coordinate offsets.
   Done when you can name every layer the builder will consume.

2. **Write the spec table first.** Enumerate every visible variation the game offers as
   data (race, body, outfit x colourway, hair style x colour, beard, accessory, skin, eye,
   weapon, enemy type, size class) with its layer mapping. The spec table is the contract;
   the builder, the manifest and the test all read it. Done when the table covers every
   customization the editor can produce.

3. **Build the compositor** (`tools/` in the repo): for each spec, stack layer strips in
   z-order onto a canvas at the target cell size, recolour layers that ship greyscale via
   their mask, and write one strip per animation row (idle, walk, slash, thrust, cast,
   shoot, hurt). Emit a manifest mapping spec keys to strip files with the draw order so
   the client never guesses z-order. Done when the gallery route renders every spec.

4. **Wire the game to the manifest.** The runtime picks strips by animation row and
   recolours nothing; palette is baked at build time. Keep the in-game editor: it edits
   spec fields, not pixels, so it keeps working unchanged. Done when the editor's changes
   appear as different strips, and the old procedural path is gone rather than kept as a
   fallback (two art paths double the test surface).

5. **Write the sprite test before you trust anything.** Read the spec table from the game
   code, derive every combination it can produce, and assert the composed file exists for
   each. Count and print the resolved combinations. Done when the test fails loudly if you
   delete one strip, and passes on a clean build.

6. **Verify visually, then on the deployed artifact.** Shoot the gallery route (every
   combination at once: fastest way to spot a blank or mis-z-ordered composite), then each
   game surface that shows a sprite (stage, editor, tracker thumbnails, avatars) with a
   CDP screenshot script. Ask the vision pass a defect-shaped question per surface
   ("is the character blank or pixel-art?", "is the label clipped?") rather than "does this
   look good". Finish through the `visual-verify` gate, including the production URL.

## Original props for 2D web games

For a new rigid environment prop, use Blockbench's Generic Model as an art tool, not a runtime dependency. Save the editable `.bbmodel` with its texture embedded, export a transparent orthographic PNG and reopen the model in a fresh editor tab. Use a large viewport and frame the whole silhouette before cropping: the preview crop only trims what is already in frame. Check all edges, alpha, and legibility at the actual sprite size. Use integer scaling and nearest-neighbor for pixel art; keep existing character sheets and gameplay state unchanged. Artwork illustrating a multiplayer phase must follow existing public phase state, never reveal or derive private roles or votes.

## Pitfalls
- "Pixel art" that is anti-aliased anime art is not grid-true: check resolution first (688x1024 is not a sprite sheet size), then unique colour count with PIL (`len(set(img.convert("RGB").getdata()))`, 47k-91k means gradient shading, not a palette). Quantise to 32-64 colours and nearest-neighbour upscale only after the check, or downstream pixel snapping produces mush.

- **A cut-out rig rotates its limb pieces; it never stretches them.** Lifting limbs from a drawn figure and driving them with two-bone IK tempts a `scale(len/restLen, 1)` per bone so the foot lands exactly, and the thigh and shin linework then changes length through the stride (one ranch study ran 0.89x to 1.39x), which reads as a costume morph. Keep bone scale at 1, solve the knee for the rest lengths, and let the foot target move instead; log the min and max bone scale factor in the rig test and require both within 0.97 to 1.03.
- **Travel follows the source figure's facing.** A donor drawn from the back walks into the picture (up the path, shrinking), a profile walks across it. Moving a back view along screen x, or a profile sprite down toward the camera, reads as a crab walk however clean the foot contacts are. State the donor's facing and the path's screen angle in the handoff, and pick the donor to fit the path, not the path to fit the donor.
- **A missing strip fails silently.** An `<img>` that 404s or a canvas with no loaded
  image renders blank with no console error, so the failure mode is a character-shaped hole
  in the game. Only the spec-driven file-existence test and a look at the gallery catch it;
  a green unit test suite does not.
- **An icon source added to the sprite needs registration, or it silently never ships.**
  Dropping an SVG into the icons folder does nothing on its own: the build reads an explicit
  list, so an unregistered icon is absent from the sprite and every surface shows a broken
  glyph with no failing test. Register it in the same change that adds the file, then
  rebuild and grep the emitted sprite for its id.
- **Hand-counting expected sprites in the test drifts from the spec table.** A hardcoded
  "expect 464" passes after you add a variant that never built. Derive the expectation from
  the spec data so a new spec without art fails the build.
- **Animation rows are per weapon position, not per animation name.** A thrust row exists
  for spears, not for swords; an animator keyed only on animation name picks an empty row
  and the attack draws nothing. Key on weapon class, and scale oversize weapon layers at
  composite time or the swing reads tiny against a 64px body.
- **Art drawn by code reads as amateur next to real art.** Procedural blocks cannot compete
  with hand-drawn layers at the same size; if a base library covers the style, migrate
  instead of polishing the generator. The migration is cheaper than the third polish pass.
- **A code-drawn scene behind hand-drawn sprites is rejected as asset mismatch, not as bad
  art.** The sprites are fine; the fidelity gap is the defect, and a critique pass will call
  it "style clash", "murky contrast" or "dead space". Quantise every fill to the sprites'
  texel grid (round each rect to a multiple of the sprite cell, draw in 8-16px blocks), swap
  smooth gradients for stepped hard-edged fills (concentric bands instead of a radial glow),
  keep the palette inside the sprites' shadow/mid/light family, size characters to read at
  the viewing distance (a couch TV stage wants heroes around a quarter of the stage height),
  and centre each group on its own half of the frame: corner-pinned characters with an empty
  middle reads as unfinished. That buys procedural environment art a pass beside hand-drawn
  sprites; procedural characters still do not pass. Judge it through `visual-verify`'s
  fidelity check.
- **Order the fixed-height readout by what the table must act on.** Prompts (vote, act)
  above passive lists (initiative, log), or the clip eats the prompt exactly when the
  session is busiest. See `visual-verify` for the verification half of this rule.
- **Attribution is not optional.** CC-BY-SA and GPL base art require authorship, file and
  licence to travel with the app. Generate the credit file from the asset definitions, do
  not type it by hand, and serve it at a stable route.

## Verification

- `terminal: npm test` (or the repo's test command) green, with the sprite test printing
  the number of resolved combinations against the number of existing strips.
- Gallery route shot: every combination visible, none blank, none mis-layered.
- Per-surface shots: stage, editor, tracker, avatar; each read with a defect-shaped vision
  question and the answer recorded.
- Production: `curl -o /dev/null -w "%{http_code}"` on the manifest, a sample strip and the
  credit route, then the same screenshot set against the live URL.

## References

- `references/licensing.md` — licence obligations, credit file generation, what to serve.