---
name: "visual-verify"
description: "Mandatory closing gate for anything visual. Renders the built output in a real browser, captures screenshots at multiple breakpoints and themes, runs a deterministic interface audit (contrast maths, tap targets, layout animation, accessible names, overflow, AI-slop tells), then requires the agent to LOOK at its own screenshots and critique them before reporting done. Use at the end of every frontend build, landing page, dashboard, artifact, one-pager, report, deck, or theme change. MANDATORY TRIGGER after frontend-design, ui-polish, landing-page, web-artifacts-builder, theme-factory, power-design, page-refresh, executive-one-pager, visual-report-builder, graphify, or any time HTML, a component, a chart, or a rendered document is produced. Also triggers on 'check my design', 'critique this page', 'review the UI', 'does this look right', 'screenshot it', 'audit the UI', 'is this accessible', 'test the responsive layout'."
---

# Visual Verify

Every design skill in circulation shares one defect: **it designs blind.** It writes rules into a file, the agent obeys them as prose, and nobody ever looks at the result. The rule "check contrast" gets read, agreed with, and never executed. The layout that collapses at 390px ships because nothing rendered it at 390px.

This skill closes that loop. It is not a rulebook. It is a **machine that renders, measures, and shows you the output**, and a protocol that forces you to actually look.

The order matters and is not negotiable:

```
build  →  audit (machines catch what eyes miss)
       →  screenshot (render at real breakpoints)
       →  LOOK (read the PNGs, judge them)
       →  fix
       →  re-run until clean
       →  only then report done
```

**A screenshot you did not open has verified nothing.** The single most common failure mode is running the script, seeing "captured 6 files", and reporting success. That is worse than not running it, because it manufactures false confidence.

---

## Setup

Both scripts need Playwright with Chromium. The interpreter on `PATH` is often NOT the
one that has it, so probe first and pick the winner rather than installing blind:

```bash
for p in "$(command -v python3)" /opt/anaconda3/bin/python3 /opt/homebrew/bin/python3 \
         /usr/bin/python3 "$HOME"/.hermes/*/bin/python* "$HOME"/.hermes/*/*/bin/python*; do
  [ -x "$p" ] && "$p" -c "import playwright" 2>/dev/null && { echo "USE=$p"; break; }
done
```

Then check the browser against that same interpreter:

```bash
<the-winner> -c "from playwright.sync_api import sync_playwright; sync_playwright().start().chromium.launch().close()" \
  2>/dev/null || playwright install chromium
```

Only install into a fresh environment if no interpreter probes clean. Re-running an
install against the PATH python while a working one already exists elsewhere just
repeats the same failure with a different interpreter.

**A second interpreter spawned from `execute_code` inherits the kernel's environment.**
Scripted probes (dash counts, behavior drives, fold measurements) run as a `python3` heredoc through `terminal`: a subprocess launched from `execute_code` resolves the kernel's own interpreter, which may not be the one that probes clean above, so a `ModuleNotFoundError: playwright` from there means wrong interpreter, not a missing install. When a probe must run from `execute_code` anyway, strip `PYTHONPATH`, `PYTHONHOME` and `VIRTUAL_ENV` from the child env (`env={k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV")}`), or the foreign Python resolves modules against the Hermes kernel's own site-packages and
fails on imports it demonstrably has installed. When a package probes clean under
`terminal` and still fails to import from `execute_code`, this leak is the first suspect,
not a missing install.

In sandboxes where Chromium is preinstalled, it is already on the path and no download is needed. When neither script's browser works, the one-shot fallback that still lets you LOOK is a headless Chrome screenshot fed to a vision call: `"<chrome>" --headless=new --disable-gpu --hide-scrollbars --window-size=1200,<full height> --virtual-time-budget=10000 --screenshot=out.png <file>` then `vision_analyze` on the PNG. Keep `--virtual-time-budget` in that line: without it the shutter can fire before webfonts and images finish loading, and the look pass then judges fallback typefaces and empty boxes instead of the build. Size the window tall enough to cover the whole page, or say plainly which sections the shot did not reach: a partial screenshot reported as a full check is the same false pass the gate exists to prevent. If a page must be served rather than opened as a file, start the static server as a background process in one call and run the audit or shoot script in a separate call: chaining `python3 -m http.server` and the Playwright script in one foreground command gets rejected as a long-lived process and runs neither. When you finish, kill that server by its PID and run `lsof -nP -iTCP:<port> -sTCP:LISTEN` before a handoff says "server stopped": an empty result is the only proof, because a background server outlives the call that started it, and one lane's "server stopped" left `http.server` listening for days. If a browser genuinely cannot be obtained, say so plainly, fall back to the manual checklist in `reference/critique-protocol.md`, and label the output **unverified**. Never silently skip the gate and imply it passed.

---

## Step 0: the dash count, before anything renders

Any generated HTML or vault write for Deep carries a hard zero em dash and en dash rule. Visual inspection cannot settle it (a dash inside a headline still looks fine), and it is a one-line machine check, so run it before the browser:

```bash
grep -c $'\xe2\x80[\x93\x94]' file.html   # literal UTF-8 dashes, must print 0
grep -c '—\|–' file.html       # numeric/named entities, must print 0
```

The byte pattern only catches raw UTF-8 dashes, and generated markup routinely emits the entity form (`—`) instead, which that grep counts as zero while the dash still renders on screen. Check both forms, fix every hit, then proceed. On a non-UTF-8 locale `grep` can abort on the very bytes you are counting with `illegal byte sequence` and print nothing or an error instead of `0`, so pin the locale for the run (`LC_ALL=C.UTF-8 grep -c $'\xe2\x80[\x93\x94]' file.html`) or count in Python (`text.count('—') + text.count('–') == 0`), and treat an errored grep as unverified rather than as a zero. When the page builds from source through a bundler, the file on disk holds escaped or split string literals, so a byte grep over the bundle can read zero while the rendered text still carries dashes: count in the browser instead, `document.body.innerText` after load, and require both counts to be zero. Put the check in the build script so the count gates the build rather than the review.

Run the `no-ai-slop` mechanical pre-check in the same gate when the vault is mounted: `python3 Other/Skills/no-ai-slop/slop_lint.py <file>` re-runs the dash count and adds banned words and stock phrases. It matters most on generated pages, where slop vocabulary sits inside JS data strings and template copy that the eye reads as ordinary content: prose saying "leverage" or "robust" passes every visual and contrast check while breaking the house writing rule. Fix hits before the browser runs, same as dashes, and treat lint hits inside quoted source material as that source's voice per the skill's own rule.

Then run Deep's design corrections as a check: `python3 scripts/proof.py check <file-or-folder>`. It is the same checker the repos run on every pull request (one file, standard library only, no browser), and it fails on em and en dashes, section sign tags, pill-shaped CTA buttons, bold CTA text, logos on a white box, a page capped in a narrow centered column, a short line before an eyebrow or label, the magnetic effect on three or more different buttons, slop words in copy, and Champ's 21 signs of AI slop wherever the code gives them away (rules named `slop-01-cream-background` to `slop-21-procedural`; the list is in `design/skills/design-director/references/ai-slop-signs.md`). It reads HTML, CSS, scripts, Markdown, Word, PowerPoint and Excel files, build output included. Anything else (a PDF, an image) prints NOT CHECKED and fails, so check the source the PDF came from. It must print `0 findings` before the browser runs. A page that scripts draw at run time hides signs from a read of its source: run `python3 scripts/audit.py page.html --save-dom drawn.html` and check `drawn.html` too. Then tick all 21 by eye on the picture, because no script can tell a made-up stat, an invented reviewer, a fake product screen, an invented logo or a dreamy AI photo. Put quoted source material in `<blockquote>` or `<q>` (a `>` line in Markdown): the slop word rule skips quotes, because a client's words are the client's voice. Dashes are still checked inside quotes; write them as commas or colons. When Deep corrects a page for something this check missed, follow the `correction-to-check` skill so the next page is checked for it too. This copy must match `engineering/proof-first/kit/proof.py` byte for byte; the kit's tests fail when it drifts.

When a build script generates HTML via a template literal, escaped quotes in the generated JS (e.g. `class=\"tick\"` inside a backtick template) can double-escape through tool writes and land verbatim in the output file, breaking the page with a SyntaxError that looks exactly like a runtime bug. Author generated JS strings as single-quoted literals (`'<span class="tick"></span>'`) so no escaping is needed, then extract the generated `<script>` block and `node --check` it before rendering. The same template-literal trap hits `\n` (use String.fromCharCode(10)) and regex backslashes (use `[.]` instead of `\.`).

## Step 0.5: did the requested change actually land?

A user reviewing your output can see at once that none of their requested changes
appeared, which means the report and the disk disagreed. Before reporting any edit
as done, grep the file on disk for the new value (a token name, the new class, the
string that must now be absent) and paste that hit. A tool call that returned
success is not proof the bytes are there, and a build that passes proves only
that the old code still compiles. For a change made in several places (a
replaced logo, a renamed section), grep the whole tree and show the count, not
one hit.

Behaviour keyed to elapsed time gets the same treatment one layer down. A
countdown, a time-burn nudge or a timeout cannot be reached by a screenshot or
by a click probe: the 28-minutes-in state of a 60-minute session does not exist
at load time, so the timing layer passes every ordinary gate while never having
been exercised. Require the build to ship a gated test hook (a `?test` flag
exposing the clock, so Deep's own page is untouched), drive it to a state past a
named threshold, and read the resulting text back from the DOM. When the hook
is absent, run the other steps and then write "timing unverified, no test hook"
in the report rather than letting a clean interaction probe stand as proof the
clock works.

A scene-by-scene story (stepper, "one scene per decision") gets a copy-to-control
check, because a probe that exercises every `<select>` it finds passes a scene that
has none. For each scene, assert in the DOM that a headline worded as a choice
("Choose", "Decide", "Select") has a control with at least two real options, that
every control or label the copy names ("choose 'Run it for me'") exists by that
text, and that every state the copy promises (a hold, an exit) is reachable. One
buyer journey passed its own gate with a dead "Run it for me" reference and a
"Choose which plants to watch" scene that offered no choice.

## Step 1: Audit: the machine pass

```bash
python3 scripts/audit.py <url-or-file> --width 1440
python3 scripts/audit.py <url-or-file> --width 390          # the one that actually breaks
python3 scripts/audit.py <url-or-file> --width 1440 --theme dark   # if dark mode ships
```

The audit runs the live page in Chromium and checks the **computed** styles, not the source. It catches:

| Class | What it measures |
|---|---|
| Contrast | Real text colour against its real composited background, including transparency stacking. Not the hex you intended, the pixel that renders. |
| Tap targets | Geometry of every interactive element. 44px floor on mobile, 24px on pointer. The prose-link exemption is not reliable: skip links, footer links and mono-styled inline links still FAIL at 390, so size the anchor itself (`display:flex; align-items:center; min-height:44px; min-width:44px`) rather than trusting the exemption. A `<summary>` disclosure handle is measured the same way and reports its bare text height, so give it `display:flex; align-items:center; min-height:44px` too or the sources block FAILs at 390. Hide a skip link from its own box: `top:0` plus `translateY(-120%)`, released on `:focus`, because an absolute top offset combined with a percentage transform leaves a visible sliver of the link painted at the top of the fold shot (the percentage resolves against the element's height, while the offset already pushed it down) even though the tap-target check measures it fine. Shipping a skip link also trips the focus-ring check, which fails the whole page the moment the stylesheet holds no visible focus indicator anywhere, so ship `:focus-visible{outline:2px solid var(--accent);outline-offset:3px}` in the first stylesheet rather than after that first FAIL. Target the bare pseudo-class, never `a:focus-visible`: an anchor-only rule still FAILs on a button or `<summary>`, which is the control most likely to be interactive. Checkboxes and radios are measured on the input element itself, not the label around it, so a 24px tick FAILs at 390: give the input the full hit box (`width:44px;height:44px;appearance:none`) and draw the smaller visual tick inside it with a background or inset shadow rather than shrinking the element. |
| Accessible names | Icon-only buttons, unlabelled inputs, missing alt, placeholder standing in for a label. The name check reads rendered text (`innerText`), so an interactive element whose text is not currently rendered (inside a closed `<details>`, a hidden panel) audits as unnamed however legible its text is once opened: `aria-label` is checked first, so put one on every link inside a disclosure widget, or open the disclosures before the audit run. |
| iOS zoom | Any `input`, `select` or `textarea` whose computed font-size is under 16px at a mobile width FAILs, because iOS Safari zooms the viewport on focus. Controls inherit the page's small text sizes, so ship `input,select,textarea{font-size:16px}` in the mobile stylesheet; checkboxes and radios carry that plus the 44px tap floor above. |
| Motion | Transitions on layout properties, `transition: all`, animation with no `prefers-reduced-motion` branch. |
| Layout integrity | Horizontal overflow with the culprit element named, flex children that cannot truncate. |
| Semantics | Missing title, missing or duplicated h1, skipped heading levels, blocked pinch zoom. Intrinsic image dimensions: an image CSS-sized only (`height` in a stylesheet, `width:auto`) still WARNs, so set `width`/`height` attributes from the asset's real pixel size read off the file. |
| Slop tells | Coloured side-stripe borders, gradient-clipped text, static glass, emoji in chrome, default fonts, three identical cards, leftover placeholder content, over-long measure. |

Severities: **FAIL** blocks delivery. **WARN** needs a reason to ignore. **INFO** is a nudge. The script exits 1 on any FAIL so it can gate a build.

**A cluster of ~1:1 contrast FAILs is the checker, not your design.** Chrome returns `color(srgb r g b / a)` for every `color-mix(...)` result, with 0-to-1 channels, and a `[\d.]+` regex reads those channels as 0-to-255, so every translucent colour in the page audits as near black at once: nav bars, text on dark bands and translucent backgrounds all FAIL at 1.0 to 2.8:1 together. `scripts/audit.py` scales `color(` channels by 255; if you run a vendored or plugin copy of the script, carry that fix. The same uniform ~1.4:1 cluster (sidebar, h1 and untouched shell included) appears on Tailwind v4 / shadcn apps whose tokens are `oklch(...)`: the regex cannot read oklch either. Re-measure by resolving each computed colour through a 1x1 canvas `fillStyle` plus `getImageData` and compositing backgrounds up the ancestor chain, then report those ratios. Prove the gate before you distort the palette.

**Sample contrast after a theme switch has settled, not during it.** Light/dark toggles on an app with CSS colour transitions mix the new background with the old foreground for a few hundred ms, so an immediate audit reports failures across correct nav and buttons. Wait for the transitions to end (`document.getAnimations().length === 0`, or a pause longer than the longest transition), then re-run the same audit before touching the palette: keep real failures, document the timing artifact, and never distort the design to satisfy a mid-transition reading. Capture the transition separately only when the animation itself is under review.

**A toast is a transient state, not the settled view.** After a form submit, assert the toast has dismissed before the settled screenshot, and take a separate capture while it shows when the toast is part of the requested flow. A toast covering a time or a row in a capture is not proof the underlying layout is broken.

**Audit the expanded mobile menu, not just its opener.** A 44px opener does not prove the Home anchor, theme toggle or close button inside the open menu meet the 44px floor. Open the menu at 390 and run the audit and a screenshot with it expanded. Record machine findings and confirmed visual defects beside each delivery screenshot, and name the hypotheses disproved by geometry so later passes do not repeat them.

**Chart text in the failure zone gets its ink from one computed value, not from a
step index.** A sequential palette assigns text by ramp position ("step 3 and above
use light ink"), and the same index resolves differently per theme: if dark theme's
step 3 sits near mid-luminance while light theme's step 3 is a pale tone, one rule
puts near-black on near-black in one theme and white on green in the other, at
ratios like 3.2:1 and 3.8:1. Never pick tile ink by index. Pick it by measuring:
compute the luminance of every palette step in every theme against both candidate
inks (ten lines of Python), keep whichever clears 4.5:1 for each step/theme cell,
and store the answer as one variable per step per theme (`--sink0..N` beside the
`--s0..N` swatches) so components reference `var(--sink${k})` instead of encoding
the threshold. Report the resulting ratio matrix with the fix. Two cells may land
below 4.5 if no ink clears them: either darken that palette step or drop the label
size to large-text, and say which.

**A `border-radius` probe on a visible leaf can be a measurement artifact, not a defect.** A repeated "not fully rounded" FAIL at 1.00:1-style ratios on pills and cards usually comes from sampling the antialiased corner of a rounded element against a background it does not own (a gradient band, a card edge). Settle it the same way as the contrast cluster: run the identical audit on a known-good reference page built on the same system, and if it fails the same checks, read the screenshot for the real verdict and record the checker limitation instead of squaring off the design.

**Re-run the vision pass after the fix and read what it says.** A critique run through an auxiliary vision call is only trusted when the same question, asked again on the fixed build, comes back with the named defects gone. If the second pass reports a new break (a diagram clipped at the right edge, a label cut off), treat it as a fresh hypothesis: confirm against a geometry probe (`scrollWidth` of the container, `getBoundingClientRect().right`) and, where the claim is about a component in isolation, shoot that element (`locator(selector).screenshot()`) rather than the full-page crop.

A headline cut by the header, a body font that reads all-caps and a value touching its pill border are claims about computed values, so settle them in the same probe run: the fixed nav's `getBoundingClientRect().bottom` against the headline's `top` (padding, not font size, fixes the first), `getComputedStyle(el).textTransform` plus `fontFamily` against what the component intends (the second is usually one broad descendant selector leaking into unrelated components, so restore the component's own family and casing in a scoped override rather than editing the shared rule), and `scrollWidth` against `clientWidth` across the suspect subtrees for the third, where a zero count disproves the whole family of "tight to the edge" claims at once.

**A vision pass states colours, asset identities and geometry as fact and is often
wrong. Probe its factual claims, not just its geometric ones.** An art-directed
read of a panel will assert "white text on the orange background, low contrast"
on a panel that ships ink text, name the wrong logo, or report an overlap that
rect coordinates show is clear. Probe them instead of re-reading the frame: colour claims against `getComputedStyle`, asset claims against the element's `src`, text claims (a chip's label, a status word, a column heading) against `textContent`, because at small rendered sizes a downsampled shot makes label text unreadable and the pass then reports plausible labels the page never prints, and overlap, clipping and alignment claims against bounding boxes (`getBoundingClientRect().right > innerWidth + 1`, `scrollHeight` vs `clientHeight`, both columns' `top`). Theme-identity claims go to the root, `document.documentElement.getAttribute('data-theme')` plus one computed var on the body: an intentionally dark hero card inside a light page reads to the pass as a broken toggle or unapplied tokens when the page is behaving exactly as designed, and a reported typo or misspelling belongs to `textContent` for the same reason: a downsampled shot invents letter errors the source does not contain, so grep the string before spending a fix round on a misspelling that is not there. Ask the next pass about the region the element actually lives in rather than re-reading the same crop; the crop's own edge is the usual culprit when a vision claim names a clipped or missing element.
Keep only what the probe confirms, and name the disproved claims in the
report. Geometric claims from a downsampled full-page capture are the weak case;
a colour or identity claim is weaker still, because the model reads the design
expectation, not the pixel. Treating the critique as fact spends a fix round on a
defect that was never there.

**A whole-page computed contrast sweep settles every colour claim at once, and it
runs on the shipped file.** When a vision pass lists contrast or colour problems
("low contrast", "unreadable on black", "near-zero contrast pills"), do not
spot-check the named elements: walk every element that owns a text node on the
final file, composite each one's colour stack up to its first opaque background,
and report every ratio under the WCAG floor for its size and weight, light and
dark. One sweep is cheaper than N spot-checks and settles both directions: it
names the elements that genuinely fail, and it disproves the rest of the list.
A clean sweep plus a real vision finding means the finding is about hierarchy,
crowding or tone rather than legibility, so fix it there instead of touching the
palette. Note that a sweep of computed styles still cannot judge a page's
typography or hierarchy: a legible page can still fail the five-second test, and
that half of the critique stays with the eye.

**A composite of image assets gets a fabricated punch list, and the single asset is
the only probe.** When the deliverable is a set of exported PNGs (a profile grid, a
contact sheet, an ad tile set) there is no DOM to measure, so an open "critique this
as an art director" prompt run over the composite invents per-asset defects: overlay
text reported illegible on every tile when each tile read alone is legible, subjects
reported cropped out of frames that contain them, artefacts blamed on photos the
prompt never resolved. Treat that critique as a hypothesis list and settle each claim
by opening the one asset at full size and asking a narrow literal question: what text
is present exactly, what sits directly behind it, does the frame cut anything. Keep
only what the per-asset read confirms, report which claims it disproved, and open
every type tile plus a sample of the photo tiles rather than judging the set from the
grid shot. A literal question is answerable from pixels; an evaluative one invites
the model to supply the answer.

**The inverse failure is the all-clear.** Asked a yes/no ("any text overlapping here?") across a
batch of pages, a vision pass returns a uniform "No" for every page whatever the pixels show,
because a negative is the cheap answer to a yes/no and nothing forces the model to look. Ask for
the literal inventory instead: what sits directly behind this line of text, what this caption's
box touches, read the words on this line and name what they run into. Cross-check the answer
against a deterministic count wherever the source allows one: a bullet list that must match its
approved source counts 4 against 6 in a single `grep -c`, as does a dash count or an element
count. Treat an all-clear on the first pass as the trigger to re-ask with a literal question,
never as a green gate: the defects a second pass then finds were found by the question, since
the page did not change between the two.

**A gesture's target in drawn art is computed from the source, not read off the PNG.** Pointing, gaze and arrow direction are the joke or the message in a meme or diagram, and a vision pass will "confirm" a closed pointing loop that the geometry breaks: one Life of Champions build capped every arm at 150 px, so the long point (right figure to left figure) ended at x 588, inside the centre figure's column (445 to 635) and 263 px short of its target, while three of five neutral vision reads named the centre figure. For every drawn pointer, compute the fingertip from the build's own coordinates and assert it lies outside every non-target figure's column and within about 40 px of the target's body. Put the assert in the export script.

**A hotspot over artwork is graded against the art it names, not against the card it
opens.** A hit-target battery that only asserts "clicking X opens X's card" stays green
while every box sits above its subject, because placement was never asserted. Convert
the subject's art coordinate through the container's rendered scale, `elementFromPoint`
the result and require that hotspot's own label, at every shipping width. When you are
reviewing a build whose source you did not write, there are no source coordinates, so
measure subjects with a labelled ruler overlaid on an upscaled crop of the raw asset
and treat each read as a hypothesis the probe settles. Full recipe:
[artwork-hit-target-audit.md](references/artwork-hit-target-audit.md).

**A zoom crop of a raster is graded by its upscale factor, not by eye on a 1x shot.** A detail card that shows 72 art px in a 358 CSS px box is 5x CSS and 10x device px at DPR 2, and it reads soft however clean the card chrome is; a crisp vector prop drawn over that crop then exposes the style split. For every crop, compute `rendered width / viewBox width` at each shipping width and require it at or under 2x CSS, or supply a higher-resolution source for that region. Do not add a vector overlay to a raster scene unless it is ink-outlined and washed to match. One ranch guide v4 shipped Dapo at 5x and the mat at 3.2x after its v3 review had already flagged 3x crops as soft.

**An exported image is checked for the size the brief states.** `locator.screenshot()` on an SVG captures its CSS box, not its viewBox, so a 1080 viewBox inside a card column exports at the column width with the card's border and rounded corners baked in. One Life of Champions export.py rendered at a 1080 viewport and still wrote 480 by 479 and 480 by 480 PNGs with white corners, while the brief listed both as 1080 by 1080. After every export, open the file with PIL and assert `im.size` equals the stated size and that each corner pixel is the art's own background colour.

**Transparent chrome over content audits against the wrong ground, too.** A fixed nav that is clear at the top of the page, or any element sitting on a gradient band, gets composited against the body colour instead of what actually renders behind it, so it FAILs at ratios like 1.1, 1.7 and 2.4 while the page is fine. Before touching the palette, compute the ratio by hand: the element's text colour against the ground colour it actually sits on (the hero's own colour, not the body), and when that ground is a gradient, against every stop in it, taking the worst. White body copy can clear 4.5:1 over a band's dark end and genuinely fail over its light end, and that split decides the fix: a genuine worst-stop failure moves the band to a dark ground (the same dark warmth, no desaturation), while an artifact that passes on every stop gets an opaque ground a machine can composite (a solid `background-color` under the gradient, an opaque scrolled state) or is recorded as a known checker limitation. Real luminance maths in about ten lines of Python settles which case each FAIL is. Report FAILs you leave standing as measured passes with their worst-stop ratios, never as ignored.

**Text over a moving scene cannot be audited from computed styles or one frame.** When the backdrop is an animated canvas, video or drifting layer, the computed-style ratio is read against whatever that element declares, not against the pixels the text sits on a moment later. Measure it on pixels: set the text colour to transparent on a copy of the page, capture a burst of frames while the scene moves (eight frames covers a fish swim cycle), and for each text box take the worst distance between its text colour and every pixel behind it across the burst. Fixed chrome that intersects the text region (a dock, a sticky banner, the fold) corrupts that measurement, so hide the fixed overlays and grow the viewport to the section's height before the burst, or the dock is what you end up grading. Report the worst per-element ratio with the element named, and sample the elements the eye actually reads: a visually hidden line must be recorded as unsampled rather than inherited from a breakpoint where it is visible.

**A frame-rate claim needs an A/B against the same scene paused.** Counting `requestAnimationFrame` ticks while a feature plays only measures the harness: an unfocused, occluded or headless window throttles rAF and returns the same tick count with the feature paused as with it running. Take the count both ways before reporting any frame or animation cost; equal counts mean no perf conclusion is available, and the honest report says the frame rate was not measurable here rather than quoting the number.

**A brand accent is graded at the size it is set at, not the size of the thing it sits
inside.** A `%` or unit suffix in accent inside a 30px numeral is its own smaller text run,
and an 18px bold label on an accent band is bold text under the 18.66px large-text floor,
so both are held to 4.5:1 while the numeral and the band around them pass. Decide which
lever moves before touching the palette: raise the run past the large-text threshold
(24px normal, 18.66px bold) when it is display type, or move its colour one step to the
darker brand ink when it is small. A miss by a hair (30px bold accent on white at 2.99:1
against the 3:1 large-text floor) is a real fail, not a rounding artifact, so measure the
accent run itself and report its own computed px and ratio with the fix.

**Prove which app is listening before you shoot it.** A dev server or other project can own loopback while your server owns the wildcard interface, so `localhost:<port>` renders a completely different app that passes every visual check with the wrong content. Run `lsof -nP -iTCP:<port> -sTCP:LISTEN`, then grep the fetched HTML for a string only your build contains, and drive the LAN address when loopback is contested. A green gate run against the wrong app is the one failure that produces no symptom at all. When the server is serving your own artifact, strengthen the grep to a byte comparison: fetch the URL and require the body to equal the file on disk, because one matching string proves the content while byte identity proves it is the exact artifact you tested.

**An isolated component shot must come from the page it ships on, not a test harness.** A
component preview routed through one query parameter hides whatever that param drives (the
price plan, the option set), so every card in a multi-card component shoots identically and
its card-specific fields audit as present when they were never rendered. Load the real
production route, drive the state (plan buttons, open accordion), and assert the state
signal: an accordion panel's `maxHeight` greater than zero, and visible plan name and price
drawn from a log the render wrote. A harness render is also where layout rules get tested in
isolation and pass while the page's grid stretches the same element into a different shape.

**For an async component, drive the flow and shoot each state separately.** An idle screenshot of a search box that morphs into a thinking orb proves nothing about the states that matter: the tools default to the load state, and a defect that exists only during the animation disappears the moment it finishes. Drive the real interaction (type, submit, wait for the async work), capture idle, mid-flight and settled states as separate PNGs, assert the state from a DOM signal (a phase attribute, an element mount) rather than a sleep, and check the console for errors each state produced. This is the multi-state requirement above applied to one component rather than a whole page.

**Keep strict CSP intact when browser assertions fail.** A QA-driver mismatch is not an application defect. Use locator assertions instead of CSP-blocked string evaluation, and cross-check disabled options against the DOM property. Procedure: [browser assertions](references/browser-assertions.md).

**Disambiguate same-tag elements before scripting an interaction.** Once a page ships two `<canvas>` elements (a search orb and a globe) or several buttons sharing a class, a bare selector drives whichever one DOM order puts first, and the focus, keyboard or click test silently exercises the wrong element while reporting green. Select on a distinguishing attribute (`canvas[tabindex]`), and assert an observable consequence (caption text changed, route opened) rather than the focus move alone, since a page can hold focus somewhere other than the element you asked for.

**A zero-match selector is a wrong selector, not a missing control, until the rendered DOM says otherwise.** Controls the page's script builds exist only after load, and an attribute remembered from the source may never reach the DOM, so a probe driven by a guessed selector (`[data-score]` against buttons that ship as `.seg-btn` created in JS) returns 0 matches and reads as "this page ships no interactive controls": a false negative that lets a dead or untested feature pass the gate. Before concluding a control is absent, enumerate what the loaded page actually has (`document.querySelectorAll('button, [role=button]')` and print the class/attr list), then re-drive with a selector taken from that listing, and require a non-zero count in the assertion output so a guess can never masquerade as a clean result.

**An observer on the animated element itself can be the reason it never reveals.** A reveal whose start state is `transform: scaleX(0)` or `translateX(-100%)` collapses to zero width at the very moment the observer is set up, and a zero-area target reports a ratio of 0 forever, so the class that completes it never lands and the bar stays a stub while the scroll pass, the console and the audit all read green. Observe a wrapper that has real size (`el.parentElement`) and have the callback add the class to the animated children instead of observing them directly. Count the stuck elements after a full scroll pass (`.anim:not(.in)`) and require zero: the count is what proves the reveal driver ran, where a screenshot of one section cannot.

**A grid that pairs a row label with a positioned bar breaks silently at auto-placement.** When the label is emitted without an explicit track and the bar carries `grid-column: a / b`, the label goes into the implicit row the bar left open, so every label after the first sits beside the wrong bar, and the mismatch grows downward while the CSS validates and nothing overflows. Pin both cells: `grid-area: <row>/1` for the label and `grid-area: <row>/<colStart>/auto/<colEnd+1>` for the bar, then assert alignment by measurement (`|label.centerY - bar.centerY| < 14` for every row). A label column sized to `230px` also forces wrapped two-line labels, which makes rows unequal heights, so give it enough width for `white-space: nowrap` and let the track absorb it.

**Re-run the audit in each state the flow can reach, not only the load state.** A default-page audit of a multi-step app measures only its empty state, and every control that renders after an interaction (a mapping select populated from the uploaded file, the remove chip that appears once a chip exists) is absent from the default DOM, so the audit reports clean while an undersized or unlabelled control sits one click away. Drive the flow to each state that ships controls (uploaded, configured, results, signed in) and run the audit plus a shoot at that state. States nobody screenshots are states nobody audits, and the interactive states are exactly where the touch-target and labelling FAILs hide. With dozens of states (every tab times every theme times every width), drive the checks in one browser session behind a loop instead of one CLI launch per state: a process spawn per state is slow enough to trim the run back to the default state, and the default state is the one place the FAILs are not. Report the state count beside the assertion count so the coverage can be checked.

**A "never visible" rule is a whole-page claim, not a component claim.** When an acceptance line says a value (phone numbers, jids, row ids) must never be visible, sanitising it in the new component is half the job: grep every render of the same source field (`sender_name`, the raw id) across the page, sanitise it in the shared data layer once, and run the text scan on `document.body.innerText` after expanding every row, panel and tab that can show it. A probe that scans only the rest state passes while the expanded row two lines under the clean chip prints the number.

**A palette restriction is a whole-page claim too.** When a theme variant promises "only black, white and greys" (or "gold only on the logo and hairline"), asserting the computed colours of four named elements (body, nav, first card, button) proves those four. Sweep every rendered element plus its `::before`/`::after`: `background-color`, `color` on elements that own text nodes, and each border side whose width is non-zero, resolve each through a 1x1 canvas, and list every value with chroma (max channel minus min channel above 6) that is not the allowed accent. A warm logo plate set by an unrelated rule (`.footer .footer-brand{background:#F7F3EA}`) survived a 48-assert mono gate this way. A computed `tr` border that a collapsed cell border overrides is not painted, so confirm a sweep hit on a table row against the screenshot before calling it a defect.

**Test a deep link warm as well as cold.** A `#app/<id>` link checked only on page load proves nothing about the common case: the target window is already open and the item was created after its list loaded (a chat card or an agent's approve link). A handler that only re-marks the cached list then shows "not found" for an item that exists. Open the window first, create the item through the fixture, set `location.hash`, and assert the row is outlined, focused and counted in the badge. Only report not-found after a fresh fetch.

**A print rule for `<details>` is proven by PDF text, not by the CSS diff.** `@media print{details{display:block} details>*{display:block}}` does nothing in current Chromium: closed disclosure content is hidden through `::details-content` (content-visibility), so a printed question sheet or sources list stays collapsed. Use `@media print{details::details-content{content-visibility:visible;display:block}}` (or set `open` on `beforeprint`), then `page.emulate_media(media="print")`, `page.pdf()`, and assert a line from inside each disclosure is in the PDF text.

**A panel fed by a local service is tested against that service's own source, not a stub the builder wrote.** A builder who stubs `/state` from the same assumptions as the page proves only that the page agrees with itself: a strict shape check passed every stubbed case and still printed "not running" against the real server, because the server's initial state ships an empty `advice: {}` and an `err` string before its first model answer. Read the server code for the state it returns at start, when a dependency fails, and after a good cycle, replay those three shapes through a real HTTP listener on the real port (not `page.route`, which skips CORS), and assert the panel shows the server's status and error text in each. "Not running" belongs to a failed fetch only.

**Drive the recovery, not only the failure.** An error or not-found notice proves the bad state renders; it says nothing about leaving it. A loader that fills the list but never clears its own message area leaves "did not load. Try again" above a full list after the retry succeeds, and a stale "not found" above the row a later link found. After every error state you test, press its retry (or follow a good link) and assert the notice count in that message area is zero.

**An edge fade on a scroll strip must not cover the focused child.** A `mask-image` or pseudo-element fade over an `overflow-x` strip also fades every child that sits inside it, including the one keyboard focus just landed on: Chromium only scrolls a focused child that is already inside the scrollport, so `scroll-padding` does not move it out of a 64px fade, and one phone rhythm strip showed a focused bar and its ring at 22 to 56% opacity. Tab through the whole strip and, for each focused child, compute the mask alpha at the child's edges from the fade widths, requiring 1.0 (or drop the mask with `.strip:has(:focus-visible) { mask-image: none; }`). A pixel diff and a 'Tab reached all N' count both pass while the ring is faded.

**Prove an interactive component by driving the real interaction, then reading computed state, not pixels.** A screenshot of a slider, compare handle or hover-driven reveal at rest shows the default state and nothing else. Drive it (mouse coordinates from the element's own bounding box, `scrollIntoView` with instant scroll before the move, the range input's `value`, a tap on one side of a split), then read the state signal: the custom property (`--p`), the `clip-path` it drives, and the element under the pointer (`document.elementFromPoint` or the pane whose click handler fired). Two traps: a smooth-scroll still animating when the pointer moves leaves the pointer outside the element and `pointerleave` resets the state, so force `scrollBehavior = 'auto'` first; and a state asserted from a `locator` bounding box taken during the scroll has the same stale-coordinate problem. Probe `pointerdown` targets by click, not by proximity: a pane claiming the right half must actually receive the click that lands there.

A clean audit is **necessary, not sufficient.** It cannot tell you the page is ugly, the hierarchy is flat, or the hero says nothing. That is Step 3.

---

## Step 2: Shoot: render at real sizes

```bash
python3 scripts/shoot.py <url-or-file> --out .verify --widths 390,834,1440 --themes light,dark
```

Captures above-the-fold and full-page at each width and theme, at 2x scale, with mobile emulation and touch below 700px. It waits for fonts and network idle, and reports any console errors, which are defects regardless of how the page looks.

When your own capture script scrolls to each section before shooting, force instant scrolling first (`html{scroll-behavior:auto!important}` injected, or `scrollTo({top, behavior:'instant'})`) and pause before the shutter: a shot taken mid smooth-scroll lands wherever the animation happens to be, and the screenshot then gets blamed on the page for content it never framed. The same reset applies to a shot labelled top or above-the-fold: a capture helper that reuses one page across interactions (opening a disclosure, driving a tab) frames wherever the last interaction left the page, so scroll to top before every top capture or shoot from a freshly loaded page, and never read the fold from a page that has already been scrolled.

**A chat widget shot standalone is shot without the host's theme.** An inline
`::preview{file="..."}` widget receives `--foreground`, `--muted-foreground`,
`--accent`, `--border` and `--card` from the host app at runtime, so opening the
file headless leaves those vars undefined: text falls back to the browser default
and the frame paints on a ground the app never uses. Judge structure, alignment,
wrapping and overflow from that shot, and never report colour or contrast from it,
because those pixels are not what anyone will see. For colour either write the
declarations with fallbacks (`var(--foreground, #111)`) so the shot is honest, or
probe `getComputedStyle` with the vars injected, and say which you did.

Useful flags:

- `--reduced-motion` also captures the `prefers-reduced-motion: reduce` variant. Use it whenever the expressive tier is in play: the reduced version is what most conservative users actually see, and it is usually the one nobody checked. Treat it as a separate implementation surface, not a frozen default: a control hidden until an interaction (an email row that appears after file choose) still fires its native form submit in that state, so state-only bugs such as a field value leaking into a URL query live here and nowhere else. Screenshot it and probe its flows, not just the animated default.
- `--selector "[data-loaded]"` waits for a real readiness signal instead of guessing at a timeout.
- `--wait 2000` for pages with slow entrance choreography.
- `scripts/offline-check.py <target>` proves a local-only claim: it runs the page with the browser offline and exits 1 on any external request, console error or storage write. Pass a local file as `file:///abs/path`; a bare filesystem path is rejected as an invalid URL. Run it on every artifact that promises no CDN, no remote fonts and no telemetry, and on anything delivered as a single file that must open from disk.

For a non-web deliverable (PDF, PPTX, DOCX, poster, chart image), you still shoot it: convert a page to PNG and read that. Rendering a slide to an image and looking at it catches overflowing text boxes and clipped charts that no amount of reading the source will.

```bash
pdftoppm -png -r 110 deck.pdf .verify/page      # PDFs
soffice --headless --convert-to pdf deck.pptx   # decks, then pdftoppm
```

When poppler is absent, render the PDF in-process instead of installing anything:
`pymupdf.open(path)[i].get_pixmap(dpi=90).save(f"page-{i+1}.png")`. For a multi-page
document, tile the pages into one contact sheet with PIL (three columns, grey gutters) so a
single vision call sweeps the whole file, then take the per-page verdicts from the
individual page PNGs: at 90 dpi a sheet is a navigation aid, not evidence, and a page that
reads clean in the grid can still carry text touching its trim.

---

## Step 3: Look: the part that gets skipped

**Read every PNG with the Read tool.** You have vision. Use it. Then critique against the protocol.

When the look pass runs through an auxiliary vision call instead of your own eyes (a batch too large for one context, a non-vision model, a fan-out to subagents), the prompt decides the yield. Prime a role and a cap: *"Critique as an art director for <this product's category>. Name the three most damaging problems, each naming the element and the specific change, five sentences max."* An open-ended "describe this screen" returns an inventory of what is on the screen and no punch list. Then re-run the identical prompt after the fix round and check each named defect is gone: the same question twice turns the before/after into a mechanical comparison instead of a judgement call.

**A punch list mixes two defect classes; the audit only covers one, so sort before you fix.** A vision round reports a button labelled for the wrong product, a metadata line that contradicts the CTA beside it, a heading that repeats a word the lockup already carries, and low-contrast secondary text in the same list. The contrast half is measured, and `audit.py` already settled it (0 FAIL means it is a size or hierarchy judgement, answer in type, not palette). The label and content half is a CONTENT defect: no computed style is wrong, so re-running the audit will never catch it and a "verified, audit clean" line ships it. Fix the semantic rows in the source and rebuild, then state in the report which findings came from the machine and which from the read.

**Partial coverage must be reported as partial.** When the look pass opened only the fold shots and read the full-page shot through an auxiliary vision call, say so: name the sections below the fold as vision-read-not-opened rather than folding them into "verified at 1440 and 390". The honest alternative under time pressure is to open the full-page PNG in bands (region reads at 2x coordinates), which is one batched call.

**A critique recommends; the brief decides.** A vision round routinely advises deleting the category tags on every row or truncating dense body copy to one line. Body copy fixed by the brief stays verbatim: answer density with typography (line-height, a bold lead-in, spacing between title and body), not truncation. A component's signature features (its badges, its reset control) stay too unless Deep asked to drop them; tune their weight instead, a heavy control compacted and right-aligned rather than removed. Record which suggestions you declined and why in the report: changing what the deliverable says because a critic found it dense is scope drift with nobody available to approve it mid-round.

**Film frames get the same literal question.** A contact sheet of extracted stills is judged the way a component grid is: ask what text is present exactly, which column or value is visible, what the caption box sits on top of, rather than "is this clean", and open any frame the sheet showed as dense at full size before calling it legible. A subtitle box overlapping the last visible row and a row cut by the frame edge both read as "fine" under an evaluative prompt.

**A set too large to open yourself still has to be opened. Past about eight PNGs the look pass outgrows one context, so fan it out: parallel vision subagents, one per batch of up to eight shots, each returning defects as shot / element / observation / fix / severity plus its swap and accessory test and the filenames it actually opened, so a batch reviewed partially reports as partial, then you merge the findings and fix. The fold shots stay yours: a subagent's summary of a screenshot is not a screenshot.

**One tall full-page capture is not readable either.** At 2x a 6000px page comes back as a thumbnail in which a misaligned divider and a clipped caption are both invisible, and the vision model will report the section that happens to be centred while missing the one at the seam. Slice the full-page shot into bands and judge each separately, naming which section it covers so every defect stays addressable:

```bash
python3 -c "
from PIL import Image
im = Image.open('.verify/full-1440.png'); W, H = im.size
for i, y in enumerate(range(0, H, 1500)):
    im.crop((0, y, W, min(H, y + 1500))).save(f'.verify/band-{i}.png')"
```

You can read the bands without cutting files to disk: call `vision_analyze` on the full-page PNG with `region=[x1,y1,x2,y2]` per band, batched in parallel, each prompt naming the section its band covers. The region is in ORIGINAL image pixel coordinates and the shots are captured at 2x, so double the CSS y-bands (`y 3000..4500` becomes `[0, 6000, 2880, 9000]`). Derive the band edges from the page itself instead of guessing: one probe that maps every `main > section, footer` to its `offsetTop` and `offsetHeight` at each width gives real section boundaries, so each region prompt names the section it actually covers and a band that lands on a seam can be re-cut on the next call. A 1x full-page capture is simplest to map (CSS px equal image px), but at 2x remember the doubling. Region reads also leave no intermediates to clean out of the deliverable folder, and the region can be narrowed on a follow-up call to zoom into small text at original resolution.

Nine bands for a landing page is normal and still cheaper than a subagent. Keep the 390px band count separate from the 1440px one: the defect list differs, because the layouts differ, so the two crops cover different sections and the section name in the prompt has to come from the crop's own y-range, not from the other width's list.

**Numbered callouts on a mockup are placed by the page, never by hand.** When an artifact
annotates itself (numbered tags pointing at the changes a review is deciding, a legend keyed
to features on a screen), hardcoding `left/top` coordinates works only until the layout moves
one line: every tag then lands on the element it was meant to point at. Emit the tags as
spans carrying `data-for` (a selector) and `data-dx`/`data-dy`, and place them in the page's
own script against each target's `getBoundingClientRect()`, subtracting the container's rect:

```js
const sr = stage.getBoundingClientRect();
for (const t of stage.querySelectorAll('.tag[data-for]')) {
  const r = document.querySelector(t.dataset.for).getBoundingClientRect();
  t.style.left = (r.left - sr.left + (+t.dataset.dx)) + 'px';
  t.style.top  = (r.top  - sr.top  + (+t.dataset.dy)) + 'px';
}
```

Because the script runs at load, the tags follow the layout through every edit and through a
font swap that reflows the titles. Then prove the placements in the same capture run with a
deterministic check rather than trusting the eye: assert that no callout's rect intersects any
text-bearing element's rect, and assert that the callout's own target rect is fully on-stage.
A vision pass will report "no overlaps" across a batch of tags as a reflex (a negative is the
cheap answer to a yes/no), so the geometry probe is what makes the claim checkable; the vision
pass is what catches what the probe cannot, such as a tag parked over an illustration it
should not be sitting on.

**A vision pass invents positional defects as readily as it misses them.** It calls radial seats unevenly spaced when the CSS put every one on the same radius at equal angles, or a centred label off-centre, because a screenshot gives no way to measure symmetry. Measure before editing CSS for any claim about position, spacing, alignment or centring: bounding rects, then radii and angles from the page (`atan2` of each child's offset from the centre returns the seat angles directly), and keep the fix only if the number confirms it. Same rule as the reflex above, from the other side: geometry is evidence, the eye's reading of it is testimony.

**ASCII and monospace drawings are gated by measurement, not by eye.** A vision pass reads a
rule that stops 7 characters short of the text, or a table cell one column right of its header,
as "aligned", because a one-character offset is a few pixels in the screenshot. For every fenced
diagram, assert in code that no line is longer than its frame or rule lines (`+---` / `---+`),
that every boxed row ends its closing `|` in the frame's column, and that each table header and
its data rows start every column at the same index. Run the check on every drawing, not only the
ones you edited, prove it red on a known overrun before trusting its green, and never write "no
malformed frame" in a verification report on vision evidence alone.

→ Full procedure in [critique-protocol.md](reference/critique-protocol.md).

The short form, in the order that finds the most problems fastest:

1. **Squint test.** Blur your reading of it. Does one thing dominate? If three elements compete equally for attention, the hierarchy has failed and no amount of colour tuning fixes it.
2. **The five-second test.** Looking only at the fold: what is this, who is it for, what do I do next. If any of the three is unanswerable, the content failed, not the design.
3. **Name the defect, do not rate the vibe.** "The spacing feels off" is useless. "The gap above the h2 is the same as the gap below it, so the heading reads as belonging to the section above" is actionable. Every critique line must name an element and a specific change.
4. **Compare the breakpoints side by side.** The 390 shot and the 1440 shot should look like the same product making different decisions, not a desktop page squeezed. Look specifically for: text that stayed 48px, a grid that became one sad column of stretched cards, a nav that turned into a wall.
5. **The swap test.** Could this screenshot be dropped onto a competitor's site with only the logo changed and nobody would notice? If yes, there is no design here, only competence.
6. **Count the accessories.** Gradient, glow, glass, badge, icon tile, animated border, decorative blur. Pick the least load-bearing one and remove it. The professional version of almost every AI-built screen is a calmer one.
7. **Check fidelity agreement.** Every layer on screen should share one level of detail and one edge quality: a hard-outlined pixel sprite sitting over a smooth anti-aliased gradient, or a crisp illustration beside soft-shadowed cards, reads as two art directions stacked no matter how good each piece is. Name the layer that disagrees with the rest.

Write the critique down as a numbered list of defects before you fix anything. Fixing while looking produces one fix and three missed problems.

### When the critique must be independent of the builder

The look pass above is one agent judging work it just built. When the user asks for a critique, or a polish pass needs an outside verdict, fan out two isolated assessors through `delegate_task`, one task per assessor, each given only the URL or screenshots, the audience, and the instruction to review unanchored: do not read the repository, name the element and the specific change for every finding, cap the reply at the top defects by severity. Assessor A runs the design review: a 0 to 5 score per heuristic (impeccable's `critique` command or the Nielsen set) with a one-line key issue, then defects ranked by severity. Assessor B runs the deterministic evidence: `scripts/audit.py` at a mobile and a desktop width, driven interactive states, screenshots, console output. Merge into one report: the score table, the defect list with the fix named for each, a verdict (ship, fix-then-ship, rework), and a mark on any finding only one assessor saw. Convert it to a P0/P1/P2 list, apply P0 and P1 in one batch, then re-run Steps 1 and 2 and report both runs. Never report a heuristic score you did not collect: a score table assembled from memory is the same failure as an audit never run.

---

## Step 4: Fix and re-run

Apply the fixes, then run Steps 1 and 2 again. Two rounds is normal. If round three still has FAILs, the problem is structural: stop patching and reconsider the layout or the design system.

**An element-scoped default out-specifies a class override, silently.** A rule such as `.faq article{background:#fff}` outranks a component rule like `.faq__ask{background:navy}` (the tag adds specificity), so white-on-navy text lands on white while the page still looks "mostly right" in a screenshot skim. Write overrides scoped as `.parent .class` so they win by construction, and never rely on source order alone: a later rule with lower specificity still loses. The same trap defeats the gradient fix below: a `background: linear-gradient(...) !important` beats the solid `background-color` you append for the audit, so set ground and gradient together in one shorthand (`.x{background:#1C1210 linear-gradient(...)}`) rather than in two rules. Recompute `getComputedStyle` after the edit and confirm the solid colour is actually in the background list. The contrast audit is what catches the finished defect, so treat any unstyled-looking override as a selector-weight question first and probe `getComputedStyle` before redesigning the section.

**Namespace ids in generated repeated sections.** `getElementById('x')` and `querySelector('#x')` resolve against the whole document and return only the first match, so a template that emits the same ids for every section wires all lookups to section one: the first block renders, the rest stay blank, and console, overflow and audit all stay green because nothing threw. Prefix every generated id with its section key (`#t4-t0`) or query inside the section root, then assert content on every instance rather than the first: map each section to its block's `textContent.length` and fail the gate on a zero. This check belongs in the same probe run as the copy-button test, since a copy button can copy the right payload while the visible prompt it was supposed to fill is empty.

**Namespace a new page shell before reusing a component library.** A generic root class such as `.lab` may already mean a label inside a chart. Giving that selector `min-height: 100vh` silently stretches every KPI label while overflow and console checks remain green. Search existing class usages first, use a product-specific root class, and assert a reasonable label height in a rendered representative chart. Review at least one example of each reused component, not only the default screen.

**A control that renders correctly can still be permanently dead.** Read `.disabled` on
every button, link and control on the loaded page before you trust a click, and log any
that are disabled without an explicit `disabled` in the source: a `h(tag, attrs)`-style
DOM helper that does `setAttribute(k, v)` will turn the prop `disabled: false` into the
attribute `disabled="false"`, and HTML treats any value as disabled, so the control looks
live and silently swallows every tap. Mouse-driven automation finds this only if it
asserts the page advanced; driving with `page.click()` on an already-inert button fails
soft and the run still looks green. Sweep the default state instead:

```js
[...document.querySelectorAll('button, a, input, [role=button]')]
  .filter(b => b.disabled || b.getAttribute('aria-disabled') === 'true')
  .map(b => b.textContent.trim() + ' @ ' + b.outerHTML.slice(0, 90))
```

Then guard the drive itself: a control disabled by an earlier step of the same sweep (a `Next` at the end of a stepper sequence) is legitimately disabled, so check `b.disabled` before each scripted click instead of letting the run sit out a 30-second click timeout.

**Fit checks must include the text inside inline-flex controls.** Drive citation chips and similar labels with a valid long hostname or identifier. A capped button can report a correct bounding box and the page can report no horizontal scroll while its anonymous text node extends hundreds of pixels beyond the control. Require `scrollWidth <= clientWidth + 1` on each control and use a `Range` over text nodes when the boxes disagree. Preserve the complete accessible name while wrapping or visibly truncating the label. The same fit rule covers an input's `placeholder`: it is clipped by the input's own box while the page reports clean, so either widen the input's `min-width` to the string or shorten the placeholder, and settle a vision claim of a cut-off placeholder by measuring the string against the input's `clientWidth` (canvas `measureText` in the input's computed font) instead of re-reading the crop.

**A hover preview must survive the pointer entering it.** Open it from the real chip, move the pointer onto the preview's own measured box, wait beyond the close delay, and assert it remains present. Then move outside both surfaces and assert dismissal, plus Escape and keyboard focus behavior. A `pointer-events: none` preview with a chip-only leave handler can pass every open-state screenshot while failing this accessibility requirement.

**Measure before you fix.** A clipping, overflow, animation-state, or contrast claim read off a screenshot is a hypothesis, not a finding: a full-page shot captures scrollable panels in whatever scroll state they happened to be in, and a vision read will happily report a border that does not exist. Confirm with a DOM probe first, `getBoundingClientRect()` of the control against its scroll container plus `scrollHeight` vs `clientHeight`. For scrubbed or pinned sections, settle the scroll (`window.scrollTo`, wait for the scrub to catch up; `mouse.wheel` mid-flight lags), then read computed styles: the progress custom property, headline opacity, scene opacity. A screenshot blamed for "the transition never ran" at a mid-scrub frame is the frame, not the code; probe the numbers before spending a fix round. If the probe matches intent, the layout is fine and the screenshot misled you. Fixing on the screenshot's word spends a whole round on a defect that was never there.

**A numeric budget in the spec is scoped to the device class it names.** A height cap written for desktop (`under 3000px at 1440`) asserted at every tested width fails a tablet build that was never wrong, because stacked intermediate widths are legitimately taller. Read the budget's own qualifier before encoding the assertion, apply it only at that width, and when the fix is to the assertion rather than the page, record it in the report as a test-scope correction: a corrected assertion and a corrected layout look identical in the next green run, and only the note tells the reviewer which one happened.

**A control a reviewer wants disabled in an error state may be the only working path left.** A "clipboard unavailable" notice sitting above a live copy button reads as a contradiction, and the instinctive fix (disable or hide the button) deletes the manual fallback instead of correcting anything. Before accepting any "turn this off in the failure state" proposal, drive that state for real (deny the permission, drop the network, reject the submit) and list what still works: auto-selected text a user can copy by hand, a retry, a draft they open themselves. Accept the fix only when no alternative route remains, and state in the report which route the change removes.

**When a vision pass returns a LIST of geometric claims, settle the whole list in one probe run.** An art-directed critique of a scaled full-page capture asserts overlapping hero columns, uneven tab widths, truncated evidence text, mismatched label weights, an off-margin footer and a floating checkbox in a single reply, and measurements show nearly all of it equal. Convert each claim to one measurable assertion (bounding-box gap, per-item widths, `scrollHeight` vs `clientHeight`, computed `font-weight`, shared left edges, control/label tops, center alignment), evaluate them in a single page probe, fix only the rows where the numbers disagree with intent, and name the disproved claims in the report so the next round does not re-litigate them. One probe beats N fix rounds, and a critique list from a thumbnail is mostly hypotheses.

**A reported word join is checked in the DOM, not in the pixels.** `proposedtechnology` in a vision read may be downscaling or may be real: read the element's `textContent`. If the words are genuinely joined, the usual cause is a `<br>` or newline suppressed by a breakpoint rule, so put a space *before* the break tag (`proposed <br/>technology`): the whitespace survives when the break itself is hidden, and only the narrow width ever shows the merged state, which the desktop capture cannot reveal.

**Shoot the settled state and a deliberate mid-state; each hides what the other shows.** A mid-frame screenshot lies about missing content (the reveal has not run yet), but the settled screenshot cannot see anything that exists only while the sequence runs: an arrowhead drawn ahead of its line, an overlay released early, a staged element visible before its cue. Once the probe numbers settle, capture one mid-progress frame alongside the final frame and check it for elements visible before their driver reaches them; defects with a time dimension never appear in the resting shot.

**A section shot must come from the element, not the scrolled viewport.** A viewport capture taken after `scroll_into_view` catches the sticky nav sitting over the section's top band, and the eye reports "the eyebrow and first row are clipped" when only the scroll position is wrong. Capture `locator(selector).screenshot()` for section review. Note that the element shot composites fixed overlays too: a mobile sticky CTA bar or cookie banner covering the element's box is painted into the PNG, so the eye reads "the last line is clipped" on text that lays out fine. Before spending a fix round on any clip or covered-text claim from an element shot, check whether an overlay owns those pixels (`document.elementFromPoint` at the claimed point, or the container's `scrollHeight` vs `clientHeight` for a genuine clip); if an overlay owns them, hide it for the shot or shoot a band above it rather than adding padding to a correct layout.

**A cropped shot's blind spots are not its defects.** The eye will report the closing statement, the table footer and the last card row as "clipped off the bottom" whenever the crop window happens to end just above them, and the fix it proposes (more padding, a taller canvas) is a fix for the crop. Before acting, compare the element's claimed position against the full-page height: if it sits below the crop range, re-crop a band that contains it. The same applies to any element named as missing when it is simply not in frame; ask the next pass about the region where it lives. Confirm both mechanically, by bounding-box measurement rather than by re-reading the same image.

**Scroll-revealed content shoots blank unless the capture can force it visible.** A reveal driven by `IntersectionObserver` never fires in a full-page capture, so whole sections come back as white space and a vision pass reports the section as "missing" or "never built". Author visibility the right way round and most of this stops being able to happen: content is visible in the base CSS, and the hiding state is added by the script that will also remove it (`.rv{opacity:1}` at rest, `.anim .rv{opacity:0}` where the script itself sets `anim` only when an observer is actually going to run). A stylesheet that hides reveal targets unconditionally makes blank output depend on a query parameter surviving the load, and one lost param ships an empty page that still audits clean and still reports zero console errors. The static flag then only suppresses the motion rather than being the thing that makes content appear: `?static=1`, honoured on the full `file:///abs/path.html?static=1` URL, because a bare filename drops the query. Write a meter's final value into the markup as a custom property (`<i style="--w:0.068">` driving `transform: scaleX(var(--w))`) and never assign it from script, because a script-written transform is invisible to any capture taken before the script runs and to any reader that executes no script. Bars and counters still need their end state asserted by reading computed values (`transform` on a `::after` fill, `opacity` on the row), not by looking for pixels that may not have rendered yet. Query the state through the pseudo: `getComputedStyle(el, '::after')` takes the pseudo as its second argument, and a probe that reads `getComputedStyle(el)` or `el.style.transform` on a bar whose fill lives on the pseudo returns `none` for a perfectly animated fill, which reads as a reveal that never ran and sends you to fix working code. Print the selector plus the pseudo you queried alongside the value, so a `none` is distinguishable from a wrong query.

**Shooting static is the easy half: it can pass while the live page never reveals at all.** `?static=1` proves the end state renders, not that the transition ever runs, so a chart wired to the wrong driver ships hidden and every static shot shows it filled. Always capture one non-static pass too: load without the flag, scroll down the real page section by section (`scrollTo` with a pause per step), then read the computed end state of every gated element (bar `transform`, row `opacity`, `.in` class present) and shoot the sections afterwards. An element that stays at `opacity: 0` after a full scroll pass is a bug in the driver, not in the screenshot: grep how the reveal hook is selected (an `.mo h4` hook misses when the markup ships `h3`, and an observer bound to one child never fires for its siblings), fix the selector, and re-run the scrolled pass. Report both passes: the static one for export fidelity, the scrolled one for the page Kaushik actually opens.

**Replayed entrance animation reads as empty space.** Word-by-word and staggered reveals start from `opacity: 0`, and a page reloaded for a capture replays them from the top, so a card shot mid-reveal reports "dead space below the fold" or an invisible header as a layout defect. A capture flag the build honours in script does not reach CSS animations unless the stylesheet honours it too: force the animated end state in the CSS itself (`.static .w{animation:none;opacity:1;transform:none}`), rebuild, re-shoot. Tell the two causes apart in the shot: a mid-reveal frame shows a *partially* populated block (headline complete, subtitle ghosted); true dead space shows none of it.

**`document.scrollWidth` does not prove there is no overflow.** A root with `overflow-x: hidden` (or an ancestor clip) reports `scrollWidth === innerWidth` while children are twice the viewport wide and half of them are invisibly cut off. Measure geometry instead: walk `getBoundingClientRect().right > innerWidth + 1` over the page's elements, excluding nodes that scroll by design (table wrappers, the sidebar rail, canvases). The two probes disagree, and the rect walk is the one telling the truth.

**Under mobile emulation, `innerWidth` is not the viewport you asked for.** With `is_mobile=True` (Playwright) or `mobile: true` (CDP), an overflowing page widens the layout viewport to fit the content, so `innerWidth` reads 697 on a 375 context and both `scrollWidth <= innerWidth` and the rect walk against `innerWidth` pass on a page that scrolls sideways. Pass the configured width into the probe (`page.evaluate(probe, 375)`) and compare against that, then prove the assert red once with the fix removed.

**A grid track sized `1fr` cannot overflow; it expands.** `1fr` computes to `minmax(auto, 1fr)`, so a column's min-content floor lets it grow past the viewport while every descendant reports a tidy bounding box. Declare `minmax(0, 1fr)` on the track and `min-width: 0` on the child that must be allowed to shrink (the `main` inside a shell), and re-measure. Fixing a root `overflow` property instead just hides the defect and leaves the clipped content unreachable. `min-width: 0` has two blind spots: it cannot make a `white-space: nowrap` child shrink (give such a chip its own `auto` track), and it never applies to a child the template has no track for, because extra children land in the last fixed track or an implicit row. Match the track count to the children at every breakpoint: a row that shows a metadata cell only at the wide width must still declare its track in the base CSS, or the chip overflows at 390 while the rect walk names it as the culprit.

**Give every wide data table its own scroll box.** A table wider than the screen must scroll inside `overflow-x: auto` on its own wrapper. Without one it either forces the page to scroll horizontally or gets cut off by the root clip, and the audit will name the root as the culprit rather than the table.

**An unbroken inline token overflows a narrow card without any container being wrong.** A file path or identifier inside a `<code>` in body prose has no break opportunity, so at 390 it alone pushes the page past the viewport while every card, grid and wrapper measures tidy, and the rect walk names a bare `CODE` element sitting inside a padded card. Scope `overflow-wrap: anywhere` to `code` and `pre` at the base layer, not only to `td code`: a table-scoped rule cannot see prose tokens. Re-run the rect walk after the change and require those named offenders gone.

**A template filled by a model or a user is proven on a stress fixture, not only on a tidy one.** Hand-written fixtures never carry the tokens real input does, so a one-pager template passed its 375 overflow assert while a pain line holding a URL from the brief and a 30-character compound in the h1 pushed `scrollWidth` to 455. Render one fixture at every field's schema maximum with an unbroken URL and a long compound word, assert `scrollWidth <= innerWidth` at 375, and ship `overflow-wrap:anywhere` on the body of any generated document.

**Stack it instead when the page is read, not scanned.** On a reference or cheat-sheet page held open during a live call, a sideways-scrolling table hides half its text off screen, so stack the rows: `table, tr, td { display:block }`, `thead{display:none}`, each `td` labelled by its column through `td::before{content:attr(data-l)}`. A rect probe passes either layout, so confirm the stacked version by eye at the mobile width: a cell wrapped to a readable stack and a cell truncated at the viewport both report tidy bounding boxes. A vision pass reads the scroll-wrapper variant at 390 as a defect ("the columns run off the right edge"), so settle that claim with a probe of the wrapper itself: `wrapper.scrollWidth > clientWidth` means the content is reachable sideways rather than cut, and the rect walk already excludes these wrappers on purpose. Whichever layout you chose, say which in the report, because the gate cannot tell a deliberate scroll box from a clipped table and will otherwise cost you a fix round on working code.

**Animated label spans get shrunk out of their own text.** A button whose label animates through `grid-template-columns: 0fr/1fr` sits in a flex row, and the flex item's base size collapses to zero, so the label clips to a fragment ("Book a") at narrow widths while the button still measures fine. Give the button `white-space: nowrap` and the label span `min-width: max-content`, then re-shoot: the truncation only shows at 390 and only after the animation rule exists.

**A button that is itself the grid partitions its own label.** Setting `display: grid`
on a `<button>` lays the button's children into the template, so the description meant to
span lands in the narrow icon column and wraps into a four or five line stack while
every overflow check stays green: wrapped text does not overflow, it just becomes
unreadable. Keep the button's children as one row (an inner flex wrapper holding icon,
name and price, full width) and, in the look pass, ask the shot explicitly whether
descriptions run one or two lines rather than five. Narrow stacks and clipping are
different defects and only one of them is caught by an overflow probe.

**Figure and diagram text is measured, never eyeballed.** A downsampled full-page capture routinely renders 11px labels as an illegible smudge, so a vision pass reports "labels unreadable" on drawings that are fine; and the inverse is real too, because SVG text sized in user units scales with the drawing's rendered width: probe `parseFloat(getComputedStyle(label).fontSize)` times the svg's width/viewBox ratio at each shipping width before judging legibility. When the drawing is allowed to shrink below phone width, labels fall under 9px while every audit stays green (wrapped or scaled text does not overflow), so give the svg a `min-width` inside an `overflow-x: auto` wrapper: the drawing scrolls sideways on a phone and the labels hold size. Report the computed label px per width with the fix.

**A tap target is measured on the link, not the image inside it.** A nav logo rendered 44px tall still audits as an undersized target when its `<a>` wraps tightly at 34px. Set the height on the anchor (`display: flex; align-items: center; min-height: 44px`) rather than only on the `<img>`, because the anchor is what the geometry check measures.

**Two sticky bars anchored to the same `top` overlap on narrow screens.** Offset each one by the height of the bar above it in the mobile media query (`top: 60px` for the second bar under a 60px nav) or the lower bar sits underneath the upper one and its controls are unreachable.

**A canvas or WebGL page needs a second proof.** The audit inspects the DOM and sees none of the pixels, so a blank canvas audits clean. For any stateful scene: expose a read-only state hook (`window.<name>.getState()`), drive each state in Playwright, assert the state actually changed, and byte-compare one capture per state so "all five views render distinctly" is a measured claim instead of a look. Set `--selector "[data-loaded]"` only after the scene is really built, never at script start.

**Re-verify on the deployed artifact, not the build you tested locally.** After any deploy,
the target of the gate becomes the production URL: `curl -o /dev/null -w "%{http_code}"` every
route and every static asset the app ships (nested asset paths, generated media, credit or
license files), then re-shoot the same screenshot set against the live host. A static server
that serves a path locally can 404 it in the container, and a client bundle can be stale
there while current on disk; only the production read proves it. When the app ships a version or commit endpoint, the SHA it reports compared against the commit you deployed is that proof in one call, so check it before falling back to grepping served bytes. Cursory `200` on the health
route is not verification of the surfaces people will open. Grep the served bytes too: fetch one asset the change touched and grep it for a string only the new code contains (a new identifier, a new rule), because a `200` proves the route answers, not that the container is serving the new build.

**In an overflow-constrained panel, order content by whether the table must act on it.**
A fixed-height card clips whatever sits last, so a footer prompt (vote now, act now) placed
below a variable-length readout (initiative list, log) disappears exactly when the session is
busiest and the prompt matters most. Render actionable prompts first, passive data after, and
re-shoot with every region populated at once to confirm. On a surface nobody scrolls, "it is
below the fold" and "it is clipped" are the same failure.

**Reproduce a phone-only interaction complaint before touching the code.** A defect
users hit with a finger may not reproduce under mouse automation. Emulate the device and
dispatch real touch events at the element's centre, one element per screenshot:

```js
await call('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
await call('Emulation.setTouchEmulationEnabled', { enabled: true });
// scrollIntoView({ block: 'center' }) first, then:
await call('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
await call('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
```

Then distinguish the three causes with probes, not by reading the pixels: `.disabled` is
set means the control is inert by construction; `document.elementFromPoint(cx, cy) !== el`
means something else (overlay, stacking context) owns the tap; neither means the handler
never bound, so read the console. Probes and `Runtime.evaluate` keep returning while
screenshots time out, so on a cold or slow page the probe is the reliable channel and the
shot is the bonus. Assert page state after each step (a step counter, a `.sel` class) and
let the assertion failure, not the missing highlight, drive the fix.

**A skeleton that promises "nothing jumps" is a geometry claim against the resolved page.** Shooting the skeleton proves it renders, not that it matches. Load the skeleton state (session held) and the resolved state (session fulfilled) at each shipping width and diff the boxes: rail width, top bar height, and the left/top of the main column's first two blocks (heading, composer or list). Report the delta table and require each delta within 4px. A replica shell with its own header, or the old loading heading kept as the skeleton's h1, passes every screenshot and still jumps 50px when data lands. Origins alone miss height: also diff each block's height, then hold and release the session in one page with a `layout-shift` observer that logs `sources`, and run the same observer on the resolved page loaded with no skeleton, on the base build too. A shift present in both is the resolved component growing late (a composer that paints a 24px placeholder until its profile fetch lands), owed by that component, not by the skeleton; the race makes it appear in some runs and not others, so record a per-frame height timeline before calling either build clean. A loading shell that reserves the resolved layout is right only for the users who resolve to it: drive every branch the component can resolve to (a read-only or no-permission panel, an error state) with a fixture that actually reaches it, and compare its CLS with the base build. In ChampBeam `canShare` is true whenever the session has no `activeOrganizationId`, so a read-only probe needs an org session plus empty permissions; one composer fix held the 383px share shell for viewers and took their phone CLS from 0.10 on base to 0.26. When the fix picks the loading shell from a stored last-seen role, measure a first and a second visit in one browser context per role (org sharer, org read-only, org no-reporting, personal), and compare the first visit with base: a personal-workspace fixture never reaches the org branch the hint guards, and a first-visit org sharer can still sit at base CLS (0.31 at 375) while the personal-workspace acceptance runs read 0.007. Name that first-visit residual in the verdict instead of asking for a guess that is right for every role, because no unknown-role default beats base for both sharers and viewers. Fixed per-breakpoint skeleton heights match only at the widths measured, so also probe one width inside each breakpoint range (414, 900, 1024) and report the delta.

**A panel shorter than its column is a layout defect wearing a vaguer costume.** A two-column section whose detail panel sits at `align-items: start` ends short of the checklist beside it, and the vision pass reads it as "dead space below the card", which is the same complaint in softer words. Set `align-items: stretch` on the grid so the panel fills, re-shoot, and require both columns to end on one baseline before you call it fixed.

**A headline's line count and an intentional overlap are geometry claims, not
judgements, so measure them.** The Step 6 checklist in `showcase-page` asks for a hero
headline in three lines or fewer, and a vision pass will report "four lines" and
"the cards do not overlap the hero edge cleanly" from one downsampled capture. Both are
settled by probe: `Math.round(h.getBoundingClientRect().height /
parseFloat(getComputedStyle(h).lineHeight))` for the line count (fix by widening the
headline's max-width or lowering the clamp, not by shrinking display type below the
fold budget). Line count alone misses the defect that matters most: an orphan. Read the
words on each line too, by taking a Range over the text node per visual line, because a
two-line headline that breaks as `Chase what we can / deliver.` measures exactly right
and still reads as broken. Fix it with an explicit `<br>` at the phrase boundary and drop
the max-width that fought the break, since the clamp usually fits once the width stops
constraining it, then re-measure: both the count and the words changed, and the count
alone will not show it. Where the headline must reflow freely at every width, bind the two words that would otherwise orphan with `&nbsp;` instead of forcing a `<br>`, then re-measure the line count at every shipping width: the binding fixes the narrow wrap and can push the wide one onto a new line. And each stat card's `getBoundingClientRect()` top and bottom against the
hero's own bottom edge for the overlap, where the intended result *is* a card straddling
the boundary. What an eye calls a messy split and what a design calls a floating card
are the same pixels, so record which of the two you measured rather than acting on the
adjective.

**A map or chart marker the page exists to show must win its own hit test.** Sample filler placed near a real point (a client metro 400km from the HQ) and enlarged hit areas both let a neighbour's button own the real point's pixels, so a click on the headquarters opens a sample card while every screenshot shows the right marker. For each real point, and every point a lede tells the reader to select, assert `document.elementFromPoint(centerX, centerY).closest('button')` is that point's own control at each shipping width, by pointer coordinates rather than `el.click()`, which bypasses the overlap. Move or drop the filler before you enlarge or shrink hit areas.

**An enlarged hit area must never cover another target's visible box.** A transparent `::after` with a negative inset (the usual way to give a 20px inline chip a 44px target) is painted above earlier siblings, so on a narrow width where two chips sit on consecutive lines at the same x, the lower chip's expansion owns the upper chip's visible pixels: a pointer on chip 2 highlighted and opened source 3. A probe that only checks points 20px above and below each centre passes, because it tests the expansion and never the box. For every target, assert `elementFromPoint` at its visible centre, top+3 and bottom-3 returns itself, at 375 with dense text (chips on adjacent lines), then check the expansion points. Where the two rules collide, the visible box wins and the expansion yields; inline text targets are exempt from the 44px floor in WCAG 2.5.8, so report the shortfall instead of covering a neighbour.

**A mobile breakpoint you add must reach the audit's own mobile threshold.** `audit.py` applies the 44px FAIL floor at every width under 700px, so a tap-target fix gated on `max-width: 39.99rem` (640px) leaves 640 to 699 on the old small targets: a /now rhythm fix passed 0 FAIL at 375, 768 and 1440 and still failed 30 links at 640, 667 (iPhone SE landscape) and 699. Whenever a fix introduces or relies on a breakpoint, audit at the breakpoint itself and at 699 as well as the brief's widths, and keep any `matchMedia` string in script identical to the CSS query.

**Probe interactivity as behavior, not as a screenshot, in one batched run.** A page with a live input, tickable items or a tab strip can pass every geometry gate while its logic is dead: nothing in `audit.py` computes what a control does. After the audit, drive the loaded page once at each shipping width and print in a single loop: the computed output after a representative input (including the empty input and one that exceeds the cap, where clamping must show), the overflow rect-walk, the disabled sweep, the dash count off `document.body.innerText`, and the console error list. Then prove persistence for any state the page claims to keep (reload, read it back), because a storage write that silently fails on `file://` or in a locked-down profile turns a stated feature into a lie the screenshot cannot show. Keep the probe as a re-runnable script beside the artifact so each fix round re-asserts instead of re-typing, and scrub any synthetic values you wrote into that persisted store back to the clean state before handoff, re-reading it to confirm: the QA session writes to the same storage key the user will open, so a delivered workbook full of test notes is a real failure mode. An asserted text output beats pixels here: a recalculated number proves the handler ran, while a shot of the number only proves it rendered once. For toggle rows that build a package total (service checklists, add-on pricing), assert the arithmetic, not the active style: click one row off, print the recomputed total AND the on-state count AND the line "every counterparty figure is still present", because the failure mode is a filter that drops the other party's own number from the page they are about to be shown.

**Compose each fix-and-re-run call as one self-contained script.** The kernel behind
`execute_code` does not survive an exception in a previous call: a follow-up that references a
variable built two calls ago dies with a `NameError` and the repair is then re-done from
scratch. Read files and run the render inside the same call (`pathlib` + `subprocess`), and
prefer plain stdlib IO over tool wrappers when the logic branches, so one retry rewrites the
whole fix rather than half of it.

**Report honestly.** State what was verified and at what sizes, and when a shot only reached part of a tall page, name the sections it did not cover as unchecked rather than letting the check read as complete:

> Verified at 390 / 834 / 1440, light and dark. Audit clean apart from one INFO on measure in the footer. Two rounds of critique: fixed hierarchy in the hero (headline was competing with the eyebrow) and the card grid collapsing to stretched full-width blocks on mobile.

Never write "verified" if you did not open the images.

When the deliverable is a set of files others open later (a showcase, a handoff, a deck), persist the report beside them as `VERIFICATION.md`: checks executed with counts, visual defects found and fixed, and explicit limits (devices not tested, no deployment, what was left unverified). A chat message ages out; the file travels with the artifact and answers the reviewer's first question without a rebuild.

Screenshots a card requires as attachments: put the absolute file paths in the `artifacts` parameter of `kanban_request_review` or `kanban_complete` (files must exist at that call). The kernel copies them byte-exact into durable attachments, so nothing is retyped and nothing is published. `kanban_attach_url` is not a route for local evidence: it refuses localhost and also LAN addresses (`http://192.168.x.x:PORT/...` returned "URL blocked by SSRF protection (private/internal address)"), so never start a LAN server for it, and never put a confidential brief or screenshot on a public URL just to attach it. `kanban_attach` takes inline base64 only: use it only when your harness can invoke it programmatically with the file bytes, never by retyping, because any file over about 15 KB is corrupted when retyped as base64 (one 24 KB pack came back 3 KB short while reporting ok). The `hermes kanban attach` CLI is blocked for delegated sessions. Keep evidence small: re-export as JPEG q75 at 1x (or one contact sheet per theme, under 250 KB). After attaching, read the list back with `kanban_attachments` and compare each stored size and sha256 with the source file. Never write "screenshots on the card" in a PR body or handoff before that readback, and never hand off with the attach step skipped as a "tool limit": scratch is pruned, so a path in a workspace folder is not evidence a reviewer can open later.

A pull request into a product repo is the exception: the report goes in the PR body and the task's evidence attachments, never committed. A root-level `VERIFICATION.md` or per-fix `DESIGN.md` lands on main permanently, clutters a repo that may be public, carries internal process notes (lane names, task rulings, local interpreter paths) out of the company, and squats the `DESIGN.md` name the repo's design-system spec owns. Keep the committed diff to product code, tests and any verification script, and give that script its own run instructions in a header comment.

---

## The gate

Delivery is blocked until all of these are true:

- [ ] Dash count and `no-ai-slop` lint zero on the file (Step 0), any hits fixed before rendering
- [ ] `scripts/proof.py check` prints 0 findings on the file that ships (Step 0)
- [ ] All 21 signs of AI slop ticked by eye on the phone and laptop pictures, the five no script can judge first (9, 13, 17, 18, 19)
- [ ] Every requested change grepped in the files on disk (Step 0.5), with the hit count reported for anything applied in more than one place
- [ ] `audit.py` run at a mobile width and a desktop width, zero FAILs, every WARN either fixed or justified in one line. A WARN that a brand contract causes (its specified typeface flagged as a default-font) is justified by citing the brand rule, never "fixed" by swapping the face.
- [ ] Audit and shots cover every state that ships controls (empty, configured, results, signed in), not only the default load
- [ ] `shoot.py` run and **every PNG opened with the Read tool**
- [ ] A written critique exists, naming specific elements, not adjectives
- [ ] Fixes applied and the audit re-run clean
- [ ] Dark mode checked if it ships, reduced-motion checked if anything animates
- [ ] Text over a moving or animated backdrop measured on a multi-frame pixel burst with the fixed overlays hidden (Step 1 method), worst per-element ratio reported; a frame-rate claim taken with the scene both playing and paused, or reported as not measurable
- [ ] Any scrubbed or staged sequence sampled at a mid-state as well as settled: no element visible before its driver reaches it
- [ ] One non-static capture per animated surface: page loaded without the flag, scrolled end to end, every gated element read back at its computed end state (not judged from the static export, which renders the end state whether or not the live page ever gets there)
- [ ] Console is free of errors
- [ ] Any frame-rate or fps claim measured in a headed browser on the real GPU, beside a blank-page control run the same way. Headless Chromium renders on SwiftShader (software): a blank page there measured 79ms per frame, so a headless number cannot pass or fail a 60 fps target. Report the renderer string with the numbers.
- [ ] Every physical detail the brief names as part of the object (holes, perforations, texture, an edge) measured for contrast against the surface it sits on in the shipped screenshot. A detail drawn in code at about 1.01:1 is not on the page, and a vision pass on a contact sheet will not tell you.
- [ ] Overflow checked by element rect against the viewport, not by `document.scrollWidth` (a clipped root lies), and any "text is clipped / element is missing" claim from a vision pass first confirmed against the full-page height, since a crop's own edge is the usual culprit
- [ ] Every interactive control the page ships, driven in one batched behavior probe at each shipping width: no control is disabled in its default state without an explicit source attribute, each one advances page state when driven, computed outputs recompute (empty and over-cap inputs included), and any state the page claims to keep survives a reload
- [ ] Local-only or self-contained claims proved with `scripts/offline-check.py`, browser offline: zero external requests, zero storage writes
- [ ] Data-classification check: a deliverable carrying personal data (employee names with home locations, shift or travel times) was previewed on a local static server only, and no public URL appears in the file, the handoff, or the screenshot paths
- [ ] Public/indexable web pages: raw-HTML `curl` SSR/SEO check passes per `seo-toolkit/references/ssr-seo-hygiene.md` (first-byte HTML contains hero copy, single `<h1>`, unique `<title>`, `<meta name="description">`, self-referencing canonical and valid JSON-LD without JS; bogus URL returns HTTP 404, not a 200 SPA shell; navigation uses real `<a href>`; no accidental `noindex`)
- [ ] The swap test passes: this could not be any other brand's page

If a browser is unavailable, every unchecked line above appears in the handoff as an explicit **unverified** list. An honest gap beats a fabricated pass.

---

## Working with the other skills

| Skill | How this fits |
|---|---|
| `frontend-design` | Runs as Step 5, after the polish pass. The DESIGN.md is the spec the critique judges against. |
| `ui-polish` | Run `audit.py` first, before the manual polish pass. It writes half the punch list for you. |
| `landing-page` | The five-second test and the swap test are the whole point. Run at 390 first, because that is where the traffic is. |
| `web-artifacts-builder`, `power-design`, `theme-factory`, `page-refresh` | Same gate, same scripts. |
| `executive-one-pager`, `visual-report-builder`, `graphify` | Convert to PNG and read it. Overflowing text boxes and clipped axis labels are invisible in source. |
| `sdlc-review` | Visuals are half the gate. The other half is what the pixels SAY: run the client-facing leak-gate reference in that skill (the `sdlc-review` skill, `references/client-facing-leak-gates.md`) for internal citations, placeholders and unconsented client names across every format the deliverable ships in, because an audit and a dash count both pass while an internal source note sits in the proof panel. |
| `microsite-refresh` | The plugin's site-refresh pipeline ends at this gate. Run these scripts and this critique as the closing step of every refresh. |
| `showcase-page` | Run the interaction test recipe from `frontend-design/reference/interior-rules.md` in Step 3 for any page with a copy button, filter pills or a section rail: the slider geometry, the failure path and the reduced-motion variant are console probes, not screenshots. |

Sources this synthesises: the [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) for the machine-checkable rule set, [Impeccable](https://github.com/pbakaus/impeccable) for the anti-pattern catalogue, and [taste-skill](https://github.com/Leonxlnx/taste-skill) for the pre-flight discipline. The contribution here is that these are executed rather than recited.
