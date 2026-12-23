# Carrying a UI PR off a dead stack onto main

Use when an approved UI PR is stacked on a base that never merged (the rep shell stack) and Deep rules "land it on main without the base".

## Before the cherry-pick

- Open a NEW branch off `origin/main` and a NEW draft PR. Leave the old PR, its base and its branch untouched: a headless lane cannot force-push, and the old head is the reviewed record.
- List what the PR touches that main does not have, before resolving anything: for each path in `git diff --name-only <base>...<head>`, run `git cat-file -e origin/main:<path>`. A file the PR only modifies and main lacks is a host that lives on the dead base. Drop that hunk, and drop any new component whose only mount point was that host, because it would land as dead code. Name every drop in the PR body with its reason.
- Check `package.json` on main before keeping a dependency hunk. A registry component's dependency may already be there at a newer version: take main's `package.json` and lockfile whole.
- A PR further up the same stack is not carried by default. Check its imports and its mount point against main first: when either exists only on the dead base, it needs its own ruling, not a quiet re-fit.

## Resolving

- Main's layout wins every conflict. Re-apply the PR's own hunks (`git diff <commit>^ <commit> -- <file>`) onto main's version of the file instead of picking a side of the conflict block, which drags the dead base's markup in with it.
- Approvals on main is two views. `PilotInbox` shows today's decisions by default and only `CampaignRecords` fetches `/review`. A filter prop (`?tag=`) therefore belongs to `CampaignRecords`: key that component on the filter, never `PilotInbox`, or a chip click remounts the inbox and bounces the reviewer back to today's decisions. Put the filter banner inside the records view too, since it is false on the decisions view.
- A chip row dropped next to a control in a non-wrapping flex row overlaps it at 390. Wrap the pair in its own `flex flex-wrap` box and prove it with a rectangle intersection check at 390, 768 and 1440, not by eye.

## Tests that move with it

- Keep only the cases that test the carried feature. Cases for the dead base's behaviour (its params, its pickers, its capability states) go, and the kept ones are pointed at main's params.
- A component test on main that counts `fetch` calls in order breaks as soon as a carried child adds its own reads. Stub the child's data client in that test (`vi.mock` the client module, keep the real component) so the parent's sequence stays the only one counted. Do not loosen the count.
- jsdom 31 computes an unresolved `var()` stroke or fill as `none`, so `toHaveStyle({ stroke: "var(--x)" })` fails on main while the element is right. Assert on the inline `style` attribute.
- After adapting, delete each carried wire once and require red (the filter param in the fetch, the prop the page passes down).

## Inline editors built on MultiSelect

- A `MultiSelect` mounted on demand (the tag editor behind a plus button) must mount with `defaultOpen`. Without it the editor appears closed: focus drops to BODY, the list sits at `opacity: 0` and inert, the closed trigger paints its placeholder span next to the input's, and the outside-click listener (only live while open) never fires, so an abandoned editor stays forever. Escape unmounts the editor, so send focus back to the opener yourself (a keydown capture on the wrapper plus a ref).
- `disabled={busy}` on the MultiSelect drops focus to BODY in Chromium during every save, while jsdom keeps it. Refocus the input when busy clears, and arm the jsdom test by blurring by hand mid-save behind a gated fetch.
- Once the editor dismisses on outside pointerdown, it swallows the next click on another row's opener when the open editor makes its row taller: pointerdown closes A, the rows below jump back up, mouseup lands off B, and B only takes focus. Measured 5 of 6 placements on `/campaigns` (B jumped 154 px at 1440). Walk "open row A, click row B's plus once, assert B's combobox is mounted" at 1440 and 390, with B both above and below A. jsdom has no layout, so a unit test cannot catch this. Fix without touching the primitive: in `onOpenChange(false)`, when `window.event?.type === "pointerdown"`, hide the editor with `invisible` (height kept) and unmount it on the next window `click` (capture), with a short timer after `pointerup`/`pointercancel` for presses that never click; Escape and Tab still close at once (PR 258, 17b00769, probe2 6 of 6). The unit test can still arm the deferral: after `pointerDown(body)` the combobox must still be mounted, after `click(body)` it must be gone and focus not on the plus.
- Prove editors with a keyboard-only walk (`page.keyboard` from Tab, print `document.activeElement` after each key). `locator.fill()` focuses the input itself and hides every one of these states.

## Proof without the dead base's fixture server

- `/Users/deep/.worktrees/t_769636a1/harbinger/.data/rv3.db` (user id and email `qa-seeded@example.test`) already has mailboxes with capacity, so the Overview queue renders real rows once drafts exist. Copy it, never open it in place. Seed drafts with a non-null `pilot_meta` or `/review` returns none.
- Drive the walk with the repo's own `playwright-core` (`createRequire(process.cwd() + "/package.json")` from a script outside the repo). Make every write step skip when its chip already exists, so a rerun after a selector fix does not fail on the first pass's data.
- The app shell scrolls inside itself, so `fullPage: true` captures one viewport. Take element screenshots of the changed section and let DOM measurements (overflow, tap targets, intersections) cover the rest. Say so in the PR.
- A vision read of a screenshot is a hypothesis. Settle each claim with a measurement before acting: "chips look unstyled" was true (computed background transparent), "table is clipped" was false (its wrapper scrolls).
- `FEATURE_MAP.md` on main is an unpadded table and the pre-commit hook's prettier re-pads every row on any touch, which collides with every other branch that adds a row. Restore the file from `origin/main`, insert only your row, commit that file without the hook and say so in the commit body.

## The glass Overview strips slotted buttons

A component that looks unstyled only on `/dashboard` is usually not the component. `adjustable-glass-dashboard.tsx` injects an unlayered `.gw-root button { border: 0; background: none }`, and unlayered CSS beats every Tailwind utility, so any button slotted into the Overview (Start intake, the Today tile, tag chips) loses its border and fill. Compare the computed style of the same component on another route before touching its classes. Never patch it with `!important` on the utility: the fix belongs in the reset's scope, and it changes how the whole Overview looks, so it is its own card.

The button rule is not the only leak. Every tag selector in that stylesheet reaches slotted content the same way: `.gw-root h1, h2, h3, p { margin: 0 }` zeroes every slotted `mt-1`/`mt-2` (11 elements on the Overview, so the intake helper text touches the Campaign label). Scope each tag reset with the same `:where(:not(.gw-slot *))` (it adds no specificity, so workspace controls are untouched), and write the brief and the probe against every tag rule in the block, not only the one a report named. Two probe traps: `getComputedStyle(el).font` reads an empty string in Chromium, so compare `fontFamily`, `fontSize`, `fontWeight`, `lineHeight` longhands; and simulate the base by rewriting the selectors inside the injected `<style>` element, not by appending the old rules, because an appended `.gw-root button` outranks the later `.gw-dock button` by order and invents diffs. Leave `:focus-visible` and `button:disabled` alone: the gw outline is the slot's only visible focus ring (the shadcn ring computes transparent there).
