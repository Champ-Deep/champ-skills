# Upstream

Vendored from https://github.com/latent-spaces/brag at commit 069432c (MIT, see LICENSE).
Em and en dashes in .md files were replaced with commas and hyphens to meet the house style; nothing else was changed.
Only the self-contained `brag-slim` skill is vendored. The full `brag` skill carries 16 MB of bundled assets and a HyperFrames workflow; this library already has the hyperframes skills.

`scripts/review.py` is copied from https://github.com/Leonxlnx/cinetic at commit 07e41b2 (MIT, see LICENSE-cinetic), with two en dashes in sheet titles changed to "to". `references/words-do-the-work.md` is our own summary of its direction guide. The full Cinetic skills (5.8 MB, plus Python drawing packages) are not vendored, because this skill already covers the job.
