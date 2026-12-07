---
name: correction-to-check
description: Use when Champ corrects something that has gone wrong before.
tags: [proof-first, corrections, checks, tests]
---

# Correction to check

Rule 5 of `proof-first`. A correction Champ has to give twice becomes a check that fails on its own. A line in CLAUDE.md, memory or a skill is something an agent can read and still skip; a check runs every time and says pass or fail.

## When

- He corrects the output and the same thing has happened before (memory, CLAUDE.md, a skill or the chat shows it), or he says "again", "I told you", "every time", "always" or "never".
- The first time, fix it and note it. The second time, build the check before you call the fix done.

## Where the check goes

Pick the first row that fits.

| What went wrong | Where the check lives |
|---|---|
| A page, its CSS or markup, or any file in a repo | a rule in `engineering/proof-first/kit/proof.py` |
| Words in human-facing writing | `documents/no-ai-slop/slop_lint.py` and its fixtures in `evals/fixtures.json` |
| One app's behaviour | a test in that app's repo, linked from its `FEATURE_MAP.md` row (see `feature-map`) |
| How a rendered page measures (contrast, tap targets) | an assertion in `design/skills/visual-verify/scripts/audit.py` |
| Judgement no code can check (tone, what to leave out) | keep it in the skill, and tell Champ in one line that it stays unchecked |

## Steps for a `proof.py` rule

1. **Plant the bad sample first.** Add `(rule, file, bad text, good text)` to `SAMPLES` and run `python3 engineering/proof-first/kit/proof.py selftest`. It must fail with "did not catch its bad sample". That red run proves the test can see the mistake.
2. **Plant a variant.** One more line in `MISSED_SAMPLES` written differently from today's mistake (another file type, a capitalised word, a Tailwind class instead of CSS), so the rule catches the habit, not one string.
3. **Write the rule.** A key in `DEFAULTS["rules"]`, a branch in `check_rules`, and a message that states his rule in his words and says what to do instead.
4. **Go green.** `selftest` passes. Then run it on real work: `python3 engineering/proof-first/kit/proof.py check /mnt/project-files/` for his recent pages and `rules --all --root <repo>` on the busiest repos. Every hit is either a real miss (report it) or a false alarm (fix the rule and add the line to `CLEAN_SAMPLES`).
5. **Copy it everywhere.** The kit file is the source. Copy it to `.proof/proof.py` and `design/skills/visual-verify/scripts/proof.py` here and to `.proof/proof.py` in each repo with the kit. `python3 -m unittest discover -s engineering/proof-first/kit/tests` fails when a copy here drifts.
6. **Show the proof.** The PR's Proof section carries the red selftest, the green one and what `check` found on real pages. The commit message quotes his correction with its date, so the reason travels with the rule.

## Worked example: magnetic on every button

Champ's correction: he does not want the same moving (magnetic) effect on every button, and wants button motion varied by role. In his kits the effect is `data-mk="magnetic"`, meant for the primary CTA.

- Rule `vary-button-motion`: three or more elements with `data-mk="magnetic"`, or a script that puts magnetic on every `.btn`, fails.
- Bad sample: three buttons, all magnetic. Good sample: magnetic, swap and shine. Clean sample that must pass: the primary CTA twice (nav and hero) plus a swap button.
- With the rule missing, selftest printed `vary-button-motion did not catch its bad sample in ad.html`; with it, every planted case passed.

## Never

- Never record the fix as another line in CLAUDE.md, AGENTS.md or memory and call it done.
- Never write a check that only matches today's exact text.
- Never loosen a check to get a build green. Edits to `.proof/` are a one-way door that waits for a person's `one-way-door-ok` label.
- A rule that flags thousands of existing lines is fine: CI checks only the lines a PR adds. Baseline it with `rules --all --json out.json` and report the count.
