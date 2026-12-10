<!-- Mode of video-studio. Lifted from Champ-Studio engine/champstudio/roles.py, costs.py and director.py (estimate). Relative paths resolve from modes/media-cost-guard/. -->

# Media cost guard

Every paid generation goes through three steps: pick the cheapest model that does the job, estimate the run, and stop at the budget cap. The person sees the estimate and says yes before the first paid call.

## 1. One cheap model per job, with a fallback

Starting points from the OpenRouter catalog on 30 Oct 2026. Check the live catalog (`GET https://openrouter.ai/api/v1/videos/models`, `/images/models`, `/models?output_modalities=speech`) before you call, because ids and prices change month to month. Try the fallback only when the primary fails.

| Job | Primary | Fallback | Notes |
|---|---|---|---|
| Scripts, scene plans, template fill, chat edits | anthropic/claude-haiku-5.5 | openai/gpt-6-luna | Strict JSON output |
| Bulk text: tagging, filler-word checks, caption cleanup | deepseek/deepseek-v4.1-flash | inception/mercury-2.5 | |
| Understanding images and footage | xiaomi/mimo-v2.6-flash | qwen/qwen3.8-omni-flash | |
| Scene stills, first frames | google/gemini-3.1-flash-lite-image | bytedance-seed/seedream-5-0-flash | |
| Draft clips | google/veo-3.1-lite | x-ai/grok-imagine-video-1.5-lite | 720p, audio off |
| Final clips | google/veo-3.1-fast | kwaivgi/kling-v3.0-std | 1080p. Kling v3 is 720p only |
| Long clips up to 30 s | alibaba/wan-3.0 | bytedance/seedance-2.5 | Wan also does 480p drafts |
| Talking-head presenter | heygen/avatar-iv | none | Portrait plus voice track |
| Voiceover | google/gemini-3.8-flash-tts | none | Default voice Kore |
| Transcription with word timings | openai/whisper-large-v3 | elevenlabs/scribe-v2 | |
| Music bed | google/lyria-3-clip-preview | none | 30 s clips |

Draft first. Make every clip at draft quality, get the person's sign-off on the cut, then remake only the clips that ship at final quality.

## 2. Estimate before spending

Snapshot prices (USD):

| Item | Price |
|---|---|
| veo-3.1-lite | 0.03 per second at 720p, 0.05 at 1080p, plus 0.02 per second with audio |
| veo-3.1-fast | 0.08 per second at 720p, 0.10 at 1080p, 0.25 at 4K |
| veo-3.1 | 0.20 per second at 720p or 1080p, 0.40 at 4K |
| grok-imagine-video-1.5-lite | 0.02 at 480p, 0.03 at 720p, 0.14 at 1080p, per second |
| kling-v3.0-std | 0.084 per second at 720p, plus 0.042 with audio |
| wan-3.0 | 0.05 at 480p, 0.10 at 720p, 0.20 at 1080p, per second |
| heygen/avatar-iv | 0.05 per second |
| An image | about 0.03 (not in the public catalog, so a guess) |
| Speech | about 0.015 per 1,000 characters |
| Transcription | about 0.006 per minute |
| Music | about 0.04 per 30 s clip |
| Planner LLM (Haiku 5.5) | 0.10 in, 0.50 out per million tokens |
| A model not in the table | assume 0.15 per second of video |

`scripts/estimate.py` turns a `brief-to-video` plan into a per-scene estimate, adds what the ledger says is already spent, and exits with code 2 when the total would cross the cap:

```bash
python3 scripts/estimate.py plan.json --quality draft --budget-usd 15 --ledger ledger.jsonl
python3 scripts/estimate.py --record --ledger ledger.jsonl --kind video --model google/veo-3.1-lite --usd 0.24
```

Per scene it counts: speech for the voiceover characters, transcription for the scene length, one still for ai_video and ai_image scenes, the clip seconds for ai_video, the avatar seconds for avatar scenes, and one music clip when the mood is not "none". Standard library only. Tested on a four-scene plan: draft 0.445 USD, a 0.50 cap with 0.12 already spent exits 2.

Show the person: the total, the most expensive scenes, and what switching one scene to ai_image or text_card would save.

## 3. Caps and the ledger

- A cap per project (for example 15 USD) and per month (for example 50 USD). 0 or missing means no cap.
- Check the cap before every paid call, not once per run.
- After each call, record the actual cost when the provider reports one (OpenRouter returns `usage.cost` on finished video jobs and transcriptions, and the `x-generation-id` header on speech), and the estimate otherwise, marked as an estimate.
- For a team key, set a hard spend limit on the key itself at openrouter.ai as well. The cap here is a second line, not the only one.

## Never

- Retry a paid call just because it is slow. Video jobs take minutes; poll the job, do not submit it again.
- Change the quality, model or number of clips after the person approved an estimate without showing the new number.
