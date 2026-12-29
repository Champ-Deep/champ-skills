---
name: reference-first-landing
description: Build a landing page or hero from one finished reference, real media and one signature move, then one screenshot round that fixes the two weakest things. Carries 58 motion recipes and the count hero template.
---

# Reference-first landing

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

AI pages look average when they start from a vague idea and no real media. This skill starts from one finished reference, makes it the brand's own, builds it, looks at the screenshot once and fixes what matters. The method comes from the MotionSites web builder skill (MIT). The house rules, templates and routing are Champ's.

## Where it sits

Start at `design-director`. Use this skill for the build itself when the ask is a landing page, a hero or a microsite page refresh.

| Need | Skill |
|---|---|
| Audit a live microsite, its pages and its buyer first | `site-intake`, then `refresh-site` |
| Plan the visitor journey and scroll scenes | `scroll-craft` |
| MicroKit micro-interactions and scroll scenes (without its glow opening) | `scroll-journey-kit` |
| A bespoke 3D or interactive object as the opening | `signature-hero` |
| Copy | `vinh-copywriting` for scripts, `no-ai-slop` as the last gate on everything |
| Full release gate before a page ships | `visual-verify` |

This skill adds three things to those: the reference-first habit, the recipe library in `references/techniques/`, and the one-round review.

## Workflow

1. **Read the brief and decide.** Who the page must win over, the mood in three words, hero only or full page. Ask only when you cannot proceed. Say what you chose in one line.
2. **Name one finished reference.** Pick it from Champ's Notion design library, the 21st.dev templates (`find`), or a real page you looked at. One reference for structure, a second only to borrow a single idea. State which one and why before building. No reference, no build.
3. **Make it theirs.** Keep the reference's structure, motion and level of detail. Replace everything else:
   - Copy: new, short and specific. Every figure and claim comes from the live site or the client. Mark anything you could not verify.
   - Palette and type: the brand's own tokens. One accent, one or two families.
   - Media, in this order: the brand's own assets, generated assets, code as the media. See `references/assets.md`.
   - Signature: one memorable move tied to what the page sells. Choose it with `references/techniques/INDEX.md`: one signature, two to four small supports, at most one heavy technique.
4. **Build.** One self-contained `index.html` unless there is a project to build inside. Fonts and images inlined so it opens anywhere and passes the artifact content policy. First CSS rule sets the page background. Semantic HTML, focus states, reduced motion respected.
5. **Look once, fix what matters.** Run `python scripts/shoot.py index.html shots/`, open the desktop and mobile shots, score them against `references/review.md`. Fix every blocking problem, then the two weakest scores, shoot once more. One round is normal. If you could not take screenshots, say so.
6. **Deliver.** The page as an artifact plus the .html download, a before versus after picture, a short motion clip, and one line on the reference used. File them in Drive under Shared context, 02_Efforts, Microsite mockups, and add a row to its index.

## House rules that override the recipes

- The 21 signs come first. Many recipes were written for frosted glass, grain, glow, italic accent words and shader backdrops. Use the solid version each recipe now names, and skip the recipes marked "Do not use".
- Full width layouts. No narrow centered column on wide screens.
- CTA buttons are rectangular and medium weight, never pills, never bold. Give each button role a different hover move.
- No short rule before an eyebrow. No section sign. No long dashes anywhere, in copy or code comments.
- Logos sit on the page with a transparent background, never in a white box. Ask for a vector file when the only logo is small.
- Inner sections use expandable cards. A page of flip cards alone reads as basic.
- Never hotlink media hosted on a third party's servers in a page that ships.
- No credit lines or vendor links in the delivery message.
- For agent readiness on microsites, add FAQ and Dataset schema and keep every list two or three clicks from home.

## Templates

### Count hero (`templates/count-hero/`)

For any page that sells a countable thing: a contact list, members, units, records. The count is the headline and the background draws exactly that many dots, one per record, so the number is shown to scale. The first screen also holds the sample form with selectable chips. Below it: the record fields with values masked, uses, how the data is checked, related lists as bars drawn to scale, and questions with schema markup.

```bash
python scripts/build_count_hero.py templates/count-hero/example-config.json out/index.html
```

Copy `example-config.json`, replace every value, and point `logo` and `fonts` at local files if you have them. The example data is invented. Above 60,000 records each dot stands for more than one record, so change the lede to say that. The worked example on a live group microsite (33,581 dots) is in the Drive folder named in step 6.

### Window hero (`templates/window-hero/`)

A two-word wordmark splits and the gap opens into a window on a scene, with a figure standing in front. Scroll zooms through the window. Built for deependhq.com, where the wordmark, pixel host and scene art are Champ's own. It needs three fonts, a host image and a scene image inlined in place of the `__TOKENS__` at the top of the file. Use it as a pattern for any brand with a two-part name and a strong scene image.

## Files

- `references/techniques/INDEX.md`: 58 recipes with working code, grouped by scroll, type motion, surfaces and buttons, depth, layout, video and 3D.
- `references/craft.md`: type, colour, space, motion and copy rules with numbers.
- `references/review.md`: the screenshot checklist and the ten scores.
- `references/assets.md`: sourcing, generating and preparing media.
- `references/spec-template.md` and `references/builders.md`: writing the build as a prompt for Lovable, Bolt, v0 and similar tools.
- `scripts/shoot.py`: desktop and mobile screenshots plus a QA report. Needs Playwright.
- `scripts/build_count_hero.py`: builds the count hero from a config.
- `NOTICE.md`: where the adapted files came from and what was left out.
