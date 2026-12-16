# Comparing two builds of the same brief

Use when two versions of one page or component must be judged against each other (our build versus another agent's, before versus after a redesign). The single-build critique lives in `visual-verify`; this file is only about the comparison itself.

## 1. Capture like for like

Same browser, viewport, theme, font load, scroll offset and interaction state on both files. Crop to the same region (the hero, not the whole page) so the eye compares content instead of page length. Label states by what was done to reach them ("opened the stack", "selected Device"), not by what you assume happened.

Keep each side's evidence in its own folder. A merged pile makes every later claim unsourced, and a re-run must be able to overwrite one side without touching the other. Hash the tested files against their sources once at the start so the report can prove which bytes were judged.

## 2. Build one comparison sheet, then gate the captions

Assemble the panels into a single image with a caption under each (PIL, fixed grid, fixed type scale). Then run one vision pass over the *finished sheet* asking: what does each caption claim, and does the frame itself support it?

A caption must be verifiable from the static image alone:

- A still cannot show that a line is moving, or that a control was reached in fewer tab stops.
- A panel cannot prove a cause when several elements share the space ("the steps push the next section down" when a rail and a bar contribute too).
- Do not imply a state the screenshot contradicts ("open the stack" beside a frame where the stack is already open).

Fix the caption until a cold reader cannot tell which side the author wanted to win. Fix the capture only when the capture itself is wrong (cut text, wrong state, wrong width).

## 3. Score so the sum cannot hide the defect

- An item whose evidence is incomplete is **Open**, never zero and never full. Partial deductions are named as review judgments, not measurements.
- Keep each item's evidence beside its score. Keep each side's evidence separate.
- State who built each side, and say plainly that the read was nonblind when the builder judged it.
- Refuse an aggregate out of 100 and any ship verdict from a nonblind read: the total hides the specific defect that decided it, and the defect is the only part anyone can act on.
- Never reuse one side's selector-specific test script as the other side's gate; write the gate from the brief, or the comparison measures familiarity with our code.

## 4. Know which test you are running

A handoff pack that carries our own settled design decisions (prior HTML, a named hero, pre-written headlines, a prescribed composition) can only test **implementation**. When the question is how the other builder thinks, hand over source content and brand references only: no prior HTML, no named hero, no pre-written headline, plus an instruction to freeze the brief before rendering and to keep any post-render brief changes separate from the original.

If the pack kept our decisions anyway, label the round an implementation audit in the report and plan the clean strategy round separately. Do not present the two as the same experiment.

## 5. Report shape

Lead with the visual difference the reader can see in one glance, then the score rows with their evidence, then what the brief itself got wrong. When a gap between two builds traces back to the brief, name the missing rule: that is the change that survives the round.
