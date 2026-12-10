---
name: scroll-comic
description: "Use when asked for a scroll comic, a comic people read by scrolling, a pixel art brand story page, or the LakeB2B Holding Back format for another brand or episode. Three panels, typed captions, optional voices and ambient music, one self-contained HTML file on Cloudflare Pages."
license: MIT
metadata:
  version: 0.1.0
  author: Champ
  hermes:
    tags: [comic, scroll, pixel-art, brand-story, react, higgsfield, elevenlabs, cloudflare]
    related_skills: [vinh-copywriting, no-ai-slop, voiceover-design, visual-verify, responsive-viewport-qa]
---

# Scroll comic

A short brand story told as a comic you read by scrolling. One camera moves through three panels: the first opens like a page and pulls back, close-up insets slide in from the sides, captions type themselves, a portrait inset grows into the second panel, and the camera finally falls into a red dot in the third panel that floods the screen and becomes the call to action.

The first episode was LakeB2B "Holding Back" (Dec 2026): Max Mailer, a cocky envelope, wants to email 800 million contacts tonight; Lina from data finds the few hundred who are buying. Champ liked how it came out and asked for it as a skill. Treat that episode as the house example.

What you ship:

1. One self-contained `index.html` (art, fonts link, voices and music inlined), deployed on Cloudflare Pages.
2. Scroll-through recordings for social: phone 1080x1920 and desktop 1440x900, about 55 seconds each.
3. The source folder as a zip.

## When to use

- "Make a scroll comic", "do the Holding Back thing for SPAN / Ampliz / 100X", "turn this story into a comic page".
- A brand needs a playful explainer that works as a link and as a vertical video.

Not for: long tutorials (the format holds six captions), case studies with numbers (use showcase-page), or anything that needs real people's faces.

## Step 1. Story and captions

The structure is fixed, so write to it:

| Beat | Panel | Caption | Job |
|---|---|---|---|
| 0 | I, wide | Narrator | Who and the bad plan, with one hard number |
| 1 | I, wide | Narrator | The person who knows better |
| 2 | II, portrait | Character A line | The bad plan said with confidence |
| 3 | II, portrait | Character B line | The comeback, the laugh |
| 4 | III, wide | Narrator | What the product actually does, plainly |
| 5 | III, wide | Narrator | The red dot: the one result that matters |
| outro | red screen | Big line | The promise, five or six words |

- Draft with the vinh-copywriting skill, then run the no-ai-slop gate. Zero em dashes or en dashes.
- Captions run 8 to 20 words. Beat 0 and beat 4 can be longer; beats 2 and 3 should be short enough to say in three seconds.
- The joke lives in beats 2 and 3. The product claim lives in beat 4 and must be true for the brand. Check claims against the brand's own site or guidelines skill (for example lakeb2b-brand-guidelines).
- Name the character's lines as `Max: "..."` so the voice and the reader both know who speaks.

## Step 2. Art

Six images. The camera code needs these exact shapes:

| Key | File | Size | What it shows |
|---|---|---|---|
| walk | panel-walk.webp | 1536x1024 | Panel I: both characters in their world |
| face | panel-face.webp | 1024x1536 | Panel II: character A close-up, face in the upper third |
| steps | panel-steps.webp | 1536x1024 | Panel III: the calm after, with the red dot in it |
| hand | inset-hand.webp | about 1:1 | Close-up of character B |
| boot | inset-boot.webp | about 1:1 | Close-up of character A, a second expression |
| moon | moon.webp | square, transparent | Optional layer that rises behind panel III. A fully transparent image switches it off. |

Make them in Higgsfield (Champ asked for Higgsfield art on this format; confirm the credit spend with him first, about 2 credits an image on nano_banana_2_1 at 2k):

- Style that won: "hi-bit" pixel art, detailed 16-bit anime portraits with a limited palette, crisp pixels, no blur, no text. Isometric office dioramas and cozy life-sim scenes work for the wide panels. Champ said no to the neon cyberpunk rooftop look and to flat vector characters.
- Keep both characters consistent: generate the close-ups first, then pass them as references for the wide panels.
- Put the brand colours into the prompt (LakeB2B: navy #011a6b, gold #ffb703, red #e8033a, paper #f3efe6).
- Generate wide panels at 3:2 or 16:9 and crop to 1536x1024 so the action sits in the middle. Generate the face at 2:3.
- Draw the red dot yourself in panel III with Pillow: a small solid circle in the brand red on the thing that matters (in Holding Back it sits on Lina's laptop screen). Note its centre and radius as fractions of the image.
- Convert to webp (quality 85). `image-rendering: pixelated` keeps the pixels sharp when the camera zooms.

Then set the focal points at the top of `inkwell-scroll-comic.tsx`:

```ts
const WALK = { w: 1536, h: 1024, fx: 0.5, fy: 0.45 }   // where the camera looks in panel I
const FACE = { w: 1024, h: 1536, fx: 0.45, fy: 0.28 }  // the face, upper third
const STEPS = { w: 1536, h: 1024, fx: 0.5, fy: 0.55 }  // panel III resting point
const DISC = { x: 0.5717, y: 0.6, r: 0.016 }           // the red dot: centre x, y and radius, as image fractions
```

The DISC values must match the dot you drew to within a pixel or two, because a vector circle is laid exactly over it before it floods the screen. Change the brand colours (PAPER, INK, OCHRE, RED, CREAM) and fonts (Press Start 2P title, Montserrat captions) in the same file if the brand differs.

## Step 3. Build

The `template/` folder is a Vite + React 19 + TypeScript + Tailwind v4 project in the shadcn layout (`components.json`, `src/components/ui`, `src/lib/utils.ts`).

```bash
cp -R template my-comic && cd my-comic
# put the six images in src/assets/comic and the sound in src/assets/audio
# edit src/demo.tsx: name, captions, outro, tagline, cta, labels
npm install
npm run dev      # look at it
npm run build    # one self-contained dist/index.html
```

- `vite-plugin-singlefile` with `assetsInlineLimit: 100_000_000` inlines every image and sound, so `dist/index.html` works on its own (about 1.3 MB silent, 1.9 MB with sound).
- `labels` are the accessible descriptions of the three panels. Write them plainly.
- Keep the fonts preload in `index.html`. Without it the title clips on phones because it is sized before the pixel font arrives. The component also re-lays out on `document.fonts` loadingdone.
- Props: `height`, `name`, `captions` (six), `outro`, `tagline`, `cta`, `images`, `audio`, `labels`, `assets` (a base URL instead of imports), `className`.

## Step 4. Voices and ambient music (optional, recommended)

Each caption speaks as it starts to type, over a quiet loop. Sound stays off until the reader taps "Sound on", because phones block autoplay.

ElevenLabs (Champ asked for ElevenLabs voices on this format):

- `creative_generate_speech`, model `eleven_v4`, one take per line (`generations_count` 1), audio tags for delivery such as `[smug]` or `[deadpan]`. Put all lines on one flow so they stay together.
- Casting from Holding Back: narrator Jason (FmtiHEcHpocK7YiZwa46), Max Edward "loud, confident and cocky" (zYcjlYFOd3taleS0gkk3), Lina Dawn "straightforward and relatable" (0IdiDzv8s1u4MJX5rxvj). Pick voices with `creative_list_voices` for a new cast; never invent an id.
- Speak only the words after the name: for `Max: "Spam is a feeling."` generate "Spam is a feeling."
- Music: `creative_generate_in_flow` with node type music, model `eleven_music_v2_5`, a 60 second calm lo-fi or chiptune instrumental. Check it has no vocals (faster-whisper on it should find no speech).
- Cost guide from Holding Back: about 40 credits a voice line, about 450 for the music.

Prepare the files with ffmpeg so the page stays small:

```bash
# voices: one file per caption, named line-0.mp3 to line-5.mp3
ffmpeg -i in.mp3 -af loudnorm=I=-16:TP=-1.5:LRA=11 -ac 1 -b:a 64k line-0.mp3
# music: trim to 60 s with fades, quieter than the voices
ffmpeg -i music.mp3 -t 60 -af "afade=t=in:d=1.5,afade=t=out:st=57:d=3,loudnorm=I=-20:TP=-2" -ac 1 -b:a 80k ambient.mp3
```

Pass them as `audio={{ voices: [l0, l1, l2, l3, l4, l5], music: ambient, musicVolume: 0.22 }}`. Use `null` for a caption with no voice. Drop the `audio` prop for a silent comic and the button disappears.

## Step 5. QA

Run in a sandbox with Playwright and headless Chromium (the Higgsfield sandbox has both; use `NODE_PATH=$(npm root -g)`).

```bash
node scripts/qa-shots.mjs dist/index.html    # 8 screenshots each at 1440x900 and 390x844, plus page errors
node scripts/qa-sound.cjs dist/index.html    # tap Sound on, check music loops and the right voice plays
```

Look at every screenshot yourself before calling it done. Check:

- The title is whole on the phone (the word did not clip).
- Caption 0 does not cover the title on desktop (it sits at 20% down on the right).
- Captions 2 and 3 sit beside the portrait panel on wide screens and inside it on narrow ones.
- The red disc lands exactly on the drawn dot before it floods.
- The outro is readable on the red screen, and the nav turns cream.
- No page errors. `qa-sound` shows the music (loop) plus voice 0 after the tap, and voice 3 at 48% scroll.

Then run the visual-verify skill if it is loaded.

## Step 6. Recordings

```bash
node scripts/record.cjs dist/index.html phone     # 540x960 webm in rec_phone/
node scripts/record.cjs dist/index.html desktop   # 1440x900 webm in rec_desktop/
ffmpeg -i rec_phone/*.webm -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 18 -pix_fmt yuv420p comic_phone.mp4
ffmpeg -i rec_desktop/*.webm -c:v libx264 -crf 18 -pix_fmt yuv420p comic_desktop.mp4
```

Record the phone at 540x960 and upscale. Recording with `deviceScaleFactor` above 1 fills only a quarter of the frame. The recordings are silent; for a voiced cut, lay the voice lines over the video at the moments each caption starts typing, with the ambient loop underneath.

## Step 7. Deploy to Cloudflare Pages

Champ's rule (Dec 10): web pages go on Cloudflare by default, not Higgsfield.

- Zip only `dist/index.html` (plus an `og.jpg` and favicon if you made them) and deploy it as a Pages project, for example `<brand>-<episode>.pages.dev`.
- If you hold a Cloudflare API token: `npx wrangler pages deploy dist --project-name <name>`.
- If you don't, hand the zip to Champ with the dashboard steps: Workers and Pages, Create, Pages, Upload assets, name the project, drop the zip, Deploy. Never ask for a token in chat; a token belongs in repo secrets (`CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`) for a GitHub Action.
- Never share a raw `.html` file as the viewing copy. Drive and Higgsfield uploads show it as text. Share the live link, plus the videos.
- Put the link, videos and source zip in the Shared context Drive folder with an index.md line each.

## Pitfalls seen on the first episode

- The Higgsfield CDN is blocked from some agent containers. Do all media and build work inside the Higgsfield sandbox, and move results out with `media_upload` (a `.zip` goes up as a file).
- Sandbox commands that sleep 90 seconds or more can end in a Bad Gateway. Keep waits under a minute and poll.
- Pillow cannot save RGBA as JPEG; convert to RGB first.
- In a `"type": "module"` project, Node scripts that use `require` must end in `.cjs`.
- A Higgsfield website needs sign-in for some viewers (curl got 401), which is one more reason to use Cloudflare Pages.

## Files

- `template/src/components/ui/inkwell-scroll-comic.tsx`: the component (LakeB2B pixel edition of the Inkwell Scroll Comic, with images, labels, tagline and audio props). Scroll beats live in `ISC_BEATS`.
- `template/src/demo.tsx`: the Holding Back page, the example to copy.
- `template/scripts/`: `qa-shots.mjs`, `qa-sound.cjs`, `record.cjs`.
