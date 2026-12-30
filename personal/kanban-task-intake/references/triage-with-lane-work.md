# A card in triage that already holds lane work

The auto-decomposer reads the card body only, never the comments. A triage card whose base, branch or scope was corrected in comments is split into children that restate the stale body, and the first child spawns within minutes and starts rebuilding work that already exists.

On a "routed to triage" notification, in this order:

1. Read `git status` and `git log -1` in the card's worktree. Uncommitted lane work is the thing to protect.
2. Run the lane's own gates (tsc, the touched test files) so the commit message can say what is red.
3. Commit by explicit path as a WIP commit that names what is not done, and push. An SSH remote that times out pushes fine over the URL: `git push https://github.com/<org>/<repo>.git <branch>`. Do not rewrite the lane's remote.
4. A `capability` block that says the lane could not attach files is a request to you: `hermes kanban attach <id> <path> --content-type <mime> --author default` from a normal shell, then `hermes kanban attachments <id>`.
5. Look at the attached files yourself and comment a numbered fix list on the card, written as instructions, before Deep sees the checkpoint.
6. Comment a pointer on each decomposer child, then archive them. They are parents of the root, so the root promotes to ready the moment the last one is archived.
   A child with `created_by` = the lane and assignee `default` is not decomposer noise: it is the lane handing you the backend gap. If you already built it, complete that child with the sha and contract in the summary (that releases the root) instead of archiving it; if not, it is your next piece of work.
7. Before that last archive: back up `kanban.db`, reset `block_recurrences` to 0 with the guarded update, and `hermes kanban assign <id> <lane>` (decomposition hands the root to `default`).
8. Write a `CURRENT STATE` section at the top of the body with `hermes kanban edit --body`: base, commit, worktree, next work, allowed stops. The body is what the next decomposer or worker reads.
9. Block the root once with the real question in the section 3 shape (`hermes kanban block <id> --kind needs_input "DECISION: ..."`), and check its priority clears the live desk floor so it is not shelved.

10. `hermes kanban block` refuses a card that is in `triage` ("cannot block"). Move it with the guarded update `update tasks set status='ready' where id=? and status='triage'` and run the block in the same shell command, so the dispatcher has no tick to spawn a worker in between.

11. Read the status back 60 s after parking, not straight away. On a triage decision card, `hermes kanban edit --body` followed by the guarded update to `blocked` was promoted to `ready` by the dispatcher 2 s later (events `promoted`, `skipped_nonspawnable`), which puts a decision in front of a worker. If it reads `ready`, shelve it with the CLI: `hermes kanban schedule <id> "SHELF: waiting for a desk slot (kanban_wip.py). Nothing was decided; it returns to Blocked when a slot frees."` That exact reason is what lets `kanban_wip.py` seat it again when a desk slot frees. Do not `block` it: with `block_recurrences` at 2 that sends it straight back to triage.

A passed review can land here too: a reviewer that ends with an OUTPUT REVIEW block for Deep counts as a repeat block and goes to triage instead of his desk. Nothing is wrong with the work. Rewrite `CURRENT STATE` to say built and reviewed, assign the card to the lane that acts on his answer, and re-block with the preview URL of a server that outlives the reviewer's run.

Why it matters: one Harbinger screens card looped block, shelf, triage for eight days with 847 uncommitted lines in its worktree while a decomposer child was already blocked on "the branch is checked out elsewhere".
