---
name: interactive-data-app-verification
description: Verify interactive HTML data apps by measuring the DOM.
---

# Interactive data app verification

A screenshot tells you something is wrong. Only the DOM tells you what. For an interactive
artefact a static screenshot is close to worthless: the animation may not have settled, the
tab you are looking at may not be the one the user opens first, and no number in the payload
tells you whether a single element rendered.

Use when building or shipping any single-file HTML tool with SVG layout, canvas, a data
payload inlined as JSON, filters, toggles or localStorage state. Triggers on "build me an
interactive graph", "make this dashboard clickable", "verify the graph", "the visualization
looks wrong", "add filters to this chart", or any deliverable that must be both correct and
beautiful.

Companion skills `link-graph-visualization` and `site-interlink-audit` produce the findings
and the picture. This one proves the artefact actually works.

## Build order

```
generate payload -> render -> drive it in Playwright -> measure geometry
   -> assert interactions change state -> screenshot every view and breakpoint
   -> LOOK at the images -> fix -> repeat until the assertions pass
```

Write the checker **before** polishing the visuals. Every defect below was invisible to a
screenshot and obvious to a measurement.

## What the checker must assert

**Rendered counts, not payload counts.** A treemap whose payload holds 154 sections may
correctly render 12 tiles after grouping. Derive the expected number rather than hardcoding
a figure that changes with the design.

**Geometry at three levels.** Overlaps between nodes; overlaps and out-of-bounds for elements
*inside* nodes (a percentage badge sitting on a section name passes a node-only check); and
the bounds of the whole group.

**That every promised choice exists and has the right effect.** For a guided flow, build an
independent checklist from the brief and buyer-facing copy: scene, accessible control name,
real options, and the visible consequence of each. In Playwright, assert the expected controls
and option labels before iterating; discovering what happens to exist in the DOM lets an
empty loop pass when a control is missing. Drive each option by label and assert its specific
output, including promised hold and exit states. Restore the starting selection and assert
its original output. For a data filter, compare rendered row counts or IDs before and after.
Capture the corrected non-default states as well as the opening view.

**That text direction is right.** CSS `direction:rtl` with `text-overflow:ellipsis`
truncates the *front* of a slug, which is the identifying part. Assert the first characters
are visible.

**That saved state persists and resets.** If the artefact writes to localStorage, assert
bytes were written, then clear it so the next run starts clean. If it also exports a filled
copy (a downloadable standalone HTML carrying the state), open the downloaded file in a fresh
context with storage denied and assert the state loads from the embedded payload.

**That gated controls refuse, then accept.** A control designed to block an action until a
condition holds must be asserted both ways: click it with the condition unmet and assert
nothing changed, satisfy the condition, click again, assert it changed. Drive gated inputs
with `.click()`, never `.check()`: Playwright's `.check()` treats a deliberate JS refusal as
an element failure and throws ("Clicking the checkbox did not change its state"), so the
error reports a working gate as a broken element.

**That anything on a timer leaves the user's state alone.** An auto-advancing carousel, ticker
or cycling showcase that writes through the app's shared selection path inherits every side
effect of a user click: a `history.pushState` per tick, remounting keyed children, collapsing
opened rows, stealing focus. Idle the page for two intervals with the pointer outside the
paused zone and assert `history.length` did not move. Then open a row, pick a non-default
option and focus a field in every section below the cycling element, idle two intervals again,
and assert each value and `document.activeElement` survived. A timer tick must use
`replaceState` (or no URL write) and must pause, or leave untouched, any region the user is
working in, not only the pills that drive it.

**That one user action writes exactly one history entry.** Radix-style tabs can fire
`onValueChange` on both pointer-down and focus, so a single click calls `pushState` twice with
the same URL and the first Back press does nothing visible. Assert `history.length` grew by
exactly 1 per click (never `>`, which hides the duplicate) and that one `go_back()` restores the
previous state. Fix it once in the shared URL writer: skip the push when the URL is unchanged.

## Layout defects that survive a screenshot

- **Every coordinate `NaN`.** One unassigned anchor (`n.fx` read but never written) collapses
  the entire layout while the container still looks plausible. Check geometry attributes for
  `NaN` early.
- **A CSS minimum silently overriding computed sizes.** `min-width:74px` on laid-out tiles
  overrides the calculated width, so small cells overflow into neighbours and produce
  thousands of overlaps from a layout that is correct in the model.
- **A colour helper returning `NaN`.** A blend function that assumes hex but is handed an
  `rgb()` string emits `#7f1d3aNaNNaNNaN`, the browser drops the declaration, and the element
  goes transparent. Accept every format the caller can produce, or normalise at the boundary.
- **Overlap as a force rather than a constraint.** Raising repulsion in a spring simulation to
  remove overlaps makes clusters re-collapse into their anchors. Resolve overlap in a
  deterministic post-pass, annealing the anchor pull to zero on the final passes.
- **Text tight enough to read as overlapping.** Measure the minimum gap between label boxes,
  not just the overlap count. Boxes under about 2px apart look broken even at zero overlap.
  Give the placement test a real gutter.

## Test the algorithm outside the browser first

Squarified treemaps, force layouts and label placers should be unit tested in plain Python
before being wired to a DOM. Debugging a layout algorithm through a headless browser is far
slower and reliably sends you to blame the CSS for a maths bug. Assert on the output: total
area covered, pairwise overlaps, every element inside the bounding box.

## Mobile is a different defect class

Run the contrast and tap-target audit at 1440, 1024 **and** 390. Small widths surface
problems the desktop pass is clean on: sub-44px tap targets, and iOS Safari zooming on any
input under 16px. Also add `:focus-visible` rings and a `prefers-reduced-motion` block;
both are machine-checked.

## Console errors: dedupe before reporting

Collect errors keyed by a prefix, not appended raw. One bad coordinate can emit hundreds of
identical SVG attribute errors that bury the actual result and make a single bug look
catastrophic. Report the deduplicated list.

## Screenshot every view, not just the default

An artefact with tabs ships one tab. Capture each tab, at each breakpoint, after its animation
settles, then open every image and critique it. A defect in the second tab is invisible in a
screenshot of the first.

## Guard what you fixed

A checker written once is not a fix. Add an assertion for each specific defect you repaired
(badge/name collision, legend occlusion, header overlap) so it cannot return silently, and
re-run the whole checker after each build.

## Contrast is a measurement, not an opinion

A vision pass contradicts itself on contrast: it flags tiles as failing, the palette gets
churned, it flags them again, and a computed-style measurement shows a 5.9:1 minimum that
passes AA in both light and dark. Settle every contrast question with the WCAG
relative-luminance formula run on computed styles, about fifteen lines inside a Playwright
evaluate: read `getComputedStyle(el).backgroundColor` and `.color`, convert each channel to
luminance, ratio = (L_light + .05) / (L_dark + .05), threshold 4.5:1 for normal text. Check
every color scheme the app ships. When the eye and the number disagree, the number wins;
never churn a palette on a screenshot's word.

Sequential ramps have a mid-tone band that fails with either ink. On text-carrying tiles
colored by a sequential scale (treemap, heatmap, choropleth legend chips), the middle steps
are too light for white text and too dark for near-black text, so they fail 4.5:1 both ways.
Either restrict text tiles to the ramp's extremes, darkest one or two steps take white ink and
the lightest take dark ink, or choose each tile's ink from its own measured luminance against
a fixed threshold. Never pick ink by a rank bucket: "top half gets white" fails the moment
the distribution skews.

## Headless probe when no driver is available

Copy the artefact to scratch, append a probe script, dump the DOM, regex the probe back out.

- The probe collects its assertions into one object and writes `JSON.stringify(obj)` into a
  `<pre id="probe">`; the harness matches `re.search(r'<pre id="probe">(.*?)</pre>', dump)`.
  Append the probe to the scratch copy, never to the deliverable: a probe left in the file
  ships to the client.
- Wait with `--virtual-time-budget=N`, not `--timeout=N`. `--dump-dom` returns as soon as the
  document loads when only `--timeout` is set, so the dump arrives with no probe element in it
  and the run looks like a silent failure rather than an early return.
- Under virtual time, CSS animations settle at their first frame: a `scaleY(0)` grow
  animation reports a zero-height bounding box for every bar while the layout is correct.
  Measure animated elements with `offsetHeight`/`offsetWidth`, which ignore transforms, and
  assert `animationName` separately if you need to know the motion exists at all.
- The dump proves state and geometry, never how the thing reads. If no screenshot was
  opened, report the visual pass as not run instead of implied by the clean probe.

## Pitfalls
- When the browser daemon is unreachable, fall back to a Playwright script (`chromium.launch()` + screenshot), or to the scratch-copy probe above when no driver is installed, rather than reporting the page unverified.

- **Never assert a `requestAnimationFrame` counter against an in-flight value.** A throttled or virtual frame loop stalls mid-count, so read the exact final string after the artefact's fallback timer has fired. If the artefact has no fallback timer writing the final value, that is a defect to fix in the build, not a flake to retry.

- **Do not report a render as verified on a clean audit alone.** Contrast clean means the
  maths passed, not that the picture reads.
- **Do not trust a vision pass on countable or measurable properties.** It miscounts,
  describes stale frames, and contradicts itself on contrast. Measure, then look.
- **Do not skip the looking step.** Reading the source or seeing an audit summary verifies
  nothing about how it reads.
- **Do not hardcode expected counts in the checker.** They drift with the design; derive them
  from the payload.
- **Deliver paths as `MEDIA:`** so they open, not as bare text.
- **No em dashes** in the artefact or the reply.
