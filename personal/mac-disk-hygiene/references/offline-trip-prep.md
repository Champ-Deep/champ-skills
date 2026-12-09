# Going offline: upload, verify, then clear

Use when Deep wants the Mac cleared and usable with no internet.

## Order
1. Measure first. Personal media is rarely the space: build dirs, Docker images, task workspaces and local models are.
2. Strip regenerable build dirs (node_modules, .next, .venv) only where no process has its cwd, and never follow a symlinked node_modules: it points into another clone.
3. Upload before any delete: clones through the apps-projects-backup pipeline (both roots, sequential), personal folders by copying into the Drive mount.
4. Hand Deep one Desktop file that asks per group and re-checks each item at run time. He runs it; the agent does not delete.

## Rules learned
- Drive upload proof: a file in the Drive for Desktop mount has no `com.google.drivefs.item-id#S` xattr until Drive holds it. Check that xattr per file before calling it uploaded; presence in the mount only means it is queued.
- Drive caches every copied file locally until uploaded, so free space drops by the upload size first. Pause copies below a free-space floor.
- Drive never syncs Office lock files (`~$name`), `.gsheet` pointers or the TV library database. Expect a small permanent pending set and keep those local.
- Hermes refuses a local model served below a 64,000 token context. Start llama-server with `-c 65536 -np 1`, and start Hermes with `-t terminal,file`; the default profile and `--safe-mode` both failed.
- A 27B Q4 model at 64K context on the 32 GB M1 Pro gave about 5 to 6 tokens per second and one Hermes turn took about 7 minutes. Plan on the browser chat UI, not the agent, unless a smaller model is tested.
- Loading that model grows swap by 10 to 15 GiB, which comes out of free disk until a reboot. Do not load it while uploads are running.
- Deleting a clone breaks every kanban card and linked worktree that points at it. Exclude clones referenced by open cards and parents of surviving worktrees from any delete list.
- backup.py prints the archive password to stdout. Discard stdout when running it from an agent and read the run log instead.
- A hermes state backup can fail silently into a `.partial` when the disk is nearly full. Check the newest archive is not a partial before trusting it.
