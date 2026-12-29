---
name: "deependhq-weekly-upgrade"
description: "Turns leftover weekly model usage into one effective, agent-proposed improvement pass on deependhq.com: audit, 21st.dev research shown as rendered component sheets in palette options, decision card, preview, vault log. Use on leftover usage, deependhq upgrade or site review asks."
---

# deependhq weekly upgrade

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Leftover usage is a budget, not a chore. The rule of this skill: **every pass ends with something that did not exist before** (a shipped fix, a preview URL, a decision card, or a logged audit with a dated backlog). A pass that only "explored" has failed, however much usage it burned.

Load first: `deependhq-design-system` (tokens, density law, honesty rule, definition of done) and `deependhq-site-ops` (how publishing works, worktree rules, traps). This skill never repeats what they say; it sequences them.

## Standing rules (never optional)

- No em dashes or en dashes anywhere, including code comments, commit messages and the vault note.
- No section-sign marks (the little "S 01" tags), no short rule line before an eyebrow, no logos in white boxes, full-width layouts, rectangular CTA buttons with regular-weight text, varied micro-interactions (not the same magnetic button everywhere).
- Never build on `deependhq-next/`. Never run a writing git command against the vault worktree. Publish only through `scripts/publish.sh` and verify the live `data.js` afterwards.
- Production ships only after Champ approves a preview. Previews go to a Workers preview branch, never `main`.
- Visual work closes with `visual-verify`. Any copy closes with `no-ai-slop`.
- Remind Champ at the start: design and blog-build lanes run on Claude Design and Sonnet-class models; the audit and the 21st.dev port lane are where the heavy model earns its keep.

## Step 0: size the pass (2 minutes)

Ask one question only if the answer is not already in the message: roughly how much usage is left, in his words ("a bit", "half a week", "lots"). Map it:

| Left | Shape of the pass |
|---|---|
| A bit | Lane A audit only, plus the decision card. No build. |
| Half a week | Lane A, Lane B research, one small build from the card, preview URL. |
| Lots | Lane A, Lane B, one big swing to preview, plus one Lane C ideation with two or three options. |

Never pick a shape bigger than the budget. Half-finished builds are the usage sink this skill exists to prevent.

## Step 1: read what last week left (3 minutes)

1. `Efforts/Active/DeependHQ Site/Weekly Reviews/Backlog.md`: the standing list. Items carry a status (open, shipped, parked, rejected) and the week they were raised.
2. The most recent `Weekly Reviews/YYYY-Www Review.md`: what Champ said yes, no or later to. "No" items are not re-proposed unless the evidence changed. "Later" items age; after three weeks they become "parked" and get one line, not a pitch.
3. The latest plan notes in `Efforts/Active/DeependHQ Site/` (v6 plan, refresh plan, the SEO note). Anything already decided there is executed, not re-debated.

## Lane A: audit, what works and what does not (the mandatory lane)

Run the deterministic script first, then look with your own eyes.

```bash
# vault copy: Other/Skills/deependhq-weekly-upgrade/audit.mjs (needs playwright)
node audit.mjs --site https://deependhq.com --out ./out
```

It reads the sitemap, checks every URL for redirects, canonical, JSON-LD, description, Babel-in-browser and dashes, then renders the core pages at 1440 and 375 and measures: console errors, JS weight, third-party hosts, time to network idle, overflow, images without alt, pill CTAs, bold CTAs, rule-before-eyebrow, cards with more than 30 percent empty space, sub-44px targets, and which display font each page uses (the coherence check). It also checks the honesty rule: live `today_date` against the last expected weekday, with a grace period before the 01:03 IST publish.

Then open the screenshots in `out/` and critique them against the design system's definition of done. The script finds mechanical faults; the eye finds the incoherence (three header systems, a dead column, a section that reads as abandoned).

If analytics are reachable, pull one week of them before judging what "works": `scripts/query-analytics.mjs` in the site repo (Cloudflare), the Microsoft Clarity MCP on the Mac (session recordings, rage clicks), and the `ask_ai` and `preferred_source` event labels. A page nobody reaches is not fixed by polishing it.

Output of Lane A: `out/audit.md` plus a short "what works" list (three to five things that must not be touched this week) and a "what does not" list ranked by cost to visitors.

## Lane B: 21st.dev component research

For each "does not work" item that a component could fix, find three candidates and pick one.

1. Primary route: the 21st MCP (`search`, then `get_component`). Fallback when the MCP is not connected: fetch `https://21st.dev/@AUTHOR/components/NAME.md` pages and `https://21st.dev/llms.txt` with WebFetch, or search "21st.dev <component>".
2. Record for each candidate: author, licence, npm dependencies, live preview URL. Prefer MIT. Skip "no-license" and "unknown" for anything that ships. Free accounts get two installs a day, so pick before installing.
3. The site is prerendered vanilla HTML with one island per page, not Tailwind and not a React runtime. Every pick is a **port**: Tailwind utilities become prefixed CSS on the site's tokens, `motion` or `framer-motion` effects become CSS or a small vanilla island, data comes from `data.js` at build time. Note the port cost (S, M, L) next to each pick. Log the chosen component, alternatives and failed installs in the site repo's `COMPONENTS.md`.
4. Reject on sight: anything that needs client JS to render primary content, anything with a full-viewport canvas that runs while hidden, any component whose look fights the operator or editorial mode rules.
5. **Show it, never describe it.** Every pick gets rendered on the week's component sheet in the site's own tokens (one HTML file, all picks stacked, each section labelled with the finding it fixes and the component it ports). Screenshot the sheet at 1440 (and 375 when layout is the point) and put the screenshots in the decision card. Champ decides from pictures, not from component names. The sheet template is `Efforts/Active/DeependHQ Site/Weekly Reviews/2026-W45/options/components.html`: copy it into the new week's `options/` folder, swap the sections, keep the palette strip and the in-page contrast readout.

Output of Lane B: the component sheet screenshots plus a table of finding, component, licence, port cost, and which week it could ship.

## Colour direction (standing, from 4 Nov 2026)

The site is terminal-type: near-black ground, mono body, one bright accent that carries the voice. The dark gold `#C9A84C` of the v3 skin reads muted; brighter is wanted. Every component sheet renders the same components in the current palette plus two or three brighter options side by side (the W45 sheet has Phosphor, Neon and Amber CRT; it switches with `?p=a`, `?p=b`, `?p=c`), so colour is decided from pictures too. Rules that hold whatever he picks: contrast computed in-page and printed on the sheet, text pairs at 4.5:1 or better on the card, CTA ink on CTA fill at 4.5:1 or better, saturated hues for fills, dots and strokes, lighter twins for small text. Once Champ locks a palette, write it into `deependhq-design-system` and stop showing alternatives until he asks again.

## Lane C: fun ideation (only when the budget allows)

Two or three options for one idea, never one option. Champ picks what is good from each and the picks get combined. Build the options as static mockup HTML in `Efforts/Active/DeependHQ Site/Weekly Reviews/YYYY-Www/options/` using the design system (same sheet as Lane B, extra sections), screenshot them at 1440 and 375, and show the screenshots in the decision card. The same rule as Lane B: nothing is proposed in words alone. Ideas that have earned a place: a cross-link block that walks visitors to the next page, the free-call CTA as a typed terminal prompt, a metrics ticker under the hero, a nightly screenshot strip of the tools, interactive Jev demos.

## Step 4: the decision card (how the agent is proactive)

Write it as a proposal, in plain words, top two lines carrying the whole message. Cap at seven items:

- one big swing (the one build worth the heavy model),
- up to five small fixes (each under an hour, each with the measured evidence),
- one fun idea with options.

Each item gets: what I would change, a picture of it (the component sheet crop, or the audit screenshot for a fix), why (the measurement), what it costs, and a Yes / No / Later box. Also list "what I would not touch this week" so Champ can see restraint, not just appetite. Ask him to mark the boxes. If he is not around, do the smallest Yes-by-default item (anything the plans already approved) and park the rest.

## Step 5: build, preview, verify

Approved items only. Branch off `origin/main`, one preview deploy, run the site's release gates (`npm run check`, brand guard, link check, the selftests), run `visual-verify` on the preview at 375 and 1440 in both looks, re-run `audit.mjs` against the preview URL and confirm the finding is gone. Send the preview URL. Production only on his word, through `publish.sh`, then verify live `data.js`.

Brief-writing rules learned on held weeks (W51, W52):

- Write the dash gate with perl, not `grep -nP`: macOS grep has no `-P`, so that scan prints a usage error and an agent reads it as "nothing found". Use `git diff <base>..HEAD | perl -CSD -ne 'print "$.: $_" if /[\x{2013}\x{2014}]/'`.
- Do not pre-create a separate OUTPUT REVIEW card as a child of a frontend card: the worker protocol then makes the lane `kanban_complete` its own card unreviewed (both W51 builds closed that way). With one frontend card, end it in `kanban_request_review(reviewer="reviewer")` and put the reviewer's OUTPUT REVIEW steps (sheet path, needs_input DECISION) in the same body. With two, pre-create one reviewer card parented on both and say in each body that it is their review.
- Give the build card a surface Deep reads when its OUTPUT REVIEW blocks: `kanban_wip.py` shelves any blocked card under the desk floor (`sqlite3 ~/.hermes/kanban.db "select min(priority) from (select priority from tasks where status='blocked' order by priority desc limit 15)"`), and a pointer on another shelved card is no surface. Create the card at floor+1, or tell the reviewer to add a TASKS.md row stamped `[kanban:<build card id>]`, never stamped with this planning card: the done-card reconcile ticks the week row as soon as the plan closes. W52's p70 build sat `scheduled` with its pointer on a p186 card that was also shelved under a 196 floor.
- While a release is held at a pinned head, prove each pick exists at the pin before carding it: render `git archive <pin>` locally next to live and compare the target element's geometry and colours, and prefer a CSS-only change in a hunk no open draft or sibling branch touches.

## Step 6: log and sync (never skipped)

1. Write `Efforts/Active/DeependHQ Site/Weekly Reviews/YYYY-Www Review.md`: findings, the card with his answers, what shipped with preview and live URLs, what was learned (a port that failed, a component that lied about its licence).
2. Update `Backlog.md`: new items, statuses, and the "what works" list so next week does not re-flag it.
3. Append one line to the `DeependHQ Site` effort note's log. If a pattern repeats (the same class of fault three weeks running), add a check to `audit.mjs` so the script catches it next time.
4. The daily skill repo sync pushes this skill to `Champ-Deep/champ-skills`; if the skill text changed, say so in the note so the sync is expected.

## Done means

- [ ] `out/audit.md` written and read
- [ ] Decision card sent, capped at seven, with a "not touching" list
- [ ] Every proposed component and palette shown as a screenshot, not described
- [ ] Every approved item has a preview URL or a shipped commit with live verification
- [ ] Weekly note and backlog updated, no dashes anywhere
- [ ] Usage spent matches the pass shape chosen in Step 0

Sign off with: *That's the deep end.*