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
  - `rules`: Champ's corrections as checks, on the lines a PR adds: no em or en dashes; no section sign tags on pages; no short line before an eyebrow or label; CTA buttons rectangular, not pills; CTA text not bold; logos never on a white box; pages full width, not a narrow centered column; no slop words (leverage, delve, streamline and friends) in human-facing copy; and, where set, `deploy_only` (Event Scout: Cloudflare only, never Railway).
  - `doors`: new send, delete, pay or publish code fails until a person adds the `one-way-door-ok` label. The check reads who added the label and refuses bots. Edits to the checks themselves are a door too, so an agent cannot loosen its own checks.
  - `body`: the PR description needs a Proof section with a screenshot or video, a fenced block of real output, or a link to the run.
  - `selftest`: every rule must still catch its planted bad sample and pass its good one. CI runs this first, so a check that quietly stops catching fails the build.
  - `--all` and `--audit` give a baseline for a whole repo; `--json FILE` saves findings.
- `.proof/config.json`: per repo switches (`deploy_only`, thresholds, extra excludes, extra door patterns).
- `.github/workflows/proof-first.yml`: runs the four commands on every PR. It takes the checker and config from the default branch, so a PR cannot loosen the checks that judge it, and PR code is only read, never run. It uses `pull_request`, because GitHub blocks `pull_request_target` by default in public repos since 2 December 2026. When new code is pushed after a person added `one-way-door-ok` or `no-proof-needed`, the workflow takes the label off again, so approval always covers the code as it stands.
- `.github/workflows/fresh-review.yml`: Claude `/code-review` on every PR, off until the repo variable `FRESH_REVIEW` is `on` and the `CLAUDE_CODE_OAUTH_TOKEN` secret is set, so it spends nothing by default.
- PR template sections: Proof, Fresh review, One-way doors.
- `FEATURE_MAP.md` and the proof-first rules block in `AGENTS.md` or `CLAUDE.md`.

The checks read only lines a PR adds, so years of existing code do not turn every PR red. Old violations get fixed as lines are touched.

## Turning a correction into a check

1. Write the bad case as Champ would see it, and the fixed case.
2. Add both to `SAMPLES` in `kit/proof.py` (or `DOOR_SAMPLES`), then the rule.
3. `python3 kit/proof.py selftest` must pass. Break the rule on purpose once and see it fail.
4. Run `python3 kit/proof.py rules --all --root <repo> --json /tmp/x.json` on two real repos and read a sample of findings. Cut false alarms before shipping: a check that cries wolf gets ignored.
5. Add the case to `CLEAN_SAMPLES` or `MISSED_SAMPLES` too when a real false alarm or miss started it, so it can never come back.
6. Copy `kit/proof.py` into each repo's `.proof/` in the same PR series. Edits to `.proof/` need Champ's `one-way-door-ok` label, by design.

Rendered pages get the same rules in the browser: `visual-verify` `scripts/audit.py` fails on em and en dashes, section signs, pill or bold CTAs, logos on white boxes, short rules before eyebrows and narrow page columns.

## Limits worth saying out loud

- The pull request that first adds the kit checks itself with its own copy, because the default branch has none yet. From the next PR on, the checker comes from the default branch.
- A PR can still edit the workflow file itself. The trusted checker flags that edit for a person as long as the workflow still calls it; a PR that deletes the call shows up in the diff. Branch protection that requires the `proof` check, plus CODEOWNERS on `.github/workflows/` and `.proof/`, closes the rest. Both are settings only Champ changes.

- Agents that act with Champ's own GitHub token look like Champ. The label check stops bot accounts; for his own token it relies on the agent rules. The hard block for real sends belongs in the app (approval steps, allowlisted test recipients), and the feature maps say where those exist today.
- Branch protection decides whether a red check blocks a merge. Turning on "require status checks" for `proof-first` is a repo setting only Champ changes.
