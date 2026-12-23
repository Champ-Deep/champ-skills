# Encoded render checks

Set `V` to the actual encoded MP4 and `W` to this run's scratch folder. Use a fresh output folder or prefix for each cut so old sheets cannot be mistaken for part of the new render.

```bash
V=brag-output/brag.mp4
W=brag-output/work/review
mkdir -p "$W"
ffprobe -v error -show_entries stream=index,codec_type,r_frame_rate,start_time,duration -of compact "$V"
ffmpeg -v error -i "$V" -vf 'fps=2,scale=320:-2,tile=6x5' "$W/render-sheet-%03d.jpg"
```

Open every sheet. Each full sheet holds 30 samples, about 15 seconds at 2 fps. Do not cap the image sequence at one sheet: that skips later scenes on a typical short launch cut. Inspect cuts and the last beat in playback as well, since sampling can miss them.

## Motion triage

```bash
ffmpeg -i "$V" -map 0:v:0 -vf mpdecimate -loglevel debug -f null - 2> "$W/motion.log" &&
awk '/ (keep|drop) pts/{s=($0~/ drop pts/)?"d":"k"; if (!match($0,/pts_time:-?[0-9.]+/)) next; t=substr($0,RSTART+9,RLENGTH-9); if(p2=="k"&&p1=="d"&&s=="k") print "CHECK STUTTER " t1 "s"; p2=p1; p1=s; t1=t}' "$W/motion.log"
```

This flags only an isolated near-duplicate in a keep/drop/keep pattern. Scrub the surrounding frames before calling it a defect: slow easing can look like a duplicate to `mpdecimate`. No flags do not rule out longer freezes or other motion problems. To sanity-check the detector itself, compare a known moving clip to a copy with one replaced frame mid-motion; expect a flag near the injected repeat, not on the untouched source at that time.

## Audio triage

If sound is planned and the probe lists an audio stream, inspect the intended track (example uses the first):

```bash
ffmpeg -hide_banner -i "$V" -map 0:a:0 -af 'silencedetect=n=-45dB:d=0.4,volumedetect' -f null - 2> "$W/audio.log" &&
grep -E 'silence_(start|end)|max_volume' "$W/audio.log"
```

These settings flag gaps of at least 0.4 seconds below the chosen threshold and report the sample peak. Listen to flagged regions and distinguish an intentional fade or pause from a missing cue. Compare stream start times and lengths as triage, then check audible cues against their visible beats near the start and end. A trim or padding mismatch can change stream length without changing sync during the cut.