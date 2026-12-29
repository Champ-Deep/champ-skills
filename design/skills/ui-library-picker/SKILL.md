---
name: ui-library-picker
description: Use when a UI needs a component and a library might do it better than hand-built code. Task in, library out, plus the three-layer rule and 21st.dev install flow.
---

# UI library picker

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked.

AI builds toasts, drawers, command menus and number animations from scratch, with the same default look every time. The cheapest upgrade to any interface is to stop doing that and use the right library for the job. This skill is the lookup, the order of precedence, and the prompt template.

Sources: Griffin Wooldridge's video on the three types of component library (youtu.be/zsCGS-Yzjnw, 7 Nov 2026), Emil Kowalski's `pick-ui-library` list (MIT, github.com/emilkowalski/skills), and what Champ projects already run. Each row in `registry.json` names its source.

## The picker

```bash
python3 design/skills/ui-library-picker/scripts/pick.py "toast notifications"     # one pick, why, install, flags
python3 design/skills/ui-library-picker/scripts/pick.py "drag to reorder" --all   # every match, ranked
python3 design/skills/ui-library-picker/scripts/pick.py --check path/to/package.json
python3 design/skills/ui-library-picker/scripts/pick.py --list design             # a layer
python3 design/skills/ui-library-picker/scripts/pick.py --refresh                 # re-read npm versions and licences
```

Exit code 2 and "Not covered" means the task is not on the list: go to the 21st.dev search, then shadcn, and say in one line that you left the list.

## Order of precedence (first match wins)

1. **Brand skill and DESIGN.md.** A library never overrides colour, type, radius or logo from the brand.
2. **What the project already installed.** Read `package.json` (or run `pick.py --check`). If it uses a listed library, use it. If it uses a rival (react-window instead of Virtuoso), flag it, do not churn the dependency unasked.
3. **The three layers**, below, in this order: foundation, specialist, design.
4. **21st.dev discovery** for the structural regions on every frontend brief, including when a specialist is selected. Inspect previews and record actual ids; discovery need not add a dependency. Record rejections too, with the reason (wrong texture, wrong projection, wrong art direction), and note in each brief row what NOT to take from the reference, usually its palette or grid: an unrecorded rejection gets re-proposed by the next pass.
5. **Hand-built**, only when nothing above fits, and say why in the report.

## The three layers

| Layer | What it is | Examples | Rule |
|---|---|---|---|
| Foundation | Behaviour, keyboard, focus, accessibility, restyled by you | shadcn/ui, Base UI, Radix | Use for buttons, inputs, dialogs, lists, tabs. Change radius, grey and font before anything ships: the default shadcn look is the AI calling card |
| Specialist | One component done very well | Sonner (toasts), Vaul (drawers), cmdk (command menu), NumberFlow (numbers), input-otp, dnd kit, Virtuoso, Recharts | Hand-built versions overlap, do not drag, or break on keyboard. Always use the specialist |
| Design | Styled, ready-made, copied into the project | Beautiful UI (AI interfaces), RareUI (showpieces), Magic UI (animated, on shadcn), Aceternity (landing effects), 21st.dev (marketplace) | One bright accent or one animated header per page. Never take their bento grids, auroras, beams, particles, meteors, glows, glass or sparkles: those are signs 10, 12, 16, 20 and 21 |

Registry also carries a motion-data layer (motion, Cobe, shiki, Satori, torph) and a plumbing layer (zustand, clsx, cva, tailwind-merge, next-themes, Lucide).

## How to use them in a build (template from the video)

1. Name the library in the request or the brief: "shadcn for base components, Sonner for notifications, Vaul for the mobile sheet, Magic UI marquee for the logo strip".
2. Install through the CLI or the registry so the code lands in the project and the agent can read and edit it. Do not paste components by hand and do not hide them behind a wrapper package.
3. Retheme: radius, colours, fonts, from the brand skill. A smaller radius plus a serif heading turns the same components from SaaS template to editorial.
4. Count accents. One per page.
5. Run `visual-verify`. Install proof is typecheck plus build plus a rendered screenshot, not "the CLI said created".

## 21st.dev flow (connected: search, get_inspiration, get_component, search_logo)

Use 21st when the task is specific, no single library covers it, or the brief asks for a section pattern (hero, pricing, testimonial, filter bar, stepper).

Follow `references/component-adoption.md` before every build or UI polish pass. Inspect the host manifest, run the picker for the actual interaction, then search 21st.dev for structural page regions. Read `get_usage` live: paid component retrieval and hosted AI generation are separate entitlements, so never hardcode a two-pull cap. Inspect previews, retrieve selected source, check licence and dependencies, record ids in the brief, then adapt and mount. Use the command actually returned by the registry without blanket overwrites. Non-React hosts keep their stack and credit a deliberate native or vanilla adaptation. Prove source, mounted use and browser behaviour, not just search or install. Registry quirks live in the `frontend-design` skill at `references/21st-registry.md`.

## Install and verify (tested 11 Nov 2026)

Fresh Vite 8 + React 19 + Tailwind 4 app, shadcn CLI, `components.json` with `@/` aliases. Findings that apply to every project:

| What | Result | Fix |
|---|---|---|
| shadcn `button` | Wrote `import { cn } from "cn"` and npm-installed a package named `cn` | Create `src/lib/utils.ts` (clsx + tailwind-merge), rewrite the import to `@/lib/utils`, `npm rm cn` |
| Magic UI `marquee` (registry JSON URL) | Clean: file, keyframes into `index.css`, typecheck and build pass | none |
| Aceternity `background-beams` (registry JSON URL) | Landed, pulls `motion`, needs `@/lib/utils`; the file has an unused variable that fails `noUnusedLocals` | Delete the unused variable |
| Beautiful UI `stream-text`, `approval-card` | Installed, but `foundation.css` has an unbalanced `}` (a media query lost its opener) so the Tailwind build fails; needs the `shadow-plugin` npm package; one component needs a type-only import; writes its own folder layout | Repair the CSS and restore the media query by hand, `npm i shadow-plugin`, fix the import. Pilot only until upstream fixes it |
| RareUI | Not install-tested (CLI is `npx rareui add <name>`) | Test before first use |

The registry URL forms that work: `https://magicui.design/r/<name>.json`, `https://ui.aceternity.com/registry/<name>.json`, `https://beautifului.dev/r/<name>.json`. Magic UI listed 260 items and Beautiful UI 27 on 11 Nov.

## Mismatches to catch on sight

- Toast built by hand, or with a modal library: Sonner.
- A div-based dropdown or dialog with manual focus handling: Base UI or shadcn.
- A number animated by re-rendering text: NumberFlow.
- A 1,000+ row list rendered directly: Virtuoso.
- A bottom sheet that only opens and closes: Vaul.
- A glow, aurora, beam, particle field or bento grid from an effects library: take it out. Use a plain solid line, a real photo or ruled rows.
- Emoji standing in for icons: Lucide.

## Keeping the list honest

`registry.json` holds npm version, licence and last publish per package, with a verified date. Run `pick.py --refresh` before relying on a version, and after any big upstream release. Flags (stale, pre-1.0, MPL, repo not confirmed) are part of the answer: say them, do not drop them. Add a library only when it covers a task the list does not, with its source and a tested install; `pick.py --selftest` must still pass.

## Not verified

Beautiful UI and RareUI licences (a MIT repo exists for each name, not confirmed to be the same project). RareUI install. Aceternity Pro licensing. Vaul and cmdk against React 19 in a real build. Single-file HTML flags are conservative guesses: only motion, Cobe, shiki and NumberFlow are marked as usable without a bundler.
