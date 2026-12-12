<!-- Mode of video-studio. Lifted from Champ-Studio engine/champstudio/otio_io.py. Relative paths resolve from modes/edit-interchange/. -->

# Edit interchange

When an agent makes the cut and a human editor finishes it, hand over the edit decisions, not only a flattened MP4. The editor then opens the same cuts on their own timeline in Premiere, Resolve, Final Cut or Avid, with the original media.

What survives the trip: cuts, track order, gaps, simple transitions, markers and speed. What does not: titles, keyframes, colour, captions and effects. That is normal for every NLE; send captions as a separate SRT and graphics as separate renders.

## EDL (no installs)

`scripts/cuts_to_edl.py` writes a CMX 3600 EDL from a cut list. Every NLE imports it.

```bash
python3 scripts/cuts_to_edl.py cuts.json cut.edl --fps 30 --title "Testimonial v2"
```

`cuts.json` is the list of events in timeline order, with source times in seconds:

```json
[{"source": "interview-a.mp4", "in": 12.4, "out": 18.9},
 {"source": "broll-03.mp4", "in": 0.0, "out": 2.5, "track": "V"}]
```

It also takes the report from `ai-edit-ops/scripts/silence_cut.py` with a `source` added, so a pause cut becomes an EDL in one step. Source times are snapped to whole frames first so record and source durations always match. Use the real frame rate of the footage (`ffprobe`); 29.97 footage needs drop-frame handling, which this script does not do, so use the OTIO route below for it.

Tested in Dec 2026: four events from a pause cut produced an EDL with matching source and record durations.

## Premiere XML, OTIO, AAF (OpenTimelineIO)

For multi-track edits, 29.97 footage or Premiere XML, use OpenTimelineIO (`pip install opentimelineio opentimelineio-plugins`; from 0.17 the Premiere XML and EDL adapters live in the plugins package; ask before installing on the person's machine). Not run here, since it needs that install:

```python
import opentimelineio as otio
tl = otio.schema.Timeline(name="Agent cut")
track = otio.schema.Track(kind=otio.schema.TrackKind.Video)
tl.tracks.append(track)
rate = 30
for src, t_in, t_out in cuts:
    rng = otio.opentime.TimeRange(otio.opentime.RationalTime(t_in * rate, rate),
                                  otio.opentime.RationalTime((t_out - t_in) * rate, rate))
    track.append(otio.schema.Clip(name=src, source_range=rng,
                 media_reference=otio.schema.ExternalReference(target_url=f"file:///media/{src}")))
otio.adapters.write_to_file(tl, "cut.otio")          # OTIO JSON
otio.adapters.write_to_file(tl, "cut.xml", adapter_name="fcp_xml")   # Premiere Pro / FCP7 XML
otio.adapters.write_to_file(tl, "cut.edl", adapter_name="cmx_3600")
```

Tips from Champ Studio:

- Clips that overlap on one track have to be split into separate lanes (tracks) before export; OTIO tracks cannot overlap.
- Put the agent's own extras (caption text, keyframes, the plan JSON) in `metadata["champ"]` on the clip or timeline. Other NLEs ignore it, and a round trip back to the agent stays lossless.
- Point `target_url` at where the editor will have the media, not where the agent had it. Ship a zip with the XML and a `media/` folder, or agree on a shared drive path first.

## Hand-off package

Give the editor: the EDL or XML, the media (or its shared path), the SRT for captions, any graphics as separate renders, and the reference MP4 of the agent's cut so they can check they rebuilt it right.
