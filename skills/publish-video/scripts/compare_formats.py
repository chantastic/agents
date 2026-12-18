"""Make a local contact sheet of the same moments at equal feed width. No uploads."""
import argparse
import io
import json
import math
from pathlib import Path
import subprocess
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont


def capture(*args):
    return subprocess.check_output(args, stdin=subprocess.DEVNULL)


def probe(path):
    info = json.loads(capture(
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)
    ))
    video = next((s for s in info["streams"]
                  if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        raise ValueError(f"No video stream in {path}")
    duration = float(video.get("duration") or info["format"]["duration"])
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(f"Unknown duration for {path}")
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        print(f"Warning: no audio in {path.name}", file=sys.stderr)
    return video["index"], duration


def sample(path, index, second, width):
    data = capture("ffmpeg", "-nostdin", "-v", "error", "-ss", str(second), "-i", str(path),
                   "-map", f"0:{index}", "-frames:v", "1", "-vf",
                   f"scale={width}:-2:reset_sar=1", "-c:v", "png", "-f", "image2pipe", "-")
    if not data:
        raise ValueError(f"No frame at {second}s in {path.name}")
    return Image.open(io.BytesIO(data)).convert("RGB")


def compare(files, times, width, dest, labels, theme):
    if labels and len(labels) != len(files):
        raise ValueError("Use one --label per file in the same order")
    if not times or not all(math.isfinite(t) and t >= 0 for t in times):
        raise ValueError("Supply nonnegative elapsed seconds")
    if not 180 <= width <= 1080:
        raise ValueError("Column width must be 180–1080 pixels")
    if dest.exists():
        raise ValueError(f"Choose an unused PNG path. Already exists: {dest}")
    if dest.suffix.lower() != ".png":
        raise ValueError("Output must end in .png")
    sources = [probe(path) for path in files]
    for path, (_, duration) in zip(files, sources):
        if max(times) >= duration:
            raise ValueError(f"{path.name} is only {duration:.3f}s long")
    if max(d for _, d in sources) - min(d for _, d in sources) > 0.075:
        print("Warning: durations differ. Check that these are the same cut.", file=sys.stderr)
    columns = [[sample(path, idx, t, width) for t in times]
               for path, (idx, _) in zip(files, sources)]
    font = ImageFont.load_default(size=14)
    labels = labels or [p.name for p in files]
    labels = [textwrap.fill(label, width=max(12, width // 10)) for label in labels]
    top = 30 + max(len(s.splitlines()) for s in labels)*20
    height = max(im.height for col in columns for im in col)
    stride = height + 36
    surrounds = {"light": ("#ffffff", "#151515"), "dark": ("#101010", "#eeeeee")}
    modes = list(surrounds) if theme == "both" else [theme]
    block = top + stride * len(times) + 16
    board = Image.new("RGB", ((width + 16) * len(files) + 16, block * len(modes)))
    draw = ImageDraw.Draw(board)
    for row, mode in enumerate(modes):
        bg, ink = surrounds[mode]
        origin = row * block
        board.paste(bg, (0, origin, board.width, origin + block))
        for i, (label, col) in enumerate(zip(labels, columns)):
            x = 16 + i * (width + 16)
            draw.multiline_text((x, origin + 14), label, font=font, fill=ink)
            for j, (t, im) in enumerate(zip(times, col)):
                y = origin + top + j * stride
                draw.text((x, y), f"{t:g}s", font=font, fill=ink)
                board.paste(im, (x, y + 22 + (height - im.height) // 2))
    with dest.open("xb") as stream:
        board.save(stream, format="PNG")
    print(dest.resolve())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", action="append", help="Optional column label, repeat for each file")
    parser.add_argument("--at", required=True, help="Comma-separated elapsed seconds")
    parser.add_argument("--theme", choices=("light", "dark", "both"), default="both")
    parser.add_argument("--width", default=360, type=int)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        compare([p.resolve(strict=True) for p in args.files],
                [float(t) for t in args.at.split(",")], args.width, args.out, args.label, args.theme)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
