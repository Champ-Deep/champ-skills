---
name: responsive-viewport-qa
description: "Use when a built page must be checked at phone, tablet and laptop sizes."
license: MIT
---

# Responsive Viewport QA

Closing gate for any page or component that ships to a browser. Agents tune the laptop view and leave phones broken; this skill makes the check mechanical: screenshot every viewport, read the shots, fix, re-shoot.

Two lanes. Use the first if its tools are connected, else the second.

## Lane A: Responsively MCP (side-by-side devices)

Needs the Responsively App 2.0 (the MCP server is built in; the 1.x cask has none). Server name `responsively` in the profile config, shipped disabled until the app is installed.

Tools: `get_app_state`, `navigate`, `list_devices`, `set_active_devices`, `screenshot` (one or all devices, JPEG, max 1000px wide), `read_page`, `click`, `type_text`.

1. `set_active_devices` to a phone, a tablet and a laptop (for example 375, 768, 1440 wide).
2. `navigate` to the dev server URL, then `screenshot` all devices.
3. Open every shot. List each defect per device: overflow, clipped text, overlapping blocks, tap targets under 44px, nav that does not collapse.
4. Open menus and modals with `click`, then `screenshot` again. Menus break most often.
5. Fix the code, reload, re-shoot only the failing devices.

## Lane B: Playwright screenshots (works today, no app)

```bash
for w in 375x812 768x1024 1440x900; do
  npx -y playwright screenshot --viewport-size=${w/x/,} --full-page "$URL" "qa-$w.png"
done
```

Run on the nvm node (`/Users/deep/.nvm/versions/node/v24.13.1/bin` first on PATH). Open each PNG with `vision_analyze` and list defects as in Lane A. Menus and hover states need the browser tools or a Playwright script; the CLI only captures the loaded state.

## Done means

- Every viewport screenshot was opened, not assumed.
- Each reported defect has a before shot and an after shot at the same width.
- The final pass has zero horizontal scroll at 375 wide (`document.documentElement.scrollWidth <= innerWidth`).
- Hand the shots to `visual-verify` for the brand and contrast gate; this skill only covers fit.

## Pitfalls

- Full-page screenshots hide sticky and fixed elements that overlap content; check the first viewport separately. Before scrolling or focusing anything at 375x812 and 390x844, hit-test each visible primary control's centre with `document.elementFromPoint` and confirm it is the control or a descendant. Use a coordinate tap for navigation and verify the destination question, not just its ID. A 44px button can still be under a floating guide, and a matching ID can still lead to unrelated sample content.
- Responsively screenshots are downscaled; zoom with a crop before judging small type.
- An element screenshot taller than the viewport comes back blank past the visible window when the app shell scrolls an inner container (Playwright `locator.screenshot()` cannot paint beyond it). The PNG has the full height, so size checks and DOM audits pass while the lower half is empty. Before reporting any capture, scan it for a solid band (every sampled pixel within a few levels of the background over 100px or more) and fail the run on a hit. Capture tall elements with a viewport taller than the element, or in scrolled segments.
- A per-issue element crop on a scroll-reveal page comes back blank when it is taken before the reveal fires (a `.rv{opacity:0}` block waits for IntersectionObserver plus a 0.6 s transition). Capture with `reduced_motion='reduce'` when the page honours it (`matchMedia('(prefers-reduced-motion: reduce)')` usually shows every block at once), or wait about 1.5 s after `scroll_into_view_if_needed()`. Then run the solid-band scan on every crop, not only tall ones: one evidence pack shipped a 1 KB all-white crop as the only proof of a heading typo.
- `vision_analyze` downscales a tall PNG and then reports text that is not there. For anything over about 1000px tall, crop it into 400px tiles and read each one, and settle presence or blankness with a pixel scan rather than the model's description.
- A page stylesheet in a single-bundle SPA is global. A shell or shared-control rule (`.app-shell .btn { min-height: 44px }`) placed in one page's CSS file changes every route. Put shell fixes in the shell stylesheet, disclose them as a shared change, and measure the existing routes at 375 on base and head builds (control sizes, page height, overflow) before claiming they are intact.
- A fix that works at 375 can break 768. Always re-shoot all widths after the last edit.
- Never exclude containers from the overflow walk, and gate on `document.documentElement.scrollWidth <= innerWidth`, not on a per-element rect walk. A table scroller (`overflow-x:auto`) that sits in a flex or grid parent without `min-width:0` grows to the table's width and widens the page, so a walk that skips `.cb-table-scroll` reports 0 overflow while the page scrolls sideways. Cross-check every full-page PNG: its pixel width must equal the viewport width (`sips -g pixelWidth`); a 726px-wide shot at 375 is page overflow.
- A screen gated by server flags that the test environment has off still needs its on-state shot. Fulfil the config endpoint (and the data it gates) with `page.route` against the real deployment, then shoot all widths; a unit test of the on-state is not a render.
- A deliberate scroll box is not exempt from fit checks. Inside a scrolling table, still measure (a) that identifiers (phone numbers, emails, ids, codes) render on one line, by counting distinct line tops from `Range.getClientRects()` on the cell, and (b) that the columns the screen exists to show are inside the scroller at 1440 wide. `overflow-wrap:anywhere` on table cells shrinks auto-layout columns to their tiniest min-content, which splits `+14158586273` mid-digit and pushes trailing columns (hit rate, samples) off a desktop viewport with no scroll cue.
- A row's action must be reachable at 375 without sideways scrolling. A list table whose only link to the record (an Open column) sits last renders it 300px off-screen inside the scroller at phone width, and every fit gate passes because the scroller owns the overflow. Make the primary cell (the record name) the link, or stack rows under 700px, and assert the link's `getBoundingClientRect().right <= innerWidth` at 375.
- Every tab row on the page gets the same phone treatment, not only the one a reviewer named. A tab row in an `overflow-x-auto` wrapper passes every fit gate while its last tab reads "Email v..." cut at the card edge with no scroll cue. Wrap it (`flex-wrap`) or show a visible scroll cue, and assert at 375 and 390 that each `[role=tab]` has `getBoundingClientRect().right <= ` its scroll wrapper's right edge.
- A phone action bar pinned with `position: fixed` can cover controls that scroll under it. Probe it the way a user reaches them: press Tab from the control before, and after each step read `document.elementFromPoint` at the focused control's centre (it must be the control, not the bar), then scroll the inner container to its end and repeat. Do not use Playwright `scrollIntoViewIfNeeded` as the probe: it parks a control behind the bar and reports it in view, while real Tab focus and a full scroll both clear it. If Tab focus does land under the bar, fix it with `scroll-padding-bottom` equal to the bar height on the scrolling container.
- The house no-orphan rule is a measured gate, not a CSS claim. For every visible `h1` and `main h2` at every gate width and every variant pairing, group its words by `Range.getClientRects()` top and fail when the last line holds one word. One studio build with no `text-wrap: balance` shipped "Which transfers / need a second / look?" in 40 of 45 pairings while its own 45-pairing gate passed. Ignore a literal `/` in the copy when splitting.
- "Keep the current layout as default" needs a parity probe against the original file: at 1440 and 390, read each header item's x, the H1 line breaks and the CTA box in both files and assert they match. A Tweaks button added to the header pushed the original right-edge label next to the logo, and no overflow, size or vision gate noticed.
- Run the one-line-identifier check on every table at every gate width, not only in scroll boxes. A `table-layout:fixed` table with a percent-width id column (`width:6%`) plus `overflow-wrap:break-word` on `td` passes `scrollWidth`, clipping and vision checks at 768 while every row id prints as "D" over "1". Walk each text node word by word with `Range.getClientRects()`, report any word whose rects sit on two line tops and whose break is not after `-` or `/`, and fix the column with `white-space:nowrap` or a `min-width` in ch.
