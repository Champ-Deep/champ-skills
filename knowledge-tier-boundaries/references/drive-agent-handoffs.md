# Verify agent handoffs

For substantive work and corrections, apply the current local and Google Drive completion rule in the Celsus root CONTEXT.md. Keep real files outside the Drive mount, including an export of the latest relevant native file. Read the live Shared context guides by ID, not their local shortcut files. Check recent decisions and handoffs, use the scoped effort folder for approved working copies, and keep Celsus Cloud/context publisher-only. Never assume that another account can read an owner-only folder.

Preview by comparing the target listing with the intended changes. Treat `gog drive upload --dry-run` as potentially mutating: if it returns an ID, verify the parent and content before any retry. For binary or Markdown copies, download by ID into scratch and compare bytes, permissions and parent. Keep restricted sources local.

Check the actual account and publisher. Do not assume that a Workspace agent can see personal Drive or that `Shared context` and `Celsus Cloud` share a contract. Add a reviewed summary to the explicit allowlist and generated index, never the full evidence archive. Preview additions, changes and removals, run the safety scan and confirm the next build retains the summary. Keep the editable originals local.

If API access fails on macOS, compare file hashes and use `fileproviderctl evaluate` on the handoff and index. Check `isUploaded`, `isShared`, pending uploads and conflicts. These are provider reports, not independent verification of remote permissions or proof of a second agent's access. Never infer an empty directory from a failed listing. Ask the account owner to reauthorize before testing agent retrieval.
