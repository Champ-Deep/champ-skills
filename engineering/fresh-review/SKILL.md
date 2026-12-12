---
name: fresh-review
description: Use before calling a build, page, deck, plan or proposal done.
tags: [proof-first, review, verification]
---

# Fresh review

Rule 3 of `proof-first`: whatever built the thing does not grade it. Agents skew positive on their own work, and a reviewer that read the build conversation inherits its blind spots. A fresh reviewer gets the result and its sources, nothing else.

## Pick the reviewer

| Work | Reviewer |
|---|---|
| A code change in a repo with the proof-first kit | the `fresh-review` workflow (Claude `/code-review` in a new context; off until the repo variable `FRESH_REVIEW` is `on` and the `CLAUDE_CODE_OAUTH_TOKEN` secret is set), or `/code-review` run in a session that never saw the build |
| A medium or large risky code change (auth, billing, sends, migrations) | the above, plus `cross-model-review` for a second lab's read |
| A page, one-pager, deck, report, proposal, plan or email | one fresh subagent, briefed below |
| A visual design | the two isolated assessors in `visual-verify` |

## Briefing a fresh subagent

Give it the finished file (or its rendered text), the sources it claims to rest on, who reads it and what they must do next. Never give it the conversation, your reasoning, what you suspect is wrong, or a verdict to confirm.

```
You are reviewing <deliverable> for <reader>, who has to <action>. You did not write it.
Read it cold, then check it against the sources in <paths>. Report, most serious first:
1. Any claim, number, name or date the sources do not support. Quote the line and the
   source, or say no source was found.
2. Anything the reader needs to act on that is missing or sits below the first screen.
3. Any of Champ's house rules broken: em or en dashes, section sign tags, pill-shaped or
   bold CTA buttons, logos on white boxes, a narrow centered page, a short line before an
   eyebrow, the same magnetic effect on every button, no-ai-slop words and patterns.
4. Anything that would embarrass Champ if the reader saw it.
For each: the line, why it is wrong, the fix. Rate each 1 to 10 for how likely and how bad.
Do not rewrite the piece.
```

Run the deterministic half yourself before or beside it: `python3 <visual-verify>/scripts/proof.py check <file>` for pages and `slop_lint.py` for writing. The reviewer handles what code cannot.

## After it returns

- Fix what is real. For each finding you reject, one line on why.
- One review per version. Run a second only after a large fix list; repeating a review invents findings.
- If no fresh reviewer could run, write "self-check only" in the report. Never present a self-check as a fresh review.

## The line for the report

`Fresh review: <who>, <n> findings, <n> fixed, <n> rejected (<reason>).`

On 7 Dec 2026 a fresh reviewer read the proof-first checker cold and found five holes its builder had passed, including that a pull request could edit its own checks. All five were fixed before the pull requests went up. A second fresh review of these skills found that the page kits failed the very gate the skills now require; the kits were fixed and a test now builds a showcase page and checks it.
