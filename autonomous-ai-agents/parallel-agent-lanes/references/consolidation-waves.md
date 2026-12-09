# Consolidation waves

Run this when one repo holds more open PRs than one lane can carry green, or
when a repo already carries a consolidation PR and more PRs have landed on top
of it since. Containment proofs, migration renumbering, superseded-set tables
and close-with-reason text live in `stalled-repo-rescue` and
`release-integration-engineering`; this file covers only the wave mechanics.

## 1. Read the fleet before choosing the wave shape

```bash
gh pr list -R <repo> --state open --limit 60 \
  --json number,baseRefName,headRefName,isDraft,mergeable,updatedAt,statusCheckRollup
```

Three facts decide the shape:

| Fact | Consequence |
|---|---|
| PRs target two different bases (a main and a release/feature branch) | Two wave 1 branches and two PRs. Never retarget a PR to a base it was not written against. |
| Several heads form a stack (head A is an ancestor of head B) | Merge bottom-up: the root first, then its children, or the later merge re-applies the earlier diff. |
| An open PR is already fully contained in the base | Leave it out and say so with `git cherry -v` output, rather than merging a no-op that still conflicts. |

## 2. Wave 1

One worktree, one fresh branch off the default (or off the base the PRs target),
one draft PR.

Order inside the wave: **security and data-safety first, then fixes, then small
features, then grouped task branches, then chore and dependency bumps.** Security
goes first because later merges resolve conflicts in its favour when it is the
older side, and a security fix resolved away is the one outcome a green suite
will not catch.

After each group, run the repo's full typecheck, lint and test suite, not only at
the end. A group that goes red is a group to split, not to paper over.

The PR body carries a table with one row per source PR: included / already
contained / left out, plus the reason and the conflict note, and the final test
counts with the command that produced each. Source PRs are never closed by the
lane; closing them is the reviewer's act, done with the containment proof.

## 3. Wave 2

Cut the second worktree from wave 1's branch, not from the default:

```bash
git worktree add <scratch>/<repo>-w2 -b <repo>/v2b-<date> origin/<repo>/v2-<date>
```

Open its PR with base set to wave 1's branch, so the diff and the checks show
only wave 2. The body says it stacks on wave 1's PR number. Without that base
change the reviewer sees the whole fleet twice and cannot tell what wave 2 added.

Wave 2 must exclude anything wave 1 deliberately held out (a dependency bump
that broke install, a PR that redesigns a file another PR also redesigned): a
held item reappearing in wave 2 silently re-opens the decision wave 1 recorded.

## 4. Dependency bumps

- Include a bump only when its own CI was green and it is minor or patch.
- **Hold one toolchain major that breaks the install or the typecheck, and take
  the rest.** A linter that supports a narrower range than the language version
  the bump wants fails `npm ci` for the whole repo; pinning that single package
  back to the newest supported version lands the others. Record every held
  package and the exact peer-range reason in the report.
- Never loosen a strictness flag, drop a test, or widen a type to make a bump go
  green. That converts a dependency decision into a code-quality decision nobody
  reviewed.
- When two branches pin different versions of the same package, choose by
  advisory evidence and by which side's test suite passes, state which side
  should win, and expect the conflict in that one file when the branches meet.

## 5. Platform-shaped configuration

A config block written for one platform often cannot run anywhere else: a
resolver address that exists only inside one host's network, a base URL whose
trailing slash changes every proxied path. Prove such config in a container on
this machine with a hostname (not an IP) and with the trailing-slash variant
before claiming it works, and keep the platform's own behaviour unchanged when
you make it portable.

## 6. Close the loop

After the lane exits: parse `<lane>.out.json`, confirm the PRs exist with
`gh pr list -R <repo> --search head:<branch>`, then comment on every related
card with the PR URL, the test counts and what was left out. Then re-read the
subscription counter before deciding whether a wave 3 is affordable.
