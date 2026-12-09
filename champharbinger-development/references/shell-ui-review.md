# Shell UI: fixed controls over app pages

## Approve rows and polling pages

- An Approve button must sit on the whole text it approves. `src/lib/pilot/decisions.ts` cuts `preview` to 280 characters (email, reply answer, LinkedIn, voice instruction), and a medium cold draft is about 110 words, so a decision row that renders `preview` above Approve shows a silently cut body while a reply answer sends on that click (PR 233 at 05b472da rendered a 342 character body ending "would a 15 minute call"). A UI that approves from the decision list needs the full text on the item (or a marked cut plus a full view) and a test with a body over 280 characters. Reviewers: feed one such body to the row before judging the HTML switch.
- A load-failure screen on a page that polls (Outreach `load` every 10 s) replaces the page only when nothing has loaded yet. Setting `loadFailed` from every poll lets one slow or failed tick unmount the working page and any open dialog state (`NewSequenceDialog`); keep the last good data and show the error inline.

- A review fix line that names a prop ("`ScoreBadge` gets `label=\"Score\"`") is a guess until you read the component's render for the variant in use. `ScoreBadge` prints `label` only in `variant="inline"` (`src/components/ui/score-badge.tsx:42`); the default pill renders `{score}` alone, so PR 238 at 48149b06 applied the line verbatim and the rail still read "Rank 1 | Acme | 3". Before writing the fix, grep the prop's use in the component; when verifying it, read the rendered text (`inner_text()` of the row), never the JSX.

## Fixed controls

- Room for a fixed shell control (the agent bubble, `fixed bottom-6 right-6`) goes in the page scroll container's padding (`pb-24` on the inner content block), never a margin on the scroll container. `mb-24` on `.settings-v2` (PR 227 round 1) shrank the scroll box, so every Settings tab clipped at a hard edge over a 96 px blank band at every width.
- Settings on main 21264d78 has no sticky Save bar. A brief that names one is wrong; do not build for it.
- Prove it with geometry, not a screenshot skim: on an unscrolled long tab (`/settings?tab=voice`), the scroll container's `getBoundingClientRect().bottom` must equal `main`'s bottom, and at scroll end no visible element may sit under the bubble (`elementFromPoint` at the bubble corners with the bubble hidden). A rect-intersection test over-reports, because clipped children keep their rects.
- Members and admins see different Settings tabs. `superAdminIds()` lowercases the list, so `SUPER_ADMIN_USER_IDS=<mixed-case id>` never matches the dev user; use `ADMIN_FOR_ALL_USERS=true` for an admin preview.
