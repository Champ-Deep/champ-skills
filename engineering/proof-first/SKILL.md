---
name: proof-first
description: Use when building, changing or reviewing code in any of Champ's repos, before calling work done, or when Champ corrects something that went wrong before.
tags: [verification, ci, review, one-way-doors, corrections, github]
---

# Proof-first

Building got cheap. Checking did not. So the work is mostly proving the change is right, and the proof has to come from something other than the agent that built it. Five rules, from Lauren Tan's SpaceX talk (3,000 merged PRs a month, about 70% of tokens spent on verification, reverts steady near half a percent) and Anthropic's Claude Code guidance.

## The five rules

1. **Done means proven.** The agent shows it working before it says done. Define the proof per project: for a page, screenshots at desktop and phone width with every link and button clicked; for a report, every number matched to its source; for an automation, one real run end to end. "Tests pass" alone is not proof.
2. **Use it like a person would.** Tests and type checks do not settle it. Open the app, walk the feature, and keep a `FEATURE_MAP.md` (every feature from the user's side, where to find it, how to check it by hand) so "that thing in the left sidebar" needs no guessing.
3. **The builder never grades itself.** Agents skew positive on their own work. Review with a fresh session that never saw the conversation (`/code-review`), or a second model (`cross-model-review`). Green CI is not a review: agents write tests that repeat the code back.
4. **One-way doors get a person or a hard block.** Sending, deleting, paying and publishing cannot be undone. Those changes get a human look every time; everything reversible goes to automatic checks. Prefer archive over delete and a dry run over a send. See `factory-decision-gate`.
5. **Every correction becomes a check.** A line in CLAUDE.md is something an agent can read and still skip. A check runs every time and says pass or fail. When Champ corrects a repeat mistake, turn it into a rule in `kit/proof.py` with a planted bad sample, and watch it go red, then green.

## The kit

`kit/` holds everything a repo needs. Install with:

```
bash engineering/proof-first/kit/install.sh /path/to/repo [--deploy-only cloudflare] [--feature-map FILE] [--default-branch main]
```

It adds:

- `.proof/proof.py`: one Python file, standard library only. Commands:
  - `rules`: Champ's corrections as checks, on the lines a PR adds: no em or en dashes; no section sign tags on pages; no short line before an eyebrow or label; CTA buttons rectangular, not pills; CTA text not bold; logos never on a white box; pages full width, not a narrow centered column; no slop words (leverage, delve, streamline and friends) in human-facing copy; button motion varied by role, not the magnetic effect on every button; Champ's 21 signs of AI slop where the code gives them away (`slop_signs`: cream backgrounds, purple gradients, frosted glass, bento grids, pulsing dots, glowing lines, numbered sections and the rest); and, where set, `deploy_only` (Event Scout: Cloudflare only, never Railway).
  - `doors`: new send, delete, pay or publish code fails until a person adds the `one-way-door-ok` label. The check reads who added the label and refuses bots. Edits to the checks themselves are a door too, so an agent cannot loosen its own checks.
  - `body`: the PR description needs a Proof section with a screenshot or video, a fenced block of real output, or a link to the run.
  - `selftest`: every rule must still catch its planted bad sample and pass its good one. CI runs this first, so a check that quietly stops catching fails the build.
  - `check FILE_OR_FOLDER...`: the same rules on whole files, no git needed, build output and Word, PowerPoint and Excel files included. A file type it cannot read prints NOT CHECKED and fails rather than passing. Page, deck and document skills run it on what they build before they say done (`visual-verify` ships a copy as `scripts/proof.py`).
  - `--all` and `--audit` give a baseline for a whole repo; `--json FILE` saves findings.
- `.proof/config.json`: per repo switches (`deploy_only`, thresholds, extra excludes, extra door patterns).
- `.github/workflows/proof-first.yml`: runs the four commands on every PR. It takes the checker and config from the default branch, so a PR cannot loosen the checks that judge it, and PR code is only read, never run. It uses `pull_request`, because GitHub blocks `pull_request_target` by default in public repos since 2 December 2026. When new code is pushed after a person added `one-way-door-ok` or `no-proof-needed`, the workflow takes the label off again, so approval always covers the code as it stands.
- `.github/workflows/fresh-review.yml`: Claude `/code-review` on every PR, off until the repo variable `FRESH_REVIEW` is `on` and the `CLAUDE_CODE_OAUTH_TOKEN` secret is set, so it spends nothing by default.
- PR template sections: Proof, Fresh review, One-way doors.
- `FEATURE_MAP.md` and the proof-first rules block in `AGENTS.md` or `CLAUDE.md`.

The checks read only lines a PR adds, so years of existing code do not turn every PR red. Old violations get fixed as lines are touched.

## One skill per rule

| Rule | Skill | What it adds |
|---|---|---|
| 1 and 2 | `feature-map` | the `FEATURE_MAP.md` format, how to draft one from code and how to run the user's check |
| 3 | `fresh-review` | who reviews what, and the brief for a reviewer that never saw the build |
| 4 | `one-way-doors` | the guard each door needs, how to add one test first, and the doors open today |
| 5 | `correction-to-check` | where a correction's check lives and the red then green steps |

Page and document skills (`visual-verify`, `executive-one-pager`, `showcase-page`, `frontend-design-pro`) run `proof.py check` on what they build as part of their closing gate.

## Turning a correction into a check

Follow `correction-to-check`. In short: plant the bad sample, watch `selftest` fail, write the rule, watch it pass, run it on real pages and repos, then copy the kit file everywhere it lives. Edits to `.proof/` need Champ's `one-way-door-ok` label, by design.

## Tests

`kit/tests/test_proof.py` covers what the selftest cannot: the command line and exit codes, the whole-file `check` mode, config handling, and that every copy of `proof.py` in champ-skills matches the kit byte for byte. Run `python3 -m unittest discover -s engineering/proof-first/kit/tests -v`. The `skill-tests` workflow runs it, and the no-ai-slop lint tests, on every PR that touches them.

## Limits worth saying out loud

- The pull request that first adds the kit checks itself with its own copy, because the default branch has none yet. From the next PR on, the checker comes from the default branch.
- A PR can still edit the workflow file itself. The trusted checker flags that edit for a person as long as the workflow still calls it; a PR that deletes the call shows up in the diff. Branch protection that requires the `proof` check, plus CODEOWNERS on `.github/workflows/` and `.proof/`, closes the rest. Both are settings only Champ changes.

- Agents that act with Champ's own GitHub token look like Champ. The label check stops bot accounts; for his own token it relies on the agent rules. The hard block for real sends belongs in the app (approval steps, allowlisted test recipients), and the feature maps say where those exist today.
- Branch protection decides whether a red check blocks a merge. Turning on "require status checks" for `proof-first` is a repo setting only Champ changes.
