<!-- Mode of video-studio. Lifted from Champ-Studio engine/champstudio/assets/templates/, templates.py, graphics.py and brands.py. Relative paths resolve from modes/b2b-video-templates/. -->

# B2B video templates

84 proven B2B formats, each a scene spec with named slots. Pick one, fill the slots, render in the house tool (Remotion, HyperFrames or an ffmpeg overlay pass). Faster and more on-brand than planning from scratch, and the right call whenever the ask names a known format.

- `references/catalog.md`: every template with id, what it is, aspects, scene count and slots. Read this first.
- `references/example-problem-solution-ad.json`: one full video template, to see the spec.
- `references/example-mg-lt-pill.json`: one motion-graphics template (a lower third).

## Pick the template

1. Match the ask to a category in the catalog: social-ads, product-promo, explainers, data-leadership, social-proof, sales-enablement, events, recruitment, company-news, brand-utility, motion-graphics.
2. Inside the category, pick by what the person has. A template with a required `media` slot needs footage or a still; if there is none, generate one (`brief-to-video` stage 2 rules) or choose a template whose media slots are optional.
3. Motion-graphics templates (ids starting `mg-`) are overlays: lower thirds, titles, callouts, stat counters, CTAs, end cards, transitions. They sit on top of other footage rather than standing alone.
4. If nothing fits, use `brief-to-video` instead.

## The spec format (CST 1.0)

Each template is JSON with:

- `slots`: a JSON Schema. `required` lists what must be filled. Each property carries `x-kind`: text, media, voiceover, music, color or list, plus `maxLength` and a description of what goes there.
- `defaults`: sample values for every text slot. Use them only as a guide to tone and length; never ship a default number as a real claim.
- `scenes`: ordered scenes. Each has a `role` (hook, proof, cta, overlay...), a `duration` (`{"mode": "voiceover", "min", "pad"}` follows the voice track; `{"mode": "fixed", "sec"}` is fixed), an optional `vo` slot, and `layers`.
- `layers`: media, shape and text layers drawn bottom to top. Positions are `box: [x, y, w, h]` as fractions of the frame, with `"*"` for landscape and square and `"vertical"` for 9:16. Text uses `{{slot}}` placeholders. `anim_in` and `anim_out` give entrance and exit (slide-up, slide-right, wipe, fade) with seconds; `text_anim` animates by char, word or line; `pin` lets a shape grow with the text it holds.
- `captions`: whether to burn captions and the caption box per aspect.
- `audio`: music slot, music volume (about 0.3) and how far to duck it under speech (about 9 dB).

References inside the spec:

- `{"$slot": "name"}` takes the filled slot value.
- `{"$brand": "styles.title"}` takes a value from the brand kit; extra keys next to it override that style locally.

## Brand kit shape

Fill `$brand` references from the matching brand-guideline skill, mapped into this shape:

```json
{
  "colors": {"primary", "primary_dark", "accent", "background", "surface", "text", "text_muted", "on_primary", "dark"},
  "gradients": {"hero": ["#..", "#.."]},
  "fonts": {"heading": {"family", "weight"}, "body": {"family", "weight"}},
  "logos": {"primary", "light", "dark"},
  "styles": {"title", "subtitle", "lower_third", "button", "captions", "stat"},
  "voice": {"voice": "..."},
  "music_mood": "corporate-upbeat",
  "tone": "...",
  "cta": "..."
}
```

Each style holds font, weight, size (at 1080p), color, and for button, lower third and captions a background colour.

## Fill the slots

- Text slots: write to the `maxLength` and the description. Keep hooks to 7 words or fewer. Voiceover slots follow `vinh-copywriting`.
- Use only facts and numbers the person gave you. Leave a stat slot as a question to the person rather than inventing one.
- Colour slots default to the brand primary or accent, never to a fixed hex. (Champ Studio shipped a bug where every colour field sent the Champions orange and overrode the chosen brand.)
- From a brief: ask the planner model to return JSON that validates against the template's `slots` schema, then check `required` and every `maxLength` before you render.

## Batch personalised videos

For one video per row of a CSV (first name, company, CTA): columns named like slots replace those slots, and any column can be merged into text as `{column}`. Render one file per row and name it from the row. Show the person the first three before rendering the batch, and run `media-cost-guard` first if any slot needs generated media or voice.

## Render

Translate the spec to the house renderer. The spec is renderer-neutral: boxes are fractions, times are seconds, styles are plain values. Render every aspect the person asked for, using the `"vertical"` boxes for 9:16.
