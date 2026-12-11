#!/usr/bin/env python3
"""Render a slideshow video (optional Ken Burns + audio mux) with ffmpeg.

Images are read, sorted by filename, from --images-dir.
Audio is optional: if --audio does not exist, a silent track is added.
No network access, no secrets. Safe to run locally or in GitHub Actions.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def run(cmd):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], check=True)


def find_font():
    for p in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if Path(p).exists():
            return p
    return None


def escape_drawtext(text):
    return (
        text.replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace("'", "\\'")
        .replace("%", "\\%")
    )


def render_segment(img, out, args, index):
    frames = max(1, round(args.duration * args.fps))
    # Pre-scale 2x then crop-fill, so zoompan does not jitter.
    base = (
        f"scale={args.width * 2}:{args.height * 2}:force_original_aspect_ratio=increase,"
        f"crop={args.width * 2}:{args.height * 2}"
    )
    if args.ken_burns:
        # Alternate slow zoom-in / zoom-out per image.
        if index % 2 == 0:
            zoom = "min(zoom+0.0012,1.35)"
        else:
            zoom = "if(eq(on,1),1.35,max(zoom-0.0012,1.0))"
        vf = (
            f"{base},zoompan=z='{zoom}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={frames}:s={args.width}x{args.height}:fps={args.fps},format=yuv420p"
        )
    else:
        vf = (
            f"scale={args.width}:{args.height}:force_original_aspect_ratio=increase,"
            f"crop={args.width}:{args.height},fps={args.fps},format=yuv420p"
        )
    if args.title and index == 0:
        font = find_font()
        if font:
            vf += (
                f",drawtext=fontfile={font}:text='{escape_drawtext(args.title)}'"
                f":fontsize={max(24, args.width // 24)}:fontcolor=white"
                f":borderw=3:bordercolor=black@0.7"
                f":x=(w-text_w)/2:y=h-text_h-{max(24, args.height // 18)}"
            )
    run([
        "ffmpeg", "-y", "-loop", "1", "-i", img,
        "-vf", vf, "-t", args.duration, "-r", args.fps,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-an", out,
    ])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--images-dir", default="assets/images")
    ap.add_argument("--audio", default="assets/audio.mp3",
                    help="Optional audio file; silent track if missing")
    ap.add_argument("--output", default="output/video.mp4")
    ap.add_argument("--duration", type=float, default=4.0,
                    help="Seconds per image")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--ken-burns", action=argparse.BooleanOptionalAction,
                    default=True)
    ap.add_argument("--loop-audio", action=argparse.BooleanOptionalAction,
                    default=False, help="Loop audio if shorter than video")
    ap.add_argument("--title", default="",
                    help="Optional title burned onto the first image")
    args = ap.parse_args()

    if args.width % 2 or args.height % 2:
        sys.exit("width and height must be even (H.264/yuv420p)")
    if args.duration <= 0 or args.fps <= 0:
        sys.exit("duration and fps must be positive")

    images_dir = Path(args.images_dir)
    images = sorted(
        p for p in images_dir.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    ) if images_dir.is_dir() else []
    if not images:
        sys.exit(f"No images found in {images_dir} "
                 f"(supported: {sorted(IMAGE_EXTS)})")
    print(f"{len(images)} image(s): {[p.name for p in images]}")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    audio = Path(args.audio) if args.audio else None
    has_audio = bool(audio and audio.is_file())
    total = args.duration * len(images)

    with tempfile.TemporaryDirectory(prefix="render-") as tmp:
        tmp = Path(tmp)
        segments = []
        for i, img in enumerate(images):
            seg = tmp / f"seg{i:04d}.mp4"
            render_segment(img, seg, args, i)
            segments.append(seg)

        concat_list = tmp / "concat.txt"
        concat_list.write_text(
            "".join(f"file '{s}'\n" for s in segments), encoding="utf-8")

        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0",
               "-i", concat_list]
        if has_audio:
            if args.loop_audio:
                cmd += ["-stream_loop", "-1"]
            cmd += ["-i", audio]
            audio_map = ["-map", "0:v:0", "-map", "1:a:0"]
        else:
            print(f"Audio not found ({args.audio}); adding silent track.")
            cmd += ["-f", "lavfi", "-i",
                    "anullsrc=channel_layout=stereo:sample_rate=48000"]
            audio_map = ["-map", "0:v:0", "-map", "1:a:0"]
        cmd += audio_map + [
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-t", total, "-movflags", "+faststart", output,
        ]
        run(cmd)

    print(f"Done: {output} ({output.stat().st_size} bytes, ~{total:.1f}s)")


if __name__ == "__main__":
    main()
