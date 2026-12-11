# Video Render Actions

Render slideshow videos (still images + optional Ken Burns zoom + audio)
for free on GitHub Actions. Designed for a **public** repository, where
GitHub-hosted runners have no monthly minutes cap for standard runners
(private repos get a limited free minutes quota).

No secrets, no API keys, no private data in this repo. Keep it that way:
anything committed here is visible to everyone.

## How to render a video

1. Put your images in `assets/images/`, named in playback order
   (`001.png`, `002.jpg`, ...). Supported: PNG, JPG, JPEG, WEBP, BMP.
2. Optional: put voice-over / music at `assets/audio.mp3`
   (any ffmpeg-readable audio works; rename or set the `audio_file`
   input). Without it, the video gets a silent track.
3. Commit and push.
4. On GitHub: **Actions → Render video → Run workflow**, adjust inputs:
   - `output_name` — MP4 file name
   - `duration_per_image` — seconds each image stays on screen
   - `width` / `height` — `1920x1080` landscape, `1080x1920` portrait
     (Shorts/Reels/TikTok), both must be even numbers
   - `fps`, `ken_burns` (slow zoom), `loop_audio`
   - `title` — optional text burned onto the first image
5. When the run finishes, download the MP4 from the run's
   **Artifacts** section (kept for 14 days).

Total video length = number of images × `duration_per_image`.
Audio is trimmed (or looped, if enabled) to match.

## Run locally

Requires `ffmpeg` and Python 3:

```bash
python3 scripts/render.py \
  --images-dir assets/images \
  --audio assets/audio.mp3 \
  --output output/video.mp4 \
  --duration 4 --width 1920 --height 1080 --fps 30 \
  --ken-burns --title "My title"
```

## Layout

- `.github/workflows/render-video.yml` — manual `workflow_dispatch` render
- `scripts/render.py` — the ffmpeg renderer (no dependencies)
- `assets/images/` — input images go here
- `output/` — rendered MP4 (git-ignored; in CI it becomes an artifact)
