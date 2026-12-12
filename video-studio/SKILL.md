---
name: video-studio
description: >-
  Use when an agent makes a B2B video end to end: brief to script and scene plan, storyboard stills, voiceover, AI clips, captions and render, or a templated ad, explainer, event or hiring video. Also covers the cost estimate before any paid call, the cheap model for each job, OpenRouter image, video, speech, lip sync and transcription payloads, silence and filler cuts with caption retiming, music ducking, reframe to vertical, and exporting a cut as EDL or Premiere XML. Lifted from the archived Champ Studio app (Dec 2026).
version: 1.0.0
author: Deep / Claude
license: proprietary
---

# Video studio

The working parts of the Champ Studio app, rewritten as agent instructions. The app is archived; agents now make the video. Pick the mode from the ask, read only that mode's file, and run it.

| Mode | Use when | Read |
|---|---|---|
| **brief-to-video** | A brief (product, audience, offer, length, aspect) has to become a finished video: plan, storyboard, voiceover, clips, captions, render. Also chat edits to a plan ("make the hook punchier") that remake only the scenes that changed | `modes/brief-to-video/MODE.md` |
| **b2b-video-templates** | The ask matches a known B2B format: problem to solution ad, stat reel, webinar promo, we are hiring, testimonial, lower third, end card. Pick a template, fill its slots, render | `modes/b2b-video-templates/MODE.md` |
| **media-cost-guard** | Before any paid generation: which cheap model does which job, what the run will cost, and the budget cap that stops it | `modes/media-cost-guard/MODE.md` |
| **openrouter-media** | Calling OpenRouter for images, video jobs, text to speech, lip sync (heygen/avatar-iv), transcription with word timings, or music | `modes/openrouter-media/MODE.md` |
| **ai-edit-ops** | Raw footage needs pauses and filler words cut (with captions re-timed), music ducked under speech, a 16:9 shot reframed to 9:16, shot changes found, or speech cleaned up | `modes/ai-edit-ops/MODE.md` |
| **edit-interchange** | An agent cut has to go to a human editor in Premiere, Resolve or Final Cut as an EDL, Premiere XML or OTIO file | `modes/edit-interchange/MODE.md` |

## Rules for every mode

1. Spend nothing before the person has seen the estimate from `media-cost-guard` and said yes. Plans, storyboard prompts and edits on local files cost nothing; image, video, speech, music and transcription calls cost money.
2. No text, letters, logos or real people's likeness inside generated images or clips. Generators garble text. Words go on as overlays and logos are composited later.
3. Never invent statistics. Use numbers from the brief, or leave the slot for the person to fill.
4. Brand colours, fonts, logo and tone come from the matching brand-guideline skill (`design/brand-guidelines/`), never from your own taste. Put the light logo on brand-colour cards and the primary logo elsewhere.
5. Voiceover scripts follow `vinh-copywriting`. Voice casting follows `voiceover-design`.
6. Deep's talking-face videos follow `editorial-video-house-style`. Long recordings cut into social clips follow `video-clip-editing`.
7. Model names and prices drift. Treat every model id and price in this skill as a starting point dated 30 Oct 2026, and check the live OpenRouter catalog before you quote or call.
8. No em dashes or en dashes in anything the viewer or Deep reads.

## Source

Each mode names the file it was lifted from in the private repo `Champ-Deep/Champ-Studio`, branch `feat/studio-roadmap` (commit 31b81fc). Read that file when you need the full working code; the mode carries everything an agent needs to do the job without it.
