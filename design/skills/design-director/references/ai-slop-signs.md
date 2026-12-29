# The 21 signs of AI slop: absolute no-nos

Champ's rule, 30 December 2026: "Make sure to add this as a list of anti-patterns to avoid. This should be in our design skills as a checklist of absolute no-nos." The order and the numbers are his.

This list beats every craft skill, vendor skill, template, style name and reference, including the ones that teach the look by name. If a skill tells you to use a sign on this list, skip that instruction and keep the rest.

## The checklist

Tick all 21 on the rendered page, at phone and laptop width, before anything goes to Champ.

| # | Never | Do this instead |
|---|---|---|
| 1 | Cream backgrounds | White, true grey, or a brand colour at full strength |
| 2 | Emojis as icons | A drawn line icon from one set, or a word |
| 3 | Em dashes | A full stop, comma, colon or brackets. En dashes are out as well |
| 4 | Three icon cards in a row | Ruled rows, a table, or one main point with its evidence under it |
| 5 | The word "quiet" | Say the real thing: "plain", "no alerts", "few leads" |
| 6 | Pulsing green dots | The status in words, with a still mark if it needs one |
| 7 | Taglines like "no clutter" and "no noise" | Say what the thing does, with a detail only it has |
| 8 | Purple gradients | One flat purple, or no purple |
| 9 | Made-up stats | A figure with a source, or no figure |
| 10 | Endless bento box grids | A layout led by one main point, then plain rows or equal columns |
| 11 | Two-word sentences | Whole sentences. A label has no full stop |
| 12 | Frosted glass on everything | Solid fills with a hairline edge |
| 13 | Reviews with no last name | Full name, role and company of a real person who agreed, or no review |
| 14 | Numbered sections (01, 02, 03) | Headings that say what the section is about |
| 15 | One italicized word in the headline | One type style. Stress a phrase with colour or by moving it to the end |
| 16 | Sparkle icons | Name the action: "Write a draft", "Find accounts" |
| 17 | Fake dashboards up top | A real screenshot, a working part of the product, or a photo |
| 18 | Logos of fake companies | Real clients who agreed, or no logo strip |
| 19 | Dreamy AI photos | Real photos of real places and people, or a drawn picture |
| 20 | Diagrams with glowing lines | Solid lines in one or two brand colours, each with a name on it |
| 21 | Anything procedurally generated | Something drawn or chosen for this page |

## What still passes

- **An approved brand guide's own colour.** Champions Ranch cream, the Champions Group peach tints and flat LakeB2B purple stay on that brand's pages. The LakeB2B logo keeps the gradient inside the logo file. Nothing else borrows them.
- **Real steps in order.** An agenda, a recipe or a setup guide may be numbered, because the order matters. Section headings may not.
- **Service line numbers AB7 already uses** (01 to 07), since they are that company's own names for its lines.
- **Charts drawn from real data.** Sign 21 is about scattered stars, dust, noise, blobs and random patterns.
- **"Quiet hours"** as the name of a phone or app setting.
- **Sample figures in a template**, when the page says that they are samples. They never go out on a real page.
- **Deliberate pixel art, anime and Champ's games.** The list covers pages, decks, ads and app screens.

Unsure whether something passes? It does not. Pick another way to do it.

## How to check

1. Run the script on the page: `python3 .proof/proof.py check page.html`. It names the sign, the line and the way out for 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 and 21 where the code gives them away. Use `documents/no-ai-slop/slop_lint.py` for copy that is not in a page.
2. If scripts draw parts of the page, save the page after it has drawn them and check that copy too.
3. Look at the picture yourself for what no script can judge: whether a figure has a source (9), whether a reviewer is a real person (13), a product screen that is invented (17), a logo that is only an image (18), the mood of a photo (19), and any picture or pattern nobody chose (21).

A clean script run is not a pass. The look at the picture is.
