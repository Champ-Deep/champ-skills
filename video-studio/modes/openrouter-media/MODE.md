<!-- Mode of video-studio. Lifted from Champ-Studio engine/champstudio/providers/openrouter.py, main.py (lip sync) and docs/consolidation/phase-0-findings.md. Relative paths resolve from modes/openrouter-media/. -->

# OpenRouter media

One OpenRouter key covers images, video jobs, speech, lip sync, transcription and music. These payload shapes follow the API reference as of 30 Sep 2026. **Champ Studio never completed a live run of any of them** (its stored key returned 401), so treat the first real call of each kind as a test: one cheap call, read the response body, then build on it. Check the current reference at openrouter.ai/docs if a call returns 400.

Base: `https://openrouter.ai/api/v1`. Headers: `Authorization: Bearer $OPENROUTER_API_KEY`, `Content-Type: application/json`. Keys live in the environment or a local `.env`, never in a skill, a commit or chat.

Run `media-cost-guard` before any call below except the model lists.

## Model lists (free)

- `GET /images/models`
- `GET /videos/models` (includes `pricing_skus`, useful for live prices)
- `GET /models?output_modalities=speech`

## Images (synchronous, base64 out)

`POST /images`

```json
{"model": "google/gemini-3.1-flash-lite-image", "prompt": "...", "aspect_ratio": "16:9",
 "input_references": [{"type": "image_url", "image_url": {"url": "https://... or data:image/png;base64,..."}}]}
```

Up to 16 `input_references`. Character sheets and product shots go here, on the still, to keep a character or product consistent.

## Video (async job, then poll)

`POST /videos`

```json
{"model": "google/veo-3.1-lite", "prompt": "...", "duration": 6, "aspect_ratio": "9:16",
 "resolution": "720p", "generate_audio": false, "seed": 7,
 "frame_images": [
   {"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}, "frame_type": "first_frame"},
   {"type": "image_url", "image_url": {"url": "..."}, "frame_type": "last_frame"}
 ]}
```

Returns `{"id": "..."}`. Poll `GET /videos/{id}` every 5 to 10 seconds. `status` is pending, in_progress, completed or failed. On completed, the file is `unsigned_urls[0]`, or `GET /videos/{id}/content?index=0`; `usage.cost` is the real cost. On failed, read `error.message`. Download the file at once; links can expire.

What the API does with the inputs:

- When `frame_images` and `input_references` are both sent, `frame_images` wins and the call is treated as image to video. So put character consistency on the still (image references), approve the still, and send only that approved frame to the video call.
- `previous_job_id` continues a finished clip on models that support it.
- Seedance 2.0 Mini can return its last frame, which makes a clean first frame for the next clip.
- Kling v3 is 720p only. For cheap 480p drafts use Wan 3.0, Seedance or Grok Imagine.
- Old shapes that fail: a bare URL string in `frame_images` or `input_references`, or `{"url", "frame_type"}` without the `image_url` wrapper.

## Lip sync (talking head from a portrait and a voice track)

Same `POST /videos` with the avatar model. The prompt is optional.

```json
{"model": "heygen/avatar-iv", "aspect_ratio": "9:16", "resolution": "720p",
 "input_references": [
   {"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}},
   {"type": "audio_url", "audio_url": {"url": "data:audio/mpeg;base64,..."}}
 ]}
```

Billed per second of the audio on the OpenRouter key; no HeyGen account needed. Estimate from the audio length (ffprobe) before submitting. Provider-specific options pass through as `"provider": {"options": {"heygen": {...}}}`.

Use a real person's face only with that person's consent.

## Speech (synchronous, audio bytes out)

`POST /audio/speech`

```json
{"model": "google/gemini-3.8-flash-tts", "input": "script text", "voice": "Kore",
 "response_format": "mp3", "speed": 1.0}
```

The body of the response is the audio. Some models (Gemini TTS) only return raw PCM: if the call fails with a 400 that mentions pcm, send it again with `"response_format": "pcm"` and wrap the bytes as WAV (16-bit mono, 24 kHz unless the content-type says otherwise). Write the script with `vinh-copywriting` and pick the voice with `voiceover-design`.

## Transcription with word timings

`POST /audio/transcriptions`

```json
{"model": "openai/whisper-large-v3",
 "input_audio": {"data": "<base64 audio>", "format": "mp3"},
 "response_format": "verbose_json",
 "timestamp_granularities": ["word", "segment"],
 "language": "en", "keyterms": ["LakeB2B", "Champions"]}
```

Returns `text`, `words[{word, start, end}]`, `segments`, `duration`, and `usage.cost`. Drop entries whose `type` is not word. `keyterms` helps brand names come out right. For long or local work, `audio-transcription` covers running Whisper locally.

## Music (chat completions with audio out, streamed)

`POST /chat/completions`

```json
{"model": "google/lyria-3-clip-preview", "modalities": ["text", "audio"],
 "audio": {"format": "mp3"}, "stream": true, "usage": {"include": true},
 "messages": [{"role": "user", "content": "30 second corporate upbeat bed, no vocals, 110 bpm"}]}
```

Read the server-sent events until `data: [DONE]`. The audio is base64 in `choices[].delta.audio.data`; if every chunk's length is a multiple of 4, decode each chunk and join the bytes, otherwise join the strings and decode once. The last events carry `usage.cost`. One call gives one 30 second clip; loop or crossfade two for longer videos.

## Structured text (plans, template fill, patches)

`POST /chat/completions` with `"response_format": {"type": "json_schema", "json_schema": {"name": "...", "strict": true, "schema": {...}}}`. Validate the reply against the schema yourself before you use it, and retry once with the validation errors in the prompt if it fails.

## Errors

- 401: the key is wrong or revoked. Stop and tell the person; do not try other keys.
- 402: out of credit or past the key's spend limit. Stop.
- 400: read the body. Usually a payload shape or a parameter the model does not support (resolution, duration, audio).
- 429 or 5xx: wait and retry the same request once. For video, retry the poll, never the submit.
