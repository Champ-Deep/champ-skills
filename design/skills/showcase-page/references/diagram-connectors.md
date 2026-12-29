# Diagram connectors: fan-in, fan-out

Lines are solid, 2px, in one or two flat brand colours, and each one carries a name. No glow, no gradient stroke, no light running along the path (sign 20 of the 21 AI slop signs).

Depth for showcase-page rule 19 and the "second rendering" bullet in Step 5. The kit has no connector class; this is the pattern to build against brand tokens.

## Geometry: cubic, anchored at distinct heights

A hub-and-spoke stage (input cards left, hub centre, output cards right) draws one path per link. Anchor every end on its own fraction of the shared edge, so three links into one hub land at 0.5, 0.5 and 0.7 of its height rather than all at its centre.

```js
// pairs: [fromId, toId, fromHeightFrac, toHeightFrac, animationDelaySeconds]
var pairs = [['bn-data','bn-hub',.5,.3,0], ['bn-sig','bn-hub',.5,.5,.6],
             ['bn-bed','bn-hub',.5,.7,1.2], ['bn-hub','bn-out',.35,.5,1.8],
             ['bn-hub','bn-mkt',.65,.5,2.4]];
// c = stage rect, a = from rect, b = to rect
var sx = a.right - c.left, sy = a.top - c.top + a.height * p[2];
var ex = b.left  - c.left, ey = b.top  - c.top + b.height * p[3], mx = (sx + ex) / 2;
var d = `M ${sx},${sy} C ${mx},${sy} ${mx},${ey} ${ex},${ey}`;
```

Why cubic: `C mx,sy mx,ey ex,ey` leaves each segment horizontal at both ends, so two links entering one node from opposite sides can never intersect. A quadratic `Q mx,cy ex,ey` with one control point pulls both ends toward the same middle and crosses when the second link enters from the other side or at a different height. That is the defect this recipe exists to prevent: it ships looking fine at a glance and a review pass reports it as fact.

Measure against the container rect on every draw and redraw on `resize` and on `document.fonts.ready` (a font swap reflows the cards after first paint and leaves the lines anchored to stale positions). SVG is `position:absolute; inset:0` over the stage with `overflow:visible`, width and height set from the measured stage.

## Layering and motion

- Stroke: 2px, `stroke-linecap:round`, one flat brand colour. Use a second flat colour only when it means something, such as links in against links out.
- Name: a short text label on or beside every line that says what moves along it ("contacts", "signals"), in body type at 13px or larger.
- Motion: each line draws once when the diagram enters view (`pathLength="1"`, `stroke-dashoffset` from 1 to 0, 900ms), using the pair's delay so the reader sees the order. Nothing loops.
- Static and reduced motion: `stroke-dashoffset:0` from the start, so `?static=1` exports a fully drawn diagram with no moving parts.
- Credit the source in a comment. The measured path comes from 21st.dev **Animated Beam** (id 919, dillionverma / Magic UI). In React builds do not install that component as it ships, because its travelling gradient is the banned look: keep the path code and use a flat stroke.

## Second rendering on phones

The stage is `display:grid; grid-template-columns:1fr minmax(220px,.9fr) 1fr` above 900px. Below it: `display:none` on the stage, `display:block` on a numbered list carrying identical content (`li::before` counter, hub rows accent-bordered left). Zero connector paths and one visible list at 390 is the assertion, so a stacked fallback that renders while the drawing is still up (or vice versa) fails the probe rather than reading as a doubled diagram.

## Probe after the build

1. `document.querySelectorAll('.link-line').length` equals the pair count at 1440 and equals 0 at 390, where `.link-list` is `display:block`.
2. One element screenshot of the diagram with `.nav,.progress` hidden, then a vision pass asking specifically whether any two connectors cross and whether each meets a card edge and carries a label. Ask the crossing question directly: a general "describe this diagram" returns an inventory and misses the crossing.
3. If the pass reports crossings, re-shoot rather than reasoning: the anchors are data, so fix the fractions and count paths again.
