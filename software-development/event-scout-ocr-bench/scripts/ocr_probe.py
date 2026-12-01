#!/usr/bin/env python3
"""OpenRouter arm of the Event Scout card OCR bench.

Scores candidate vision models against bench/cards ground truth (synthetic
photo + hard-glare variants, 7 fields, exact match after normalization).

    python3 scripts/ocr_probe.py google/gemma-4-26b-a4b-it qwen/qwen3.7-flash
    python3 scripts/ocr_probe.py openai/gpt-5-nano --effort minimal --max-tokens 500

--effort N sends {"reasoning": {"effort": N}} on every call. Pin it off (none)
for reasoning-capable models: default thinking silently halves exact-match
scores while reporting zero errors.

Reads OPENROUTER_API_KEY from ~/.hermes/.env by regex and never prints it.
Deps: httpx, Pillow (both present on this machine).
"""
import argparse
import asyncio
import base64
import glob
import io
import json
import os
import re
import statistics
import sys
import time

import httpx
from PIL import Image

OR_KEY = ""
for _line in open(os.path.expanduser("~/.hermes/.env")):
    if _line.startswith("OPENROUTER_API_KEY="):
        OR_KEY = _line.split("=", 1)[1].strip().strip('"').strip("'")
        break
if not OR_KEY:
    sys.exit("OPENROUTER_API_KEY not found in ~/.hermes/.env")

CARDS_DIR = os.environ.get("CARDS_DIR", os.path.expanduser("~/repos/event-scout/bench/cards"))
FIELDS = ["name", "title", "company_name", "email", "phone", "linkedin", "website"]
PROMPT = '''Read this business card photo and extract the contact fields.
Return ONLY a JSON object with exactly these keys:
{"name": "", "title": "", "company_name": "", "email": "", "phone": "", "linkedin": "", "website": ""}
Rules: copy text exactly as printed (keep +country codes, punctuation in emails and URLs). Use "" for a field that is not on the card. Do not guess or invent anything. No markdown, no commentary.'''


def prep(path):
    img = Image.open(path).convert("RGB")
    img.thumbnail((1600, 1600))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=85)
    return base64.b64encode(buf.getvalue()).decode()


def norm(field, value):
    v = str(value or "").strip()
    if v.upper() in ("N/A", "NA", "NONE", "NULL"):
        v = ""
    v = v.lower()
    if field == "phone":
        return re.sub(r"\D", "", v)
    if field in ("linkedin", "website"):
        v = re.sub(r"^https?://", "", v)
        v = re.sub(r"^www\.", "", v)
        v = v.rstrip("/")
    return re.sub(r"\s+", " ", v).strip()


def parse_json(text):
    t = (text or "").strip()
    t = re.sub(r"^```(?:json)?\s*", "", t)
    t = re.sub(r"\s*```$", "", t)
    try:
        return json.loads(t)
    except Exception:
        m = re.search(r"\{.*\}", t, re.S)
        if m:
            try:
                return json.loads(m.group(0))
            except Exception:
                return {}
        return {}


def load_cases():
    cases = []
    for g in sorted(glob.glob(os.path.join(CARDS_DIR, "c*.json"))):
        cid = os.path.basename(g)[:-5]
        truth = json.load(open(g))
        for variant in ("photo", "hard"):
            img = os.path.join(CARDS_DIR, f"{cid}_{variant}.jpg")
            if os.path.exists(img):
                cases.append((f"{cid}_{variant}", prep(img), truth))
    if not cases:
        sys.exit(f"no card images with ground truth in {CARDS_DIR}")
    return cases


def list_prices():
    """Published in/out price per token for every OpenRouter model id."""
    try:
        data = json.loads(httpx.get("https://openrouter.ai/api/v1/models", timeout=20).read())["data"]
    except Exception:
        return {}
    out = {}
    for m in data:
        p = m.get("pricing") or {}
        try:
            out[m["id"]] = (float(p.get("prompt") or 0), float(p.get("completion") or 0))
        except (TypeError, ValueError):
            pass
    return out


async def run_model(client, sem, cases, model, effort, max_tokens, prices):
    rows = []

    async def one(b64, truth):
        started = time.perf_counter()
        err, pred, cost, billed, ptok, ctok = "", {}, 0.0, False, 0, 0
        try:
            async with sem:
                started = time.perf_counter()
                body = {
                    "model": model,
                    "messages": [{
                        "role": "user",
                        "content": [
                            {"type": "text", "text": PROMPT},
                            {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + b64}},
                        ],
                    }],
                    "max_tokens": max_tokens,
                    "temperature": 0,
                    "usage": {"include": True},
                }
                if effort:
                    body["reasoning"] = {"effort": effort}
                r = await client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={"Authorization": f"Bearer {OR_KEY}", "X-Title": "Event Scout OCR Probe"},
                    json=body,
                )
                d = r.json()
                if "error" in d:
                    raise RuntimeError(str(d["error"])[:140])
                raw = d["choices"][0]["message"].get("content") or ""
                u = d.get("usage") or {}
                cost = float(u.get("cost") or 0)
                billed = cost > 0
                ptok = int(u.get("prompt_tokens") or 0)
                ctok = int(u.get("completion_tokens") or 0)
            pred = parse_json(raw)
        except Exception as e:  # one bad arm must not kill the batch
            err = str(e)[:110]
        latency = time.perf_counter() - started
        correct = {f: norm(f, pred.get(f, "")) == norm(f, truth.get(f, "")) for f in FIELDS}
        rows.append((correct, latency, cost, billed, ptok, ctok, err))

    await asyncio.gather(*(one(b64, truth) for _, b64, truth in cases))

    n = len(rows)
    mean_field = statistics.mean(sum(r[0][f] for r in rows) / n for f in FIELDS)
    perfect = sum(all(r[0].values()) for r in rows) / n
    lats = sorted(r[1] for r in rows)
    avg_in = statistics.mean(r[4] for r in rows)
    avg_out = statistics.mean(r[5] for r in rows)
    usage_cost = sum(r[2] for r in rows)
    if usage_cost > 0:
        cost_note, per_1k = "reported", usage_cost / n * 1000
    else:
        in_p, out_p = prices.get(model, (0.0, 0.0))
        per_1k = (avg_in * in_p + avg_out * out_p) * 1000
        cost_note = "derived" if model in prices else "no-price"
    email_acc = statistics.mean(r[0]["email"] for r in rows)
    errs = [r[6] for r in rows if r[6]]
    print(
        f"{model:44} f={mean_field * 100:5.1f}% 7/7={perfect * 100:5.1f}% "
        f"email={email_acc * 100:5.1f}% p50={statistics.median(lats):4.1f}s "
        f"p95={lats[int(0.95 * (n - 1))]:4.1f}s in={avg_in:5.0f} out={avg_out:4.0f} "
        f"$/1k=${per_1k:6.4f} ({cost_note}) err={len(errs)} {errs[0] if errs else ''}"
    )


async def main():
    ap = argparse.ArgumentParser(description="Score vision models on Event Scout card OCR ground truth")
    ap.add_argument("models", nargs="+", help="OpenRouter model slugs")
    ap.add_argument("--effort", default=None, help="reasoning effort to pin (none, low, minimal, ...)")
    ap.add_argument("--max-tokens", type=int, default=500)
    ap.add_argument("--concurrency", type=int, default=5)
    args = ap.parse_args()

    banned = [m for m in args.models if m.startswith("moonshotai/")]
    if banned:
        sys.exit(f"refusing banned provider on the shared key: {banned}")

    cases = load_cases()
    prices = list_prices()
    print(f"{len(cases)} images from {CARDS_DIR}; reasoning effort pinned: {args.effort or 'not sent'}")
    sem = asyncio.Semaphore(args.concurrency)
    async with httpx.AsyncClient(timeout=45) as client:
        await asyncio.gather(
            *(run_model(client, sem, cases, m, args.effort, args.max_tokens, prices) for m in args.models)
        )


if __name__ == "__main__":
    asyncio.run(main())
