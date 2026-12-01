#!/usr/bin/env python3
"""Lint a YouTube description draft: lint.py desc.txt [--short] | lint.py --selftest"""
import re, sys

BUZZ = ("game-changer", "game changer", "unlock", "revolutionize", "supercharge", "leverage", "cutting-edge", "dive into", "delve", "in today's fast-paced")
# shortcut: emoji test covers the main blocks only, widen if a new one slips through.
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def lint(text, short=False):
    out = []
    if len(text) > 5000:
        out.append(f"FAIL over 5000 characters ({len(text)})")
    if "\u2014" in text or "\u2013" in text:
        out.append("FAIL em or en dash")
    if EMOJI.search(text):
        out.append("FAIL emoji")
    out += [f"FAIL buzzword: {w}" for w in BUZZ if w in text.lower()]
    first = text.strip().split("\n\n")[0] if text.strip() else ""
    if len(first) < 60 or first.lstrip().startswith("http"):
        out.append("FAIL opening paragraph must describe the video in plain words (60+ characters, not a link)")
    tags = re.findall(r"(?<!\w)#\w+", text)
    if len(tags) > 3:
        out.append(f"FAIL {len(tags)} hashtags: YouTube shows 3 and ignores all above 60; keep 3 or fewer")
    chap = [(int(m[0] or 0) * 3600 + int(m[1]) * 60 + int(m[2]), m[3]) for m in re.findall(r"(?m)^(?:(\d+):)?(\d{1,2}):(\d{2})\s+(\S.*)$", text)]
    if chap and not short:
        t = [c[0] for c in chap]
        if t[0] != 0 or len(t) < 3 or t != sorted(set(t)) or any(b - a < 10 for a, b in zip(t, t[1:])):
            out.append("FAIL chapters: first at 00:00, 3 or more, ascending, 10s apart")
    if chap and short:
        out.append("WARN chapters do nothing on Shorts; remove them")
    return out


def selftest():
    good = "How to read an intent score before you call an account, with a worked example on forty accounts.\n\n00:00 Why order matters\n00:20 Count the signals\n00:40 Check recency\n\n#b2b"
    assert lint(good) == [], lint(good)
    bad = "http://x.co\n\n00:05 a\n00:10 b \u2014 c #a #b #c #d \U0001F680 unlock"
    r = " ".join(lint(bad))
    for k in ("opening paragraph", "hashtags", "chapters", "emoji", "dash", "buzzword"):
        assert k in r, (k, r)
    assert "WARN" in " ".join(lint(good, short=True))
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        res = lint(open(sys.argv[1]).read(), "--short" in sys.argv)
        print("\n".join(res) or "PASS")
        sys.exit(any(x.startswith("FAIL") for x in res))
