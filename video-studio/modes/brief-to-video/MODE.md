<!-- Mode of video-studio. Lifted from Champ-Studio engine/champstudio/director.py. Relative paths resolve from modes/brief-to-video/. -->

# Brief to video

A brief becomes a finished video in five stages. Stop after each stage that costs money so the person can approve before the next spend.

| Stage | What happens | Costs money |
|---|---|---|
| 1. Plan | The planner model writes title, logline, music mood, CTA and a scene list as strict JSON | Pennies (one cheap LLM call) |
| 2. Storyboard | One still per scene. The person approves or asks for new stills before any video is paid for | Yes, one image per scene |
| 3. Produce | Voiceover per scene, the clip for each scene, a music bed, word timings for captions | Yes, the bulk of the spend |
| 4. Assemble | One timeline per aspect ratio from the same plan | No |
| 5. Render | One MP4 per aspect ratio | No (local ffmpeg, Remotion or HyperFrames) |

Run `media-cost-guard` after stage 1 and show the estimate before stage 2.

## Inputs to collect

- **Brief:** product, audience, offer, the facts and numbers allowed on screen, tone.
- **Length** in seconds and **aspect ratios** (16:9, 9:16, 1:1, 4:5).
- **Production budget:** lean, balanced or premium (see below). Default balanced.
- **Brand:** which Champions Group brand, so the brand-guideline skill supplies colours, fonts, logo and CTA.
- **Presenter:** only if a portrait and a voice are available. Otherwise no avatar scenes.

## Stage 1: the plan

Ask the planner model for JSON that matches this shape, and validate it before you use it:

```json
{
  "title": "string, max 80",
  "logline": "string, max 240",
  "music_mood": "corporate-upbeat | calm-tech | inspiring | energetic | chill | dramatic | none",
  "cta": "string, max 60",
  "scenes": [
    {
      "purpose": "hook | problem | solution | feature | proof | stat | story | intro | cta | outro",
      "voiceover": "string, max 400",
      "on_screen_text": "string, max 60, 7 words or fewer, may be empty",
      "visual": "string, max 600, an image or video prompt",
      "camera": "string, max 120, one short move",
      "visual_type": "ai_video | ai_image | avatar | text_card | upload",
      "duration_s": "number, 1.5 to 15",
      "transition": "cut | crossfade | dip-black | wipe-left | slide-left | slide-up | zoom"
    }
  ]
}
```

1 to 20 scenes. Give the planner these rules as its system prompt:

- Hook in the first scene, 2.5 seconds of voiceover or less: a pain point, a bold stat from the brief, or a question for the audience.
- Voiceover runs at about 130 words a minute. Each scene's duration is words / 2.2 + 0.4 seconds. The whole script is about target seconds x 2.2 words (a 30 second ad has 60 to 65 words). Total length lands within 15% of the target.
- On-screen text is 7 words or fewer and never repeats the whole voiceover line.
- The visual prompt names subject, setting, composition, lighting, lens, mood and colour grade, leaning on the brand colours. No text, logos, UI copy or real people's likeness.
- Camera is one short move: slow push-in, orbit left, static.
- Text cards suit stats and CTAs. Avatar only when a presenter exists.
- The last scene is the CTA in the brand's words.
- Use numbers from the brief only. Never invent statistics.
- Transition: cut for energy, crossfade for calm, others sparingly.

### Production budget rules

| Budget | Rule for visual_type |
|---|---|
| lean | ai_image (still with motion) or text_card for every scene. No ai_video |
| balanced | ai_video for the hook and at most two other key scenes; ai_image or text_card elsewhere |
| premium | ai_video for every scene except stat and CTA scenes, which may be text_card |

After the plan comes back: re-number scene ids, check the total duration against the target, and trim on-screen text that runs past 7 words.

## Stage 2: storyboard

One still per scene with the cheap image model from `media-cost-guard`. Append a short style suffix built from the brand (palette words, mood) to every prompt so the stills match. For a recurring character, pass the character sheet as image references on the still, not on the clip (see `openrouter-media`: the video call carries only the approved first frame).

Show the stills as a grid with scene number, purpose and on-screen text. Regenerate only the scenes the person rejects.

## Stage 3: produce

Per scene, by visual_type:

- **ai_video:** image to video from the approved still as first frame. Draft quality first (720p, no audio), final quality only for the version that ships.
- **ai_image:** the still with a slow Ken Burns move (scale 1.0 to 1.08 over the scene).
- **avatar:** portrait plus that scene's voiceover track through the lip sync model.
- **text_card:** brand-colour background, the on-screen text large, the light logo.
- **upload:** the person's own footage.

Voiceover per scene through the speech model, so a changed line remakes one file. Transcribe each voiceover with word timestamps for captions. One music bed for the whole video from the mood, ducked under speech (see `ai-edit-ops`).

## Stage 4 and 5: assemble and render

One timeline per aspect ratio from the same plan. Safe areas differ: keep captions in the lower 80 to 90% band on 16:9 and a little higher on 9:16 so platform UI does not cover them. Render with whatever the house uses (Remotion, HyperFrames or an ffmpeg overlay pass). One MP4 per ratio.

## Chat edits that remake only what changed

When the person asks for a change in words, do not regenerate the video. Ask the planner for JSON Patch operations on the plan:

```json
{"summary": "one sentence", "ops": [{"op": "replace", "path": "/scenes/0/voiceover", "value": "..."}]}
```

- Allowed top-level paths: /title, /logline, /music_mood, /cta, /scenes. Scene indices are 0-based; /scenes/- appends.
- New scenes need every scene field.
- The same writing rules apply (7-word on-screen text, no text in visuals).

Apply the ops, validate the plan against the shape above, then mark scenes dirty:

- a change to `visual`, `visual_type` or `camera` remakes that scene's still and clip
- a change to `voiceover` remakes that scene's voice file and captions
- adding, removing or reordering scenes re-assembles the timeline

Everything else is reused. Show the new estimate for the dirty scenes before you spend.

## Hand-off

Give the person: the MP4 per ratio, the plan JSON (so the next edit starts from it), and the total spend from the ledger in `media-cost-guard`.
