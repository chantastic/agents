#!/usr/bin/env python3
"""Compare two timelines from dump_timeline.py output: what did the editor change?

Usage: compare_cuts.py DUMP.json "BASE timeline" "EDITED timeline" [--slides Slides] [--audio audio1]

Assumes both timelines cut the same multicam clip on video1, so an item's left
offset is a frame of the shared multicam source and the two cuts can be lined up
by source frame even after content was removed. Angle = text after " - " in the
item name ("My Multicam - Cam 2 Tight" -> "Cam 2 Tight").
Prints: angle shares and shot lengths, the cut matrix, every stretch whose angle
changed, how slide in/out points moved, and trims found on the audio track.
"""
import json, sys, statistics as st
from collections import Counter

a = [x for x in sys.argv[1:] if not x.startswith("--")]
opt = {sys.argv[i][2:]: sys.argv[i + 1] for i in range(len(sys.argv) - 1) if sys.argv[i].startswith("--")}
d = json.load(open(a[0])); fps = d.get("fps", 29.97)
B, C = d["timelines"][a[1]], d["timelines"][a[2]]
SL, AUD = opt.get("slides", "Slides"), opt.get("audio", "audio1")
ang = lambda n: n.split(" - ")[-1]
clips = lambda T: [(i["s"], i["e"], ang(i["name"]), i["lo"]) for i in T["tracks"]["video1"]["items"] if i.get("type") != "transition" and i.get("en", True)]
def tl(f, T):
    t = round((f - T["start"]) / fps, 1)
    return "%d:%04.1f" % (t // 60, t % 60)
bc, cc = clips(B), clips(C)

for name, cl in ((a[1], bc), (a[2], cc)):
    tot = sum(e - s for s, e, _, _ in cl)
    print("\n== %s: %d V1 segments, %.0fs, median shot %.1fs" % (name, len(cl), tot / fps, st.median([(e - s) / fps for s, e, _, _ in cl])))
    for A in sorted({c[2] for c in cl}):
        x = [(e - s) / fps for s, e, g, _ in cl if g == A]
        print("   %-18s n=%3d share %2.0f%% median %.1fs max %.1fs" % (A, len(x), 100 * sum(x) * fps / tot, st.median(x), max(x)))
    print("   cuts:", Counter((cl[i][2], cl[i + 1][2]) for i in range(len(cl) - 1)).most_common())

bm, cm = {}, {}
for s, e, g, l in bc:
    for k in range(e - s): bm[l + k] = g
for s, e, g, l in cc:
    for k in range(e - s): cm[l + k] = (g, s + k)
print("\n== stretches whose angle changed (source frames; None = removed)")
prev, runs = None, []
for f in range(min(min(bm), min(cm)), max(max(bm), max(cm)) + 1):
    key = (bm.get(f), cm.get(f, (None,))[0])
    if key != prev: runs.append([f, f, *key]); prev = key
    else: runs[-1][1] = f
for f0, f1, b, c in runs:
    if b != c and f1 - f0 >= 12:
        at = cm.get(f0, (None, None))[1]
        print("   %5.1fs  %s -> %s   at %s" % ((f1 - f0 + 1) / fps, b, c, tl(at, C) if at else "-"))

def slide_runs(track):
    """Group adjacent V1 slide pieces, including splits and static loops."""
    runs = []
    for s, e, g, l in track:
        if g != SL:
            continue
        if runs and runs[-1][1] == s:
            runs[-1][1] = e
            runs[-1][3] = l + e - s
        else:
            runs.append([s, e, l, l + e - s])
    return runs


base_runs, edited_runs = slide_runs(bc), slide_runs(cc)
print("\n== continuous V1 slide sequences: %d original, %d revised" % (len(base_runs), len(edited_runs)))
print("Offsets are source frames relative to the original edit, independent of speech and clicks.")
heads, tails = [], []
for s, e, l, ce in edited_runs:
    overlaps = [(x, y) for _, _, x, y in base_runs if y > l and x < ce]
    if len(overlaps) != 1:
        print("   %s excluded (%d overlapping original sequences)" % (tl(s, C), len(overlaps)))
        continue
    x, y = overlaps[0]
    h, t = l - x, ce - y
    heads.append(h)
    tails.append(t)
    if h or t:
        print("   %s in %+d out %+d" % (tl(s, C), h, t))
print("   %d revised sequences overlap one original sequence" % len(heads))
for label, shifts in (("entrances", heads), ("exits", tails)):
    print("   %s: %d earlier, %d unchanged, %d later" %
          (label, sum(x < 0 for x in shifts), shifts.count(0), sum(x > 0 for x in shifts)))

au = [(i["s"], i["e"], i["lo"]) for i in C["tracks"].get(AUD, {"items": []})["items"] if i.get("type") != "transition" and i.get("en", True)]
print("\n== trims on %s (inspect coverage near each join)" % AUD)
for i in range(len(au) - 1):
    gap = au[i + 1][2] - (au[i][2] + au[i][1] - au[i][0]); t = au[i][1]
    near = min(((abs(s - t), s - t, cc[k - 1][2], g) for k, (s, e, g, l) in enumerate(cc) if k), key=lambda x: x[0])
    print("   %s removed %.1fs; picture cut %+d f away (%s -> %s)" % (tl(t, C), gap / fps, near[1], near[2], near[3]))
