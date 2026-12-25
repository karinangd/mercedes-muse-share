#!/usr/bin/env python3
"""Look at a video as frames, or join clips without recompressing them.

python3 video_tool.py sheet VIDEO OUT.png      frame table with times, and the biggest changes
python3 video_tool.py join OUT.mp4 A.mp4 B.mp4 ...
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

SMALL = (160, 90)


def probe(video):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)],
        check=True, capture_output=True,
    ).stdout
    info = json.loads(out)
    stream = next(s for s in info["streams"] if s["codec_type"] == "video")
    top, bottom = map(int, stream["avg_frame_rate"].split("/"))
    turned = any(abs(int(d.get("rotation", 0))) % 180 == 90 for d in stream.get("side_data_list", []))
    if turned:
        stream["width"], stream["height"] = stream["height"], stream["width"]
    return stream, top / bottom, info["streams"], float(info["format"]["duration"])


def frames(video, size):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"scale={size[0]}:{size[1]}",
         "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        check=True, capture_output=True,
    ).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, size[1], size[0], 3)


def changes(small):
    if len(small) < 2:
        return np.zeros(1)
    return np.abs(np.diff(small.astype(np.int16), axis=0)).mean(axis=(1, 2, 3))


def sheet(video, out):
    stream, fps, _, _ = probe(video)
    width = 320
    height = round(width * stream["height"] / stream["width"] / 2) * 2
    shots = frames(video, (width, height))
    seconds = len(shots) / fps
    picks = np.linspace(0, len(shots) - 1, min(len(shots), max(8, min(24, round(seconds * 2))))).astype(int)
    columns, label = 4, 16
    rows = -(-len(picks) // columns)
    table = Image.new("RGB", (columns * width, rows * (height + label)), "white")
    draw = ImageDraw.Draw(table)
    for i, pick in enumerate(picks):
        x, y = i % columns * width, i // columns * (height + label)
        draw.text((x + 4, y + 2), f"{pick / fps:.2f}s", fill="black")
        table.paste(Image.fromarray(shots[pick]), (x, y + label))
    table.save(out)
    print(f"{stream['width']}x{stream['height']} {fps:g}fps {seconds:.2f}s -> {out}")
    diff = changes(frames(video, SMALL))
    usual = max(float(np.median(diff)), 0.01)
    for i in np.argsort(diff)[::-1][:3]:
        print(f"가장 크게 바뀐 순간 {(i + 1) / fps:.2f}s: 차이 {diff[i]:.2f}, 평소의 {diff[i] / usual:.0f}배")


def join(out, clips):
    if Path(out).resolve() in [Path(c).resolve() for c in clips]:
        sys.exit("STOP: 결과 파일이 이을 영상과 같다. 다른 이름을 쓴다.")
    keys = ("codec_name", "width", "height", "pix_fmt", "avg_frame_rate", "time_base", "sample_rate", "channels")
    shapes = [[tuple(s.get(k) for k in keys) for s in probe(c)[2]] for c in clips]
    if any(shape != shapes[0] for shape in shapes):
        sys.exit("STOP: 영상들의 크기, 프레임 수, 소리 형식이 달라 그대로 이을 수 없다. 형식을 먼저 맞춘다.")
    with tempfile.TemporaryDirectory() as folder:
        listing = Path(folder) / "list.txt"
        quoted = [Path(c).resolve().as_posix().replace("'", r"'\''") for c in clips]
        listing.write_text("".join(f"file '{q}'\n" for q in quoted), "utf-8")
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(out)],
            check=True,
        )
    lengths = [probe(c)[3] for c in clips]
    if abs(probe(out)[3] - sum(lengths)) > 0.2:
        sys.exit(f"STOP: 이은 길이가 {probe(out)[3]:.2f}초인데 원래 합은 {sum(lengths):.2f}초다. {out}을 쓰지 않는다.")
    small = [frames(c, SMALL) for c in clips]
    at = 0.0
    for clip, length, before, after in zip(clips, lengths, small, small[1:]):
        fps = probe(clip)[1]
        at += length
        if length - len(before) / fps > 1.5 / fps:
            print(f"{at:.2f}s 앞에서 화면이 {length - len(before) / fps:.2f}초 멈춘다. 소리가 화면보다 길다.")
        usual = max(float(np.median(changes(before))), 0.01)
        seam = float(np.abs(before[-1].astype(np.int16) - after[0]).mean())
        print(f"이음새 {at:.2f}s: 차이 {seam:.2f}, 평소의 {seam / usual:.0f}배")
    print(f"-> {out}")


if len(sys.argv) == 4 and sys.argv[1] == "sheet":
    sheet(sys.argv[2], sys.argv[3])
elif len(sys.argv) >= 5 and sys.argv[1] == "join":
    join(sys.argv[2], sys.argv[3:])
else:
    sys.exit(__doc__)
