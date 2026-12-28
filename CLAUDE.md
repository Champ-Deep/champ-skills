# Notes for coding agents

## Proof-first rules

Added December 2026. These are how work is done in this repo. The checks in `.proof/` enforce what code can enforce, and they run on every pull request.

1. **Done means proven.** Never call a skill change done until you have run the skill once on a real input. The PR's Proof section shows the input, what the skill produced (a screenshot of the page, the file, or the command output) and any check scripts the skill ships passing. CI stays red without it, and "all tests pass" alone does not count.
2. **Use it like a person would.** Open what the skill makes the way its reader would: the page at desktop and phone width, the deck slide by slide, the email as the recipient sees it. For anything visual, run `visual-verify`.
3. **You never grade your own work.** Before asking for review, run `/code-review` in a fresh session that never saw the conversation that wrote the code (or let the fresh-review workflow run). Fix what it finds and say so in the PR.
4. **One-way doors stay shut.** Never add or change code that sends email or messages, deletes data, charges money or publishes anything without a person signing off. Prefer archive over delete and a dry run over a real send. CI flags these lines and only a person adds the `one-way-door-ok` label. Never add that label or `no-proof-needed` yourself, and never edit `.proof/` to make a check pass.
5. **Corrections become checks.** When Champ corrects something that has gone wrong before, do not add another line to this file. Add a rule to `.proof/proof.py` with a planted bad sample in `SAMPLES`, run `python3 .proof/proof.py selftest`, and show it fail on the bad sample and pass on the fix. Make the change in `engineering/proof-first/kit/proof.py` first, then copy it to `.proof/proof.py` here and in every repo that has the kit.

Run the checks locally before you push:

```
python3 .proof/proof.py selftest
python3 .proof/proof.py rules --base origin/main
python3 .proof/proof.py doors --base origin/main --audit
python3 -m unittest discover -s engineering/proof-first/kit/tests
```

A skill that builds a page, deck or document runs `python3 design/skills/visual-verify/scripts/proof.py check <file>` on what it made before it says done. It reads HTML, Markdown, Word, PowerPoint and Excel files; anything else prints NOT CHECKED and fails, so check the source instead. The rules have one skill each: `feature-map`, `fresh-review`, `one-way-doors` and `correction-to-check`.
