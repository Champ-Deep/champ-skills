#!/usr/bin/env python3
"""Estimate what a video plan will cost before any paid call, check it against a budget,
and keep a ledger of what was actually spent.

Prices are a snapshot of the OpenRouter catalog on 30 Oct 2026. Check the live catalog
before quoting a number to anyone; override prices with --prices prices.json.

  estimate.py plan.json [--quality draft|final] [--budget-usd 15] [--ledger ledger.jsonl]
  estimate.py --record --ledger ledger.jsonl --kind video --model google/veo-3.1-lite --usd 0.24

plan.json is the brief-to-video plan: {"music_mood": "...", "scenes": [{"visual_type",
"duration_s", "voiceover"}, ...]}. Exits 2 when the estimate would cross the budget.
Standard library only.
"""
import argparse
import json
import sys
import time

PRICES = {
    # USD per output second, by resolution; "audio" is added when the model generates sound
    "video": {
        "google/veo-3.1-lite": {"720p": 0.03, "1080p": 0.05, "audio": 0.02},
        "google/veo-3.1-fast": {"720p": 0.08, "1080p": 0.10, "4K": 0.25, "audio": 0.02},
        "google/veo-3.1": {"720p": 0.20, "1080p": 0.20, "4K": 0.40, "audio": 0.20},
        "x-ai/grok-imagine-video-1.5-lite": {"480p": 0.02, "720p": 0.03, "1080p": 0.14},
        "kwaivgi/kling-v3.0-std": {"720p": 0.084, "audio": 0.042},
        "alibaba/wan-3.0": {"480p": 0.05, "720p": 0.10, "1080p": 0.20},
        "heygen/avatar-iv": {"720p": 0.05, "1080p": 0.05},
    },
    "image_each": 0.03,           # image prices are not in the public catalog; a guess
    "speech_per_1k_chars": 0.015,
    "transcribe_per_min": 0.006,
    "music_per_clip": 0.04,       # one 30 s clip
    "unknown_video_per_s": 0.15,  # mid-tier guess for a model not in the table
}

ROLES = {
    "draft": ("google/veo-3.1-lite", "720p"),
    "final": ("google/veo-3.1-fast", "1080p"),
    "avatar": ("heygen/avatar-iv", "720p"),
}


def video_cost(prices, model, seconds, res, audio=False):
    table = prices["video"].get(model)
    if not table:
        return seconds * prices["unknown_video_per_s"]
    per_s = table.get(res) or table.get("720p") or max(v for k, v in table.items() if k != "audio")
    if audio:
        per_s += table.get("audio", 0)
    return seconds * per_s


def estimate(plan, quality, prices):
    model, res = ROLES["final" if quality == "final" else "draft"]
    lines = []
    for i, s in enumerate(plan.get("scenes", []), 1):
        dur = float(s.get("duration_s", 0))
        vt = s.get("visual_type", "text_card")
        usd = len(s.get("voiceover", "")) / 1000 * prices["speech_per_1k_chars"]
        usd += dur / 60 * prices["transcribe_per_min"]
        if vt in ("ai_video", "ai_image"):
            usd += prices["image_each"]
        if vt == "ai_video":
            usd += video_cost(prices, model, dur, res)
        if vt == "avatar":
            usd += video_cost(prices, ROLES["avatar"][0], dur, ROLES["avatar"][1])
        lines.append({"scene": i, "visual_type": vt, "seconds": dur, "usd": round(usd, 4)})
    total = sum(l["usd"] for l in lines)
    if plan.get("music_mood", "none") != "none":
        total += prices["music_per_clip"]
    return {"quality": quality, "video_model": model, "resolution": res,
            "scenes": lines, "usd": round(total, 3)}


def spent(ledger, since=None):
    total = 0.0
    try:
        with open(ledger) as f:
            for line in f:
                if line.strip():
                    row = json.loads(line)
                    if since is None or row.get("t", 0) >= since:
                        total += float(row.get("usd", 0))
    except FileNotFoundError:
        pass
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--quality", default="draft", choices=["draft", "final"])
    ap.add_argument("--budget-usd", type=float, default=0, help="cap for this project; 0 means none")
    ap.add_argument("--ledger", help="JSONL file of actual spend")
    ap.add_argument("--prices", help="JSON file that overrides the price table")
    ap.add_argument("--record", action="store_true", help="append one spend row to the ledger")
    ap.add_argument("--kind")
    ap.add_argument("--model")
    ap.add_argument("--usd", type=float)
    a = ap.parse_args()

    prices = dict(PRICES)
    if a.prices:
        prices.update(json.load(open(a.prices)))

    if a.record:
        if not (a.ledger and a.kind and a.model and a.usd is not None):
            sys.exit("--record needs --ledger, --kind, --model and --usd")
        with open(a.ledger, "a") as f:
            f.write(json.dumps({"t": time.time(), "kind": a.kind, "model": a.model, "usd": a.usd}) + "\n")
        print(json.dumps({"recorded": a.usd, "spent": round(spent(a.ledger), 4)}))
        return

    if not a.plan:
        sys.exit("give a plan.json, or --record")
    est = estimate(json.load(open(a.plan)), a.quality, prices)
    if a.ledger:
        est["already_spent"] = round(spent(a.ledger), 4)
    if a.budget_usd:
        after = est.get("already_spent", 0) + est["usd"]
        est["budget_usd"] = a.budget_usd
        est["within_budget"] = after <= a.budget_usd
    print(json.dumps(est, indent=1))
    if a.budget_usd and not est["within_budget"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
