#!/usr/bin/env python3
"""Dump every timeline in the open Resolve project to JSON (read-only).

Usage: /opt/homebrew/bin/python3.12 dump_timeline.py OUT.json
Resolve Studio must be running with the project open. Nothing is modified.
"""
import sys, os, json
sys.path.append("/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules")
import DaVinciResolveScript as d

r = d.scriptapp("Resolve")
p = r.GetProjectManager().GetCurrentProject()
out = {"project": p.GetName(), "current": p.GetCurrentTimeline().GetName(),
       "fps": float(p.GetSetting("timelineFrameRate")), "timelines": {}}
for i in range(1, p.GetTimelineCount() + 1):
    t = p.GetTimelineByIndex(i)
    T = {"start": t.GetStartFrame(), "end": t.GetEndFrame(), "tracks": {}}
    for kind in ("video", "audio"):
        for n in range(1, t.GetTrackCount(kind) + 1):
            items = []
            for it in (t.GetItemListInTrack(kind, n) or []):
                e = {"name": it.GetName(), "s": it.GetStart(), "e": it.GetEnd()}
                for key, fn in (("type", "GetType"), ("lo", "GetLeftOffset"), ("ss", "GetSourceStartFrame")):
                    try: e[key] = getattr(it, fn)()
                    except Exception: pass
                if kind == "video":
                    try:
                        e["zoom"] = [it.GetProperty("ZoomX"), it.GetProperty("Pan"), it.GetProperty("Tilt")]
                        e["en"] = it.GetClipEnabled()
                    except Exception: pass
                items.append(e)
            T["tracks"][f"{kind}{n}"] = {"name": t.GetTrackName(kind, n), "items": items}
    out["timelines"][t.GetName()] = T
json.dump(out, open(sys.argv[1], "w"), default=str)
for k, v in out["timelines"].items():
    print(k, v["start"], v["end"], {a: len(b["items"]) for a, b in v["tracks"].items()})
print("current:", out["current"])
sys.stdout.flush(); os._exit(0)  # Resolve's module segfaults on normal interpreter exit
