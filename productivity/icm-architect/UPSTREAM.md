# Where this skill comes from

Third-party skill, kept close to upstream so updates stay easy.

- Source: https://github.com/RinDig/icm-architect
- Copied from commit `8bc2f5610d3843b3ffa31a142effe6b6337fef3c` (23 Oct 2026) on 5 Dec 2026
- Licence: MIT, Copyright (c) 2026 Jake Van Clief. The licence text is in `LICENSE` and must stay with the folder.
- Method: Interpretable Context Methodology, Van Clief and McDermott, arXiv:2603.16021

## Local changes

House rule: no em or en dashes. Nothing else in the method was changed.

- `references/*.md` and `assets/templates/*.md`: dashes replaced with colons, commas, full stops or "to" in ranges (1 to 5). The templates get copied into new workspaces, so the fix keeps dashes out of those too.
- `scripts/viz.py`: the dashes the graph page shows (page title and empty fields) now read ": graph viewer" and "none".
- `scripts/quotes.py` keeps one en dash in its patterns so it can still read a citation range that someone typed with one. That is parsing, not output, so it stays.

## Updating from upstream

Clone the source into a new empty folder, diff it against this folder, copy the changes across, then run the dash fix again and re-run the four scripts on a test workspace before committing.
