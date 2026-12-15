# DaVinci Resolve mechanics for a multicam talk edit

Learned on Resolve Studio 21.1 (external scripting is Studio-only).

## Connecting

Use the `davinci-resolve` MCP tools when they are available. For bulk work, a direct
script is faster and keeps item references stable:

```python
import sys, os
sys.path.append("/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules")
import DaVinciResolveScript as d
resolve = d.scriptapp("Resolve")
project = resolve.GetProjectManager().GetCurrentProject()
# ... work ...
sys.stdout.flush(); os._exit(0)   # the module segfaults on a normal interpreter exit
```

Run it with `/opt/homebrew/bin/python3.12`.

## Building the cut

- **The scripting API cannot switch multicam angles per timeline item.** Author the edit
  as FCPXML 1.8 instead: a `<media><multicam>` with one `<mc-angle>` per camera, and a
  spine of `<mc-clip>` elements each with `<mc-source angleID="..." srcEnable="all"/>`.
  Import it and Resolve creates a real multicam clip with a per-cut angle, which Michael
  can then switch by hand.
- After import: delete the imported camera audio tracks and lay the board-mix WAV on its
  own track; set scaling on non-16:9 b-roll (it imports pillarboxed); set
  picture-in-picture transforms by hand.
- Resolve keeps the untouched import as `<timeline>_archived_v01` once the timeline is
  modified. That is the baseline for any later comparison.
- Timelines usually start at 01:00:00:00. Check whether timecode is drop-frame before
  building timecode strings; a 29.97 timeline can be non-drop.

## Changing a cut without disturbing it

- **Transitions** are track items whose `GetType() == "transition"`. Remove them with
  `Timeline.DeleteClips([items], False)`. Snapshot name/start/end/source-start of every
  clip before and after to prove nothing else moved.
- **Swapping media** (for example a regraded b-roll file): `MediaPoolItem.ReplaceClip(path)`
  repoints the clip under every timeline item that uses it. The new file needs the same
  frame count and start timecode. Every timeline sharing that pool clip changes too.
- **Stills from the timeline:** `Timeline.SetCurrentTimecode("HH:MM:SS:FF")` then
  `Project.ExportCurrentFrameAsStill(path)`. This moves the playhead, so prefer reading
  frames from the camera files with ffmpeg when Michael may be working in the project.
- Michael edits the timeline himself between requests. Re-read it before every change and
  never rebuild from an earlier snapshot.

## Mapping a timeline frame to a camera file

For an item on the multicam track, `GetLeftOffset()` is a frame of the multicam source.
The frame in a camera's own file is that value minus the angle's sync offset inside the
multicam (measure it once when building). Seconds = frame x 1001 / 30000 at 29.97.

## Colour

Log b-roll (V-Log and similar) next to cameras with a baked Rec.709 look will not match
with the stock conversion LUT: blacks come out milky and LED-wall colours shift. Judge
against paired frames from the same moment on the main cameras and against the source
slide, and grade stage shots and audience shots separately, because one tone curve does
not suit both. Grading in Resolve from the log originals keeps each shot adjustable;
baking a LUT with ffmpeg is the fallback.
