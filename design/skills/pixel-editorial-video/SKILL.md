---
name: pixel-editorial-video
description: Render code-drawn pixel-art editorial motion graphics with an audio-reactive RPG talking-face portrait, word-by-word karaoke subtitles, diagonal chapter wipes, and standing pixel-sprite overlays over UI or screencasts. Use when editing videos, creating explainers, product walkthroughs, reels, or talking-head motion graphics with the user's pixel-art character sprites from Drive ("Deep pixel art") or when asked for the "pixel editorial", "Jake Van Clief style", "RPG talking face", or "pixel motion graphic" video style.
---

# Pixel Editorial Video

Create crisp, code-drawn motion-graphic videos that pair hi-bit pixel-art characters with warm editorial typography, audio-reactive RPG talking-face portraits, karaoke captions, and standing sprite overlays over screen recordings or dark UI diagrams.

## When to Use

- Editing YouTube explainers, founder videos, product walkthroughs, or vertical reels in the pixel-art editorial motion-graphic style
- Animating any character sprite from the Google Drive folder `Deep pixel art` with audio-reactive lip sync and eye blinks
- Adding an RPG-style bottom talking-face dialogue bar with word-by-word highlighted subtitles to narrated clips
- Overlaying a standing pixel host and chalkboard callout sign onto screencasts or workflow timelines

Do not use for photorealistic cinema video generation (use Higgsfield or Veo instead) or static image-only assets.

## Visual System and Design Tokens

Keep every render locked to one cohesive palette and typographic hierarchy so motion graphics never drift into generic AI slop:

- **Background**: Deep warm espresso-plum radial vignette (`#2C171F` center to `#110A0E` edge)
- **Editorial Cards**: Warm parchment (`#FAF4EA`) with dark ink borders (`#2A1A1C`) and dark charcoal typography (`#181012`)
- **Primary Accent**: Warm amber/gold (`#E89D42`, bright karaoke highlight `#F5B762`, muted gold border `#B58752`)
- **Chalkboard Overlay**: Deep forest-slate (`#162A22`) framed with warm amber wood border (`#C48A48`)
- **CRT Terminal**: Warm beige bezel (`#D8CEBC`), dark screen (`#0C2014`), phosphor green text (`#4CE888`)
- **Typography**: Geometric sans (`Space Grotesk` or `Inter`) for headlines and subtitles, paired with bold monospace (`Roboto Mono` or `JetBrains Mono`) for badges, track labels, and terminal lines
- **Pixel Scaling Rule**: Always resize character sprites and pixel props with nearest-neighbor resampling (`Image.NEAREST` or CSS `image-rendering: pixelated`) so edges stay razor sharp

## Character Cast Rigging

The 5 transparent `688x1024` character sprites from Google Drive (`Deep pixel art`) are not stored in this skill. Download the one you need to a local file first and pass its path as `--sprite`. They are pre-mapped in `references/cast_manifest.json` with verified portrait crop boxes, mouth boxes, eye boxes, and skin-tone hexes:

- `deep`: Navy bomber jacket with lanyard (`Hi-bit-pixel-art-anime-character-sprite4.png`), the default host
- `analyst`: Navy blazer, round glasses, teal hair streak, tablet (`Hi-bit-pixel-art-anime-character-sprite5.png`)
- `tactician`: Silver ponytail, black cropped tactical jacket (`Hi-bit-pixel-art-anime-character-sprite.png`)
- `storyteller`: Auburn side-braid, cream/terracotta cardigan (`Hi-bit-pixel-art-anime-character-sprite2.png`)
- `creator`: Dark-teal hair, white headphones, powder-blue hoodie (`Hi-bit-pixel-art-anime-character-sprite6.png`)

## Workflow

1. **Gather Inputs**: Collect the voiceover audio file (`.wav` or `.mp3`), transcript or timed caption JSON, chosen character ID from `references/cast_manifest.json`, and target aspect ratio (`16:9` landscape `1280x720` or `9:16` vertical `720x1280`).
2. **Audit Sprites and Audio**: Confirm the character PNG is transparent RGBA and extract the audio amplitude (RMS) envelope at 30fps so mouth states (`0` closed, `1` mid, `2` wide) lock directly to speech energy.
3. **Plan Scene Beats**: Break the script into 2 to 5 visual beats using the four layout archetypes. The bundled script draws `overlay` (on the dark vignette background), `dialogue_bar` and one `wipe` per render. `workstation` and a screen-recording background are design targets the script does not draw yet, so build those beats separately and cut them together:
   - `workstation`: Retro pixel-art night window, tape-reel mainframe, wooden desk, and live-typing CRT monitor paired with animated editorial step cards or red-X stack strike-throughs
   - `overlay`: Dark UI timeline or live screen recording background with a standing pixel host on the right and a wood-framed chalkboard callout card
   - `wipe`: 0.65-second slanted diagonal striped warm-amber chapter wipe (`02`, `03`, etc.) that masks scene transitions cleanly
   - `dialogue_bar`: Persistent bottom RPG bar combining the framed talking pixel portrait, floating speaker nameplate, and word-by-word amber karaoke captions
4. **Write scenes.json**: The script reads one JSON file per render. Start from `references/example_scenes.json`:
   - `speaker`: nameplate text (defaults to the character's `display_name`)
   - `badge`: top-left pill label
   - `callout`: chalkboard card with `title`, `headline`, `sub`
   - `captions`: list of `{"start", "end", "text"}` in seconds; words highlight evenly across each span, so keep each caption to one phrase that fits 2 lines
   - `wipe` (optional): `{"start", "duration", "number", "title"}` for one chapter wipe
5. **Render via Script**: Run `scripts/render_pixel_editorial.py` (needs Python 3 with Pillow, plus `ffmpeg` on the PATH) to pipe raw 30fps RGB frames into FFmpeg (`libx264`, `yuv420p`, `crf 18`, AAC 192k audio). The video runs 0.5 seconds past the voiceover, with silence padded on the end:

```bash
python3 scripts/render_pixel_editorial.py \
  --audio voiceover.wav \
  --sprite Hi-bit-pixel-art-anime-character-sprite4.png \
  --character deep \
  --manifest references/cast_manifest.json \
  --scenes scenes.json \
  --aspect 16:9 \
  --qa-dir qa_frames/ \
  --output output.mp4
```

6. **Visual QA Before Delivery**: `--qa-dir` saves keyframes at 25% and 75% of the runtime plus the middle of the wipe. Inspect them to verify:
   - No clipped or misaligned mouth/eye pixels on the portrait
   - Clean slanted clipping on diagonal chapter wipes (no bleeding stripes)
   - Subtitle lines stay within 2 lines inside the dialogue box with zero overlap against the portrait frame

## Gotchas

- Never downscale or upscale pixel-art sprites with bilinear/bicubic filtering; always use `NEAREST` resampling.
- When drawing diagonal striped chapter wipes, render the stripes onto an intermediate RGBA layer and composite through a slanted polygon alpha mask so stripes never spill past the diagonal edge.
- The script converts every audio input (MP3, stereo or 24-bit WAV) to 24kHz mono 16-bit WAV before RMS mouth analysis, so lip-sync stays deterministic. The original file is still used for the soundtrack.
- Fonts: the script looks for Space Grotesk, Inter and Roboto Mono or JetBrains Mono in the usual Linux and macOS font folders, then falls back to Arial, Menlo or DejaVu. Install Space Grotesk or Inter for the intended look.
- Captions longer than 2 lines in the dialogue box are cut off, not shrunk. Split long sentences into more caption entries.
- `Hi-bit-pixel-art-anime-character-sprite3.png` is in `Deep pixel art` but has no manifest entry yet, so it cannot be rendered until it is rigged.
- If a new character sprite is added to `Deep pixel art`, generate a coordinate grid over its head first and add its exact `portrait_box`, `mouth`, `eyes`, and `skin_hex` entry to `references/cast_manifest.json` before rendering.
