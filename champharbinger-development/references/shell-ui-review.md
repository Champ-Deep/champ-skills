# Shell UI: fixed controls over app pages

- Room for a fixed shell control (the agent bubble, `fixed bottom-6 right-6`) goes in the page scroll container's padding (`pb-24` on the inner content block), never a margin on the scroll container. `mb-24` on `.settings-v2` (PR 227 round 1) shrank the scroll box, so every Settings tab clipped at a hard edge over a 96 px blank band at every width.
- Settings on main 21264d78 has no sticky Save bar. A brief that names one is wrong; do not build for it.
- Prove it with geometry, not a screenshot skim: on an unscrolled long tab (`/settings?tab=voice`), the scroll container's `getBoundingClientRect().bottom` must equal `main`'s bottom, and at scroll end no visible element may sit under the bubble (`elementFromPoint` at the bubble corners with the bubble hidden). A rect-intersection test over-reports, because clipped children keep their rects.
- Members and admins see different Settings tabs. `superAdminIds()` lowercases the list, so `SUPER_ADMIN_USER_IDS=<mixed-case id>` never matches the dev user; use `ADMIN_FOR_ALL_USERS=true` for an admin preview.
