---
name: video-description
description: Use when writing or rewriting a YouTube video or Short description. Transcript in, fact-checked, AI-search-ready description out.
---

# Video description

A description is source text that Google and AI answer engines read, next to the transcript. Write it from what the video says, not from what we wish it said.

## What the evidence supports

- YouTube's own guide: descriptions tell viewers and the algorithm what the video is about. Limit 5,000 characters. Unique per video. Put the 1 to 2 main words in title and description. The first lines show before "more", so they must describe the video.
- Peec AI (reported by Search Engine Land): about 60 videos, 15 got new descriptions and manual timestamps on 19 Oct. Their AI retrievals rose 359% (AI Overviews 293%, AI Mode 129%) against 17% for untouched videos. The study could not separate the description from the timestamps or other changes, and the sample is small. Treat it as a reason to test, not a promised lift.
- Peec's 30M-source study: AI answers pull from the description and the auto transcript. Fix the auto captions before publishing; they are citable text.
- Hashtags: YouTube shows up to 3 above the title and ignores all of them past 60. Chapters need 00:00 first, 3 or more, ascending, 10s apart, long videos only.
- The viral short that prompted this (Edward Sturm and Gary Vaynerchuk, `jdzkmwR-H3I`) is a promotion for a podcast. Its recipe is the transcript to a model to a description. Keep that, add the checks below.

## Procedure

1. Get the transcript from the finished cut, not the draft. Existing tools: Descript, or `faster-whisper` (see `audio-transcription`). Correct names, numbers and product terms.
2. Pick the one main phrase a viewer would type. Same phrase in title and first sentence.
3. Draft in this order:
   1. Two sentences: what the video shows and who it is for. Plain words, main phrase once.
   2. Key points as bullets, each a claim the transcript makes. No bullet without a line in the transcript behind it.
   3. Chapters, long videos only, taken from real timestamps.
   4. Links: one primary link first (our page, with a UTM so the visit is attributable), then channel and company lines. One site per brand; no invented URLs.
   5. Up to 3 hashtags, last line.
4. Voice: as Deep per `deep-email-voice` or `deep-social-voice`, or the brand's. Run `humanizer` last. No em dashes, no emoji, no buzzwords.
5. Fact check: every number, name and claim traces to the transcript or a cited source. Anything else comes out. Say "from general knowledge" if it must stay.
6. `python3 scripts/lint.py desc.txt` (add `--short` for Shorts). Fix every FAIL.
7. Stage, do not publish. Hand Deep the text and the video ID. Description edits are made in YouTube Studio by a person.

## Retrofit an existing channel

1. Get the list with view counts and description length in one pass: `yt-dlp --flat-playlist --playlist-end 30 --print '%(id)s|%(view_count)s|%(title)s' <channel-or-playlist-url>`.
2. Read each description separately with `yt-dlp --skip-download --playlist-end 30 --print '%(id)s|%(description)s' <url>`. Step 1 must stay `--flat-playlist`: only the flat extractor carries description text, and it comes back as plain output, so write it to a file rather than passing it through a line-splitting pipe, which truncates multi-line descriptions.
3. Rewrite the shortest descriptions on the highest-view videos first, then record the pre-edit view count from search for the measurement table.

## Shorts

One screen of text: 2 sentences, 3 bullets, the link, 3 hashtags. No chapters. Add a pinned comment only if the link matters.

## Measure

Record before the edit: AI retrievals or citations if a tracker exists (Ahrefs Brand Radar, Peec), plus views from search in YouTube Analytics. Edit 5 to 10 videos, leave 5 to 10 matched untouched, compare after 14 days, and change timestamps and descriptions in separate batches so the cause is known. No result is claimed without that table.

## Reuse

Same description feeds the page transcript on our site (`seo-toolkit`, `span-answer-page`) and the LinkedIn cut (`deep-social-voice`).
