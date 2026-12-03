# Pushing a stacked PR branch from a headless lane

- `git push --force-with-lease` is blocked as dangerous in headless runs. Get the commit message right before the first push, or add a fix commit instead of amending.
- Rebasing a stacked branch onto a base PR that was itself rebased (PR 202 merged main and renumbered its migration 0009 to 0017) rewrites every commit, so the next push to the open PR is a force push the lane cannot run. The PR then sits CONFLICTING with a stale body while the fixed head lives only in a worktree (PR 207: GitHub at 0af05f46, reviewed head d0e66bf7 local only).
- Decide the path before that rebase and put it on the merge-holder card:
  - A: Deep runs one command, `git -C <worktree> push --force-with-lease=<branch>:<old remote sha> origin <branch>`, then the lane rewrites the PR body to the new head.
  - B: the lane pushes a new `<branch>-r2` branch and opens a new draft PR with the full body; Deep closes the old PR as superseded.
- Check with `git merge-base --is-ancestor <remote sha> HEAD`: false means the push is a force push.
- A merge-holder card that names a migration number goes stale when the base PR renumbers it; comment the new number on the holder.
