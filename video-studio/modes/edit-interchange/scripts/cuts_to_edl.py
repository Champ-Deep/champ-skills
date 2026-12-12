#!/usr/bin/env python3
"""Write a CMX 3600 EDL from a cut list, so an agent's edit opens in Premiere, Resolve,
Final Cut (via conversion) or Avid with the same cuts.

  cuts_to_edl.py cuts.json out.edl [--fps 30] [--title "My cut"]

cuts.json is a list of events in timeline order:
  [{"source": "talk.mp4", "in": 0.0, "out": 0.47, "track": "AA/V"}, ...]
"in" and "out" are seconds in the source file. "track" defaults to AA/V (video plus both
audio channels); use "V" or "A" for one of them. A {"keep": [[s, e], ...], "source": ...}
object (the silence_cut.py report plus a source name) is accepted too.

Non-drop-frame timecode. Standard library only.
"""
import argparse
import json
import os


def tc_frames(f, fps):
    h, f = divmod(f, 3600 * fps)
    m, f = divmod(f, 60 * fps)
    s, f = divmod(f, fps)
    return f"{h:02}:{m:02}:{s:02}:{f:02}"


def reel(name):
    base = os.path.splitext(os.path.basename(name))[0].upper()
    return "".join(c for c in base if c.isalnum())[:8] or "AX"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cuts")
    ap.add_argument("out")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--title", default="Agent cut")
    a = ap.parse_args()

    data = json.load(open(a.cuts))
    if isinstance(data, dict) and "keep" in data:
        data = [{"source": data["source"], "in": s, "out": e} for s, e in data["keep"]]

    lines = [f"TITLE: {a.title}", "FCM: NON-DROP FRAME", ""]
    rec = 0  # frames; source times are snapped to frames first so record and source durations match
    n = 0
    for ev in data:
        src_in = int(round(float(ev["in"]) * a.fps))
        src_out = int(round(float(ev["out"]) * a.fps))
        dur = src_out - src_in
        if dur <= 0:
            continue
        n += 1
        track = ev.get("track", "AA/V")
        lines.append(f"{n:03}  {reel(ev['source']):<8} {track:<5} C        "
                     f"{tc_frames(src_in, a.fps)} {tc_frames(src_out, a.fps)} "
                     f"{tc_frames(rec, a.fps)} {tc_frames(rec + dur, a.fps)}")
        lines.append(f"* FROM CLIP NAME: {os.path.basename(ev['source'])}")
        lines.append("")
        rec += dur
    with open(a.out, "w") as f:
        f.write("\n".join(lines))
    print(json.dumps({"events": n, "timeline_seconds": round(rec / a.fps, 3), "fps": a.fps}))


if __name__ == "__main__":
    main()
