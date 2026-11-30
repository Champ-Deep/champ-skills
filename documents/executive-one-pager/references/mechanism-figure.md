# Mechanism figure: the Anatomy skill (verified 2026-10-26)

When a page must explain HOW something works and the idea has a physical mechanism (rate limiter, cache, pipeline, deploy flow, verification gate), an `anatomy` isometric figure can replace a whole paragraph: a real object built from shaded parts, SVG output, optional WebGL, one HTML file the reader can poke.

- Installed at `~/.hermes/skills/creative/anatomy` (wheresryan22/anatomy, MIT, 0 npm deps, Node 20.10+). Verified here: its 290 tests pass and `examples/push-button/build.mjs` builds and renders a complete framed figure with a live readout.
- It is NOT a chart library: no axes, no series, no data plots. Numbers only appear as a live readout inside the figure. Charts stay with this skill's chart set.
- It is slow to build on purpose (parts list, geometry, audit of every joint). Budget one long session; use it only when the figure earns its place over a flat diagram.
- Capture scripts need Chrome. Build with `node <example>/build.mjs` (`--light` for a light card).
- Trigger words from the user: isometric, exploded view, cutaway, "how it works" as a figure. Otherwise keep the existing flat style.
- Fastest honest path: copy the smallest example whose mechanism maps (a gauge plus a needle reads as any meter, so `examples/dial-indicator`), re-purpose it, and recompute every engraved label, tick time and readout string from your own model; example text is example truth. The copy-and-repurpose build runs in one sitting, but the capture and look pass stay mandatory.
- Embed the built figure into the page as an `iframe srcdoc` (the figure HTML through `html.escape(..., quote=True)` at a placeholder), so the deliverable stays one self-contained file that opens offline. Size the frame per breakpoint by loading the figure page alone and reading `document.documentElement.scrollHeight` at 390 and 1440, then set the iframe height in the base CSS plus a media query: a guessed height leaves a scroll strip inside the frame or dead space under it.
