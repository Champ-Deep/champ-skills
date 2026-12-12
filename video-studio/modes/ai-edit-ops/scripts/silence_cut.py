#!/usr/bin/env python3
"""Cut pauses (and optionally filler words) out of a talking clip, and re-time the word
timings so captions still line up with the new cut.

  silence_cut.py in.mp4 out.mp4 [--words words.json] [--fillers] [--noise-db -35]
                 [--min-silence 0.45] [--pad 0.12] [--srt out.srt] [--dry-run]

words.json is a transcript with word timings: either a list of {word, start, end} or an
object with a "words" list (the OpenRouter / Whisper verbose_json shape). With --fillers,
clear fillers (um, uh, erm...) are removed. Ambiguous ones (like, so, basically, you know)
are NOT cut here: list them and let a model judge each in context first.

Writes out.mp4, out.words.json (re-timed words) and, with --srt, captions. Needs ffmpeg and
ffprobe on PATH; standard library otherwise.
"""
import argparse
import json
import re
import subprocess
import sys

FILLERS = {"um", "uh", "uhm", "umm", "erm", "er", "ah", "hmm", "mm", "mhm"}
MAYBE_FILLERS = {"like", "so", "basically", "actually", "literally", "right", "okay", "you", "know", "i", "mean"}


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "default=nw=1:nk=1", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def has_audio(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index", "-of", "csv=p=0", path], capture_output=True, text=True)
    return bool(out.stdout.strip())


def silences(path, noise_db, min_s, total):
    p = subprocess.run(["ffmpeg", "-v", "info", "-nostdin", "-i", path, "-vn", "-af",
                        f"silencedetect=noise={noise_db}dB:d={min_s}", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", p.stderr)]
    return [(max(0.0, s), ends[i] if i < len(ends) else total) for i, s in enumerate(starts)]


def norm(w):
    return re.sub(r"[^a-z']", "", w.lower())


def merge(ranges):
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


def keep_segments(cuts, total, min_keep=0.05):
    keep, t = [], 0.0
    for s, e in cuts:
        if s - t > min_keep:
            keep.append((t, s))
        t = max(t, e)
    if total - t > min_keep:
        keep.append((t, total))
    return keep


def remap(t, keep):
    """Old time to new time; None when t falls inside a removed range."""
    acc = 0.0
    for s, e in keep:
        if s <= t <= e:
            return acc + (t - s)
        acc += e - s
    return None


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def write_srt(words, path, max_words=7, max_gap=0.6):
    cues, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or w["start"] - cur[-1]["end"] > max_gap):
            cues.append(cur)
            cur = []
        cur.append(w)
    if cur:
        cues.append(cur)
    with open(path, "w") as f:
        for i, c in enumerate(cues, 1):
            text = " ".join(x["word"] for x in c)
            f.write(f"{i}\n{srt_time(c[0]['start'])} --> {srt_time(c[-1]['end'])}\n{text}\n\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--words")
    ap.add_argument("--fillers", action="store_true")
    ap.add_argument("--noise-db", type=float, default=-35)
    ap.add_argument("--min-silence", type=float, default=0.45)
    ap.add_argument("--pad", type=float, default=0.12, help="seconds of pause kept on each side")
    ap.add_argument("--srt")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    total = duration(a.src)
    cuts = [(s + a.pad, e - a.pad) for s, e in silences(a.src, a.noise_db, a.min_silence, total)
            if e - s > 2 * a.pad + 0.05]
    n_sil = len(cuts)

    words = []
    if a.words:
        raw = json.load(open(a.words))
        words = [w for w in (raw.get("words") if isinstance(raw, dict) else raw)
                 if w.get("type") in (None, "word") and str(w.get("word", "")).strip()]
    maybe = []
    n_fill = 0
    if a.fillers and words:
        for w in words:
            n = norm(w["word"])
            if n in FILLERS:
                cuts.append((max(0.0, w["start"] - 0.03), w["end"] + 0.03))
                n_fill += 1
            elif n in MAYBE_FILLERS:
                maybe.append(w)

    keep = keep_segments(merge(cuts), total)
    new_total = sum(e - s for s, e in keep)
    report = {"pauses_cut": n_sil, "fillers_cut": n_fill, "ambiguous_left_for_review": len(maybe),
              "seconds_before": round(total, 2), "seconds_after": round(new_total, 2),
              "keep": [[round(s, 3), round(e, 3)] for s, e in keep]}

    if not a.dry_run:
        audio = has_audio(a.src)
        parts, labels = [], []
        for i, (s, e) in enumerate(keep):
            parts.append(f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}]")
            labels.append(f"[v{i}]")
            if audio:
                parts.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS[a{i}]")
                labels.append(f"[a{i}]")
        parts.append("".join(labels) + f"concat=n={len(keep)}:v=1:a={1 if audio else 0}" +
                     ("[v][a]" if audio else "[v]"))
        cmd = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", a.src, "-filter_complex", ";".join(parts),
               "-map", "[v]"] + (["-map", "[a]"] if audio else []) + \
              ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", a.dst]
        subprocess.run(cmd, check=True)

        if words:
            new_words = []
            for w in words:
                s, e = remap(w["start"], keep), remap(w["end"], keep)
                if s is None or e is None:
                    continue  # the word was cut
                new_words.append({"word": w["word"], "start": round(s, 3), "end": round(e, 3)})
            base = a.dst.rsplit(".", 1)[0]
            json.dump({"words": new_words}, open(base + ".words.json", "w"), indent=1)
            if a.srt:
                write_srt(new_words, a.srt)
            report["words_after"] = len(new_words)

    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    sys.exit(main())
