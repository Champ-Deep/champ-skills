#!/usr/bin/env python3
"""Fill assets/scorecard-template.html from a JSON spec and verify the result.

Usage:
    python3 build_scorecard.py SPEC.json OUT.html
    python3 build_scorecard.py --check OUT.html        # verify an already-filled file

SPEC.json shape (everything optional except name/role/sections):
{
  "name": "Jane Doe", "role": "Backend Engineer", "company": "Champions Group",
  "resume": "jane.pdf", "note": "Interview Prep - Jane Doe (Backend Engineer).md",
  "h2": "one-line framing of what this call decides",
  "sub": "two or three sentences of candidate summary",
  "max_score": null,                      # defaults to question_count * 5
  "gates": ["A1"],                        # decisive question ids; any score <= 2 fails
  "snap":   [["Education", "B.Tech ..."], ...],
  "flags":  [["Label.", "detail"], ...],
  "must":   [["Label.", "question text"], ...],
  "secs": [
    {"name": "Owns his code", "weight": "gating", "intro": "one sentence",
     "qs": [{"tag": "gate|core|person", "q": "...", "why": "...",
             "good": "...", "probe": "...", "bad": "..."}, ...]},
    ...
  ]
}

Exits non-zero if any fill is incomplete, a data-q id is unsynced, or a dash
is left in the page. Run the headless-Chrome verdict scenarios after this, the
static checks cannot prove the JavaScript math (see SKILL.md Step 4).
"""
import ast, json, re, sys, html

# assets/ lives at the skill root, one level above this scripts/ dir.
HERE = __file__.rsplit("/", 1)[0] + "/.."
TEMPLATE = HERE + "/assets/scorecard-template.html"

MAX_PER_Q = 5
SECTION_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def strip_template_comment(text):
    # The template's usage comment block must never ship to screen.
    return re.sub(r"<!--\s*INTERVIEW SCORECARD TEMPLATE.*?-->\n", "", text, flags=re.S)


def build(c):
    s = strip_template_comment(open(TEMPLATE, encoding="utf-8").read())
    E = html.escape
    qids, nav, secs = [], "", ""

    for i, sec in enumerate(c["secs"]):
        L = SECTION_LETTERS[i]
        nav += '<a href="#sec%s">%s. %s</a>\n      ' % (L, L, E(sec["name"]))
        body = ""
        for j, q in enumerate(sec["qs"], 1):
            qid = "%s%d" % (L, j)
            qids.append(qid)
            body += """<div class="q">
      <div class="qmeta"><span class="qid">{qid}</span><span class="wtag">{tag}</span></div>
      <p class="qtext">{q}</p>
      <p class="why">Why: {why}</p>
      <div class="ans good"><span class="lab">Strong tell</span><p>{good}</p></div>
      <div class="ans probe"><span class="lab">Probe further</span><p>{probe}</p></div>
      <div class="ans bad"><span class="lab">Red flag</span><p>{bad}</p></div>
      <div class="scorerow"><span class="sl">Score</span><div class="dots" data-q="{qid}">
        <button data-v="1">1</button><button data-v="2">2</button><button data-v="3">3</button><button data-v="4">4</button><button data-v="5">5</button>
      </div><span class="scl">1 weak, 5 exceptional</span></div>
    </div>
""".format(qid=qid, tag=E(q.get("tag", "core")), q=E(q["q"]), why=E(q["why"]),
           good=E(q["good"]), probe=E(q["probe"]), bad=E(q["bad"]))
        secs += ('<section class="section" id="sec{L}"><div class="section-head"><span class="lt">{L}</span>'
                 '<h2>{name}</h2><span class="wt">weight: {wt}</span></div><p class="intro">{intro}</p>\n'
                 '{body}</section>\n').format(L=L, name=E(sec["name"]), wt=E(sec.get("weight", "medium")),
                                               intro=E(sec["intro"]), body=body)

    snap = "\n      ".join(
        '<div class="snap-row"><span class="k">%s</span><span class="v">%s</span></div>'
        % (E(k), E(v)) for k, v in c.get("snap", []))
    flags = "\n      ".join(
        '<div class="flag"><span class="dot"></span><span><b>%s</b> %s</span></div>'
        % (E(a), E(b)) for a, b in c.get("flags", []))
    must = "\n        ".join("<li><b>%s.</b> %s</li>" % (E(a), E(b))
                             for a, b in c.get("must", []))

    # The template's commented-out placeholder rows are removed by replacing
    # the row that follows each comment; leave the comment and the placeholder
    # ships to screen.
    s = re.sub(r'<div class="snap-row">.*?</div>\n', snap + "\n      ", s, count=1, flags=re.S)
    s = re.sub(r"<!-- One snap-row.*?-->\n", "", s, flags=re.S)
    s = re.sub(r"<!-- One flag per.*?-->\n\s*<div class=\"flag\">.*?</div>\n",
               flags + "\n      ", s, count=1, flags=re.S)
    s = re.sub(r"<!-- 2-4 items.*?-->\n\s*<li>.*?</li>\n", must + "\n        ",
               s, count=1, flags=re.S)
    s = re.sub(r'<!-- One link per section id below -->\n\s*<a href="#secA">.*?</a>\n',
               "      " + nav, s, count=1, flags=re.S)
    s = re.sub(r"<!-- SECTION EXAMPLE.*?</section>\n", secs, s, count=1, flags=re.S)

    gates = c.get("gates", ["A1"])[:1] if c.get("gates") else ["A1"]
    s = s.replace("const allQ = ['A1'];", "const allQ = " + json.dumps(qids) + ";")
    s = s.replace("const gates = ['A1']; // <-- set to the decisive question id(s)",
                  "const gates = " + json.dumps(gates) + ";")

    max_score = c.get("max_score") or len(qids) * MAX_PER_Q
    for k, v in {"CANDIDATE_NAME": c["name"], "ROLE": c["role"],
                 "COMPANY_OR_GROUP": c.get("company", "Champions Group"),
                 "MAX_SCORE": str(max_score),
                 "ONE_LINE_FRAMING_OF_WHAT_THIS_CALL_DECIDES": c["h2"],
                 "TWO_TO_THREE_SENTENCE_SUMMARY_OF_CANDIDATE_AND_WHY_THIS_MATTERS": c["sub"],
                 "QUESTION_COUNT": str(len(qids)), "DATE": c.get("date", ""),
                 "MEETING_TIME": c.get("meeting_time", "the"),
                 "RESUME_FILENAME": c.get("resume", ""),
                 "PREP_NOTE_FILENAME": c.get("note", "")}.items():
        s = s.replace("{{" + k + "}}", E(str(v)))
    return s, qids


def check(s, qids=None):
    errs = []
    if "{{" in s or "}}" in s:
        errs.append("unfilled placeholder remains")
    dq = s.count("data-q=")
    m = re.search(r"const allQ = (\[[^\]]*\]);", s)
    if not m:
        errs.append("allQ array missing")
    else:
        # The template ships allQ with single quotes; json.loads rejects that.
        n = len(ast.literal_eval(m.group(1)))
        if dq != n:
            errs.append("data-q count %d != allQ length %d" % (dq, n))
        if qids and n != len(qids):
            errs.append("allQ length %d != built questions %d" % (n, len(qids)))
    for name, pat in (("em dash literal", "\u2014"), ("en dash literal", "\u2013")):
        if pat in s:
            errs.append(name + " present")
    for ent in ("mdash", "ndash"):
        if ent in s:
            errs.append("&%s; entity present" % ent)
    return errs


def main():
    args = sys.argv[1:]
    if args[:1] == ["--check"]:
        s = open(args[1], encoding="utf-8").read()
        errs = check(s)
    else:
        spec_path, out = args[0], args[1]
        spec = json.load(open(spec_path, encoding="utf-8"))
        s, qids = build(spec)
        errs = check(s, qids)
        if not errs:
            open(out, "w", encoding="utf-8").write(s)
    if errs:
        print("FAIL: " + "; ".join(errs))
        return 1
    print("OK: placeholders filled, data-q synced, no dashes" +
          ("" if args[:1] != ["--check"] else " (checked existing file)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())