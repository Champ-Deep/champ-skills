# Let the words do the work

Use this when a cut feels like a slide deck: a headline on one side, a screen on the other, then the next headline. The idea comes from Cinetic Studio (github.com/Leonxlnx/cinetic, MIT). This is our short version, written after one test on a real launch script.

## The four rules

1. **Give one line a second job.** Pick a word or sentence the viewer has just read, and let it turn into the next picture. A sentence shrinks and becomes the first line of the email. A verb in the headline becomes the button.
2. **Change inside the sentence.** Keep the first half still and swap the ending. The viewer sees what changed without a new headline.
3. **Keep one thing in place across every cut.** Same word, same spot, or same shape. The rest can move fast around it.
4. **Stop at the first frame that proves the point.** Play the next two seconds. If they teach nothing new, cut them.

Test it: hide the words and play the film. If nothing specific still happens, rework that passage. Then paste the words over a different product. If they still fit, they're too general.

## Reading time

- One line on screen at a time, sans serif, medium or semibold.
- Capital letters about 5 to 8% of the short edge.
- Hold the line that carries the point for 1.5 seconds or more after it settles. Lines that are only texture can go faster.
- Finish on a still end card for 1 to 1.5 seconds.

## When not to use it

- A walkthrough or tutorial. Show the real screen and leave the words alone.
- A film built on real footage. Let the subject lead.
- When the product claim isn't settled yet. Good motion makes a weak claim look finished.

## Check the export

`scripts/review.py` is Cinetic's own checker. It needs Python 3 and FFmpeg, nothing else, and it sends nothing anywhere.

```bash
python3 scripts/review.py brag-output/brag.mp4 --web --size 1920x1080 --out brag-output/work/review
```

It exits with the problems under `errors`: size, frame rate, colour tags, pixel shape, sound level, frozen or doubled frames. It also writes an overview sheet. Add `--fps 60 --seconds 16.6` to check a planned rate and length.

If it says the pixel shape (sample aspect ratio) is unspecified, fix it without rendering again:

```bash
ffmpeg -i brag.mp4 -c copy -bsf:v h264_metadata=sample_aspect_ratio=1/1 -movflags +faststart brag-fixed.mp4
```

A clean report means the file is sound. It doesn't mean the film is good, so still watch it with the sound on.
