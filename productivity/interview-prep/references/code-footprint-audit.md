# Candidate code footprint audit

Run this instead of browsing a GitHub profile in a browser. The point is facts
you can put in front of the interviewer: how much real code exists, when it was
written, who or what authored it, and what the candidate would have to explain
in the room. Ten minutes of this beats any resume bullet.

## 1. Clone into scratch and measure

```bash
cd ~/.hermes/cache/scratch/cands            # one dir per candidate
for r in owner/repo1 owner/repo2; do
  d=$(echo "$r" | tr / _)
  git clone -q https://github.com/$r $d
  echo "=== $r: $(git -C $d rev-list --count HEAD) commits, first $(git -C $d log --reverse --format=%ad --date=short | head -1), last $(git -C $d log -1 --format=%ad --date=short)"
  git -C $d log --format='%ad %an: %s' --date=short | head -5
  find $d -type f -not -path '*/.git/*' -not -name '*.ipynb' -not -path '*/node_modules/*' \
    | xargs wc -l 2>/dev/null | sort -n | tail -12
done
```

Record per repo: commit count, first and last commit dates, the five most
recent commit subjects with authors, and the largest files by line count. Line
counts separate the real artifact from the README: a repo whose biggest files
are `README.md` and `index.html` is documentation plus a demo, a repo with a
1,800-line backend has something to trace. Zero stars and zero followers on the
profile are context, not a negative signal; do not write them up as one.

Date gaps and bursts matter more than totals: two repos built over one weekend,
or every repo touched for the first time in the weeks before an interview, say
different things than three years of steady commits. Compare the last push date
against the interview date directly. A push the morning of the call is common
honest prep, name it neutrally and let the candidate explain it.

## 2. Find out what authored it

- Bot or generator authors in `git log` (`Auto-generated`, `auto-commit for
  <uuid>`, an agent's name) mean the code came from an AI builder. Generating is
  fine and common; claiming it as hand-written work is what you probe on. Ask for
  one change they made by hand and why.
- A single `Add files via upload` commit is a paste, not a history: no
  incremental work is visible, so treat the code as unreviewed and lean harder on
  "trace this for me".
- Notebook-only projects: extract and read the code cells rather than guessing
  from the rendered page.

```bash
git -C "$d" shortlog -sne                      # authors by commit count
git -C "$d" log --reverse --format='%h %ad %s' --date=short | head -20
python3 -c "import json;nb=json.load(open('path.ipynb'));
[print(''.join(c['source'])[:700],'\n--') for c in nb['cells'] if c['cell_type']=='code']"
```

## 3. Secrets and hygiene, without copying secrets

Never print, quote or paste a credential into a note, a chat reply or any
artifact. Detect it, describe it by kind only, and move on; the note should say
"a live Groq key is committed in the public notebook", never the key.

```bash
grep -rlE '(sk-[A-Za-z0-9]{20}|gsk_[A-Za-z0-9]{20}|AIza[0-9A-Za-z_-]{30})' . --exclude-dir=.git
for d in */; do git -C "$d" log --all --name-only --format= | grep -E '(^|/)\.env$' && echo "env in history: $d"; done
grep -rn 'api_key *= *["'"'"'][^"'"'"']\{12,\}' --include='*.py' --include='*.ipynb' .
```

A `.gitignore` entry for `.env` is a good sign but proves nothing about
history, because a file committed before the ignore rule stays recoverable.
Flag the finding as one plain question in the interview ("what do you do in the
next ten minutes"), the reaction is the useful signal, not the finding itself.

## 4. What the code actually does, fast

Read the smallest complete path from input to output, not every file. For an
agent or LLM project, grep for the parts that decide whether it is real:

```bash
grep -rnE 'create_agent|StateGraph|retriev|similarity_search|k=|chunk_size|ChatOpenAI|ChatGroq|model=|base_url|Pydantic|JsonOutputParser|except' --include='*.py' "$d"
```

Questions this answers in two minutes: is "multi-agent" a graph or a straight
pipeline; does a score or review output feed back into anything or is it just
printed; what is `k` on the retrieval; does scraping truncate or return the whole
page into one prompt; which endpoint the model calls and through whose
infrastructure; whether exceptions are handled or swallowed. Also check for
unfilled scaffolding: `YOUR-USERNAME`, `add your link here`, `TBD` in a README
means the project was never finished.

## 5. Live demos

```bash
for u in https://demo1.example https://demo2.example; do
  echo "$u $(curl -s -o /dev/null -w '%{http_code}' -L --max-time 20 "$u")"
done
```

A `303` or `302` to a hosting login or sleep page is "deployed but asleep",
report it as unverified rather than as broken. A `200` on a form-driven app only
proves it renders; do not claim you exercised the app unless you filled a form
and read the result back.

For a submitted front-end exercise, recover the demo URL, repo, and any written design decisions from the submission thread. Pin the commit you reviewed and state whether the deployment revision is known, since both links can move independently. In a browser, run the brief's primary flow at desktop and phone widths. Record what changed on screen and where the code implements it. Separate working behavior from static mockups and untested claims. Use one verified interaction for a live editor walkthrough: ask the candidate to trace it, explain the tradeoff, and describe or make one small change. Keep polish and implementation depth separate in the scorecard.

## 6. Signals, and how to write them up

| Evidence | Write it as |
|---|---|
| Generated commits, or one giant upload commit | Ask them to trace one file and mark one change as theirs |
| Push dated the same day as the interview | Neutral fact plus "why today", never as a cheating accusation |
| Model or provider swapped shortly before the call | Probe: what broke, and what does that endpoint see |
| Third-party or free relay endpoint in code | Data-boundary question; client data may never route there |
| Live key committed | Hygiene question, key never printed |
| Placeholders left in the README | Ask what they would finish first |
| Small, clean, explainable code | Say so; a verified strength is as useful to record as a risk |
| Resume claims that map onto a specific repo file | Build the must-ask question from that file |

The framing rule: every flag is a question, not a verdict. The interviewer is
the one who decides in the room, and a prep note that accuses before the call
poisons the call.