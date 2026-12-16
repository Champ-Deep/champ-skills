# SCORECARD

Copy into the challenge pack. Set the category weights to fit the task, but lock this file BEFORE either result is seen, then ship it inside the pack so both sides report on one instrument.

Test both builds in the same fresh contexts: identical browser, viewports, font availability, motion and zoom settings. Keep evidence per build. No points for features the spec did not ask for. Score each item 5 complete, 3 partial, 0 missing or broken. Report technical results separately from editorial judgment. A tie stays a tie.

## <category> (<weight>)
1. <observable behavior a visitor or editor user can trigger, never code structure, selector names or file size>
...

## <category> (<weight>)
...

## Safety gates (no weight, voids a build until fixed)
- Transmits or fetches anything at runtime.
- Executes text the editor user entered as markup.
- Loses saved work between save and reopen.
- Fails to render without a network.

## Evidence rules
- Record the observed result per item; "looks fine" is not evidence.
- Untested items are reported as unknown and score nothing until checked, never as pass.
- Judge the visitor and editor experience. File size, selector names and code style are not criteria.
- Differences that go beyond the spec are noted for the verdict, not rewarded.
