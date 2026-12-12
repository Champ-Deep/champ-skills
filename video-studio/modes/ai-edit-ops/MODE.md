<!-- Mode of video-studio. Lifted from Champ-Studio engine/champstudio/ai_edit.py, timeline_ops.py and render/media.py. Relative paths resolve from modes/ai-edit-ops/. -->

# AI edit operations

The editing moves that save the most time on raw footage, done with ffmpeg so they run anywhere. For cutting a long recording into vertical social clips, use `video-clip-editing`; for Deep's talking-face style, `editorial-video-house-style`. This mode supplies the operations those skills lean on.

Every command below was run on test media in Dec 2026 with ffmpeg on Linux. Reframe with face tracking needs OpenCV and was not run.

## Cut pauses and filler words, captions re-timed

`scripts/silence_cut.py` finds pauses with ffmpeg `silencedetect`, adds filler words from a word-timed transcript, cuts them all in one ffmpeg pass, and moves every remaining word's timing to match the new cut, so captions stay in sync.

```bash
python3 scripts/silence_cut.py talk.mp4 talk-cut.mp4 --words words.json --fillers --srt talk-cut.srt
```

- Defaults: a pause is quieter than -35 dB for 0.45 s or more; 0.12 s of the pause is kept on each side so speech does not sound clipped. Raise `--noise-db` toward -30 for noisy rooms.
- `words.json` is the verbose_json transcript (`openrouter-media`, or local Whisper from `audio-transcription`).
- Clear fillers are cut: um, uh, uhm, umm, erm, er, ah, hmm, mm, mhm, each with 30 ms either side.
- Ambiguous fillers (like, so, basically, actually, literally, right, okay, you know, I mean) are counted, not cut. Send each with five words of context either side to the bulk text model and cut only the ones it marks as filler; then pass the extra ranges in by editing words.json or re-running.
- Outputs the cut file, `<name>.words.json` with re-timed words, an SRT if asked, and a JSON report (pauses cut, fillers cut, seconds before and after, kept ranges).
- Tested: a 6.0 s clip with two pauses and one "um" came out 4.16 s, with the six remaining words re-timed correctly.

Show the person the before and after length and play the first cut point before you hand over a long edit.

## Duck music under speech

Simple and good enough for most edits: let the voice push the music down.

```bash
ffmpeg -i music.wav -i voice.mp4 -filter_complex \
 "[1:a]asplit=2[vo][sc];[0:a][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];[duck][vo]amix=inputs=2:duration=longest:normalize=0[out]" \
 -map "[out]" mix.wav
```

When the timeline is built in a renderer with volume keyframes, use Champ Studio's rule instead: find every speech range, merge ranges closer than two ramps apart, then on the music clip set volume keyframes that ramp down by about 10 dB (gain 10^(-10/20), about 0.32) over 8 frames before each range and back up over 8 frames after it. Template specs use about 9 dB with music at 0.3 volume.

## Find shot changes

```bash
ffmpeg -nostdin -i in.mp4 -an -vf "scale=320:-2,select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -oE 'pts_time:[0-9.]+'
```

Each `pts_time` is a cut in seconds. Lower the threshold (0.2) for soft cuts, raise it (0.4) when camera moves trigger false cuts. Split clips at these times before re-ordering or reframing.

## Clean up speech

```bash
ffmpeg -nostdin -y -i in.mp4 -vn -af "highpass=f=80,lowpass=f=12000,afftdn=nf=-25:tn=1,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 -ac 2 clean.wav
```

Removes rumble and hiss, evens out the level and lands at -16 LUFS, the usual target for social video. Listen to ten seconds before and after; heavy noise reduction can make a voice sound underwater, so raise `nf` toward -20 if it does.

## Reframe 16:9 to 9:16

Static centre crop, fine when the subject stays put:

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih:(iw-ih*9/16)*0.5:0,scale=1080:1920" -c:a copy vertical.mp4
```

Change the 0.5 to move the crop window (0 is the left edge, 1 the right).

Following a moving speaker (needs OpenCV): sample the frame every 0.33 s, detect the largest face, and record its centre x as a fraction of the width. Smooth the track before using it: keep the current position until the face moves more than 0.04 of the width (dead zone), then move 35% of the way toward it each sample. Turn the smoothed points into crop x keyframes, keeping a new keyframe only when it differs by more than 0.002. Without smoothing the crop jitters on every head turn.

## Rough cut from raw footage

1. Transcribe every source with word timings.
2. Split each transcript into sentences at pauses longer than 0.6 s, capped at 14 s each.
3. Give the planner model the numbered sentences and the brief ("45 s customer testimonial, open on the strongest quote"), and ask for an ordered list of sentence numbers that fits the target length.
4. Cut those ranges, then run the pause cut above on the result.

## B-roll beats

Give the planner the transcript and ask for up to 12 beats, each `{start_s, end_s, prompt}`, where a cutaway would help. The prompt follows the `brief-to-video` visual rules (no text, no logos, no real faces). Generate stills or clips only after the person approves the beats and the estimate from `media-cost-guard`.
