"""Run the real upstream blotato/contentskills edit effects (neon/schedule/layers).

Uses upstream's own library/_shared/edit_fx.py EDIT registry on upstream's
sample clip, three 3-second segments back to back. No local reimplementation.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

import cv2

UPSTREAM = Path(os.environ["UPSTREAM_DIR"]).resolve()
INPUT = Path(os.environ.get("INPUT_VIDEO", UPSTREAM / "library/_shared/sample/clip.mp4"))
OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(UPSTREAM / "library/_shared"))
from edit_fx import EDIT  # noqa: E402  (upstream code)

FPS = 20
SEG = 3.0
W, H = 720, 1280
SEGMENTS = [
    ("neon_storyboard", {"lines": ["NEON", "UPSTREAM"], "label": "/edit neon"}),
    ("schedule_week", {"label": "/edit schedule"}),
    ("layers_3d", {"title": ["LAYERS", "UPSTREAM"], "caption": ["upstream", "asli"],
                   "labels": ["room", "title", "you", "captions"], "label": "/edit layers"}),
]


def load_frames():
    cap = cv2.VideoCapture(str(INPUT))
    if not cap.isOpened():
        raise SystemExit(f"cannot open input video: {INPUT}")
    src_fps = cap.get(cv2.CAP_PROP_FPS) or 30
    frames = []
    idx = 0
    need = int(FPS * SEG * len(SEGMENTS))
    while len(frames) < need:
        ok, frame = cap.read()
        if not ok:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ok, frame = cap.read()
            if not ok:
                raise SystemExit("input video has no readable frames")
        # sample source at FPS
        if idx % max(1, round(src_fps / FPS)) == 0:
            frames.append(cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA))
        idx += 1
    cap.release()
    print(f"input={INPUT} src_fps={src_fps} frames={len(frames)}", flush=True)
    return frames


def main():
    frames = load_frames()
    silent = OUT / "silent.mp4"
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:0",
         "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", str(silent)],
        stdin=subprocess.PIPE)
    per = int(FPS * SEG)
    for si, (name, props) in enumerate(SEGMENTS):
        fx = EDIT[name]
        t0 = time.time()
        for i in range(per):
            frame = frames[si * per + i]
            out = fx(frame.copy(), i / max(1, per - 1), 1.0, si * per + i, 1,
                     props={**props, "seconds": SEG, "fps": FPS})
            enc.stdin.write(out.tobytes())
            if i == int(per * 0.55):
                cv2.imwrite(str(OUT / f"still-{name}.jpg"), out,
                            [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(f"{name}: {per} frames in {time.time() - t0:.1f}s", flush=True)
    enc.stdin.close()
    if enc.wait() != 0:
        raise SystemExit("ffmpeg encode failed")

    final = OUT / "contentskills-upstream-neon-schedule-layers.mp4"
    # keep the sample clip's own audio if it has one, else silent
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=codec_name", "-of", "csv=p=0", str(INPUT)],
        capture_output=True, text=True)
    if probe.stdout.strip():
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(INPUT),
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-t", str(SEG * len(SEGMENTS)),
             "-movflags", "+faststart", str(final)], check=True)
    else:
        silent.replace(final)
    subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                    "-show_entries", "stream=codec_name,width,height,r_frame_rate",
                    "-of", "default=noprint_wrappers=1", str(final)], check=True)
    print(f"done {final}", flush=True)


if __name__ == "__main__":
    main()
