# Format and caption decisions

Choose the treatment for the film, the audience and the approved destination. Prior releases are examples. Preserve the content aspect ratio unless chan authorizes reframing.

| Delivery | Picture and sound | Caption choice |
| --- | --- | --- |
| Clean archive | High-quality picture and timeline mix. Retain authored story graphics unless asked otherwise. | No burned dialogue. Keep a full transcript or SRT alongside. |
| Documentary upload | Original composition, web mix. Keep approved question styling. | When the interviewer is already on screen as text, attach a separate SRT for the remaining voices if closed captions are wanted. |
| Social version with open captions | Start from picture without burned dialogue. Preserve the original frame inside the chosen canvas. | One complete, editable dialogue layer. For chan’s off-camera questions use `chan: ` once at the turn. Never stack it over a separate question. |
| Clean picture with closed captions | Preserve approved picture and sound. | Full-dialogue sidecar, including questions and relevant sound cues. Check speaker changes. |

## Choose the canvas per placement

1. **Original aspect ratio first.** Use the approved cut as composed, whether wide, square or vertical. Check the specific placement, since a feed post and a short on the same service can differ. If the original ratio works, keep it even when a taller format is recommended. A different codec, file size limit, cover crop or caption mode alone does not call for a new canvas.
2. **Soft fill when a different canvas is necessary.** Fit the whole sharp picture without stretching or cropping. On a separate layer beneath it, scale a duplicate to cover, blur it until faces and text lose definition, then lower contrast so attention stays on the film. Use the extra space for open captions if requested. Avoid solid black or white bars by default.
3. **Check light and dark feeds.** At equal phone width, a taller canvas can add empty space without enlarging the subject. Inspect the feed, full-screen player and cover separately. Watch soft fill across bright cuts and scrolling screens for flicker, duplicate faces, text, or distracting movement. Only use privacy-checked imagery for the fill. Never reveal a region excluded from the approved frame.

Keep a clean master independent of the web mix. Measure integrated loudness and true peak on the actual outputs. For spoken web delivery, a working starting point is −16 to −14 LUFS integrated with true peaks at or below −1 dBTP. Preserve the pauses and room bed. A global gain change cannot fix a noisy interviewer handoff.

## Check the actual exports

Run from the skill directory with ffmpeg, ffprobe, Python and Pillow. Choose elapsed seconds in the actual cut. Use labels for the intended destinations when old filenames are misleading. Write to a new local PNG in scratch.

```sh
uv run --no-project --with pillow python -I scripts/compare_formats.py \
  --width 360 --at 1.1,2.95,59.9,61.2 --out /tmp/film-proof.png \
  --label 'Landscape' --label 'Feed' --label 'Vertical' \
  "/path/upload.mp4" "/path/feed.mp4" "/path/vertical.mp4"
```

The sheet shows encoded frames at equal width, first on white then on near-black. Use `--theme light` or `--theme dark` for a single treatment. It cannot display external subtitles, app overlays, dynamic crops or motion. Compare just before and after a cut, including the moment a question should disappear. Watch at speed with sound on and off. Scrub through the fastest gestures and sensitive screens at source resolution.

- If a text change is approved, trace it to the shared cue list and each derived timeline, alternate render, cover and subtitle file. Keep intentional differences between concise editorial text and a verbatim accessibility transcript. Never assume changing one changes the rest.
- Check names, cue boundaries, overlaps, leading/trailing fragments, final duration, line breaks and contrast. Keep a question off the reaction when the silence carries the joke. Let the answer arrive with the speaker.
- Check faces, hands, name badges, screen information and text against player controls. Review in a real platform preview when authorized. A local proof is not evidence of how the feed crops it.

## X with a documentary upload

When chan says to use the upload version with captions on X, preserve that file and use native closed captions unless he requests open ones. In the Nick film, chan’s questions were already in the picture, so Nick’s SRT filled the gaps. The full-dialogue SRT would repeat the questions. A new render with both voices burned in would change the requested experience.

Attach the video, open the caption-file control, choose the matching SRT and save the media settings. Verify the expected language remains attached when the video is ready. If the interface differs, use its current equivalent. If the track is lost, stop before posting that version. Once published, inspect the CC control and a timed line in the player. Check a question and answer in sequence for duplicates. Keep the distinction between verified upload, playable video and working captions in the tracker.
