#!/usr/bin/env bash
# Encode the hero background video for the web.
#
#   tools/encode-hero-video.sh path/to/envato-clip.mp4 [focus-x%] [start-sec] [duration-sec]
#
#   focus-x%      horizontal focal point for the mobile crop (0 = left, 50 = centre, 100 = right).
#                 Pick the spot where the hands/documents are. Default 50.
#   start-sec     where to start in the source clip. Default 0.
#   duration-sec  loop length. Default 12 (8–15s keeps files small and loops feel natural).
#
# Output (assets/video/):
#   hero-1080.mp4   H.264, 1920x1080, ~3.5 Mbps, no audio, faststart   (desktop / tablet)
#   hero-1080.webm  VP9, same size, smaller file                        (desktop / tablet)
#   hero-mobile.mp4 H.264, 720x1280 vertical crop around focus-x        (phones)
#   hero-poster.jpg first frame, shown instantly and when video can't play
#
# Then set HERO_VIDEO = True in tools/build.py and run: python3 tools/build.py
set -euo pipefail

SRC="${1:?usage: tools/encode-hero-video.sh <source-video> [focus-x%] [start-sec] [duration-sec]}"
FOCUS="${2:-50}"
START="${3:-0}"
DUR="${4:-12}"
OUT="$(cd "$(dirname "$0")/.." && pwd)/assets/video"
mkdir -p "$OUT"

COMMON=(-hide_banner -y -ss "$START" -t "$DUR" -i "$SRC" -an -map_metadata -1)

# Desktop / tablet — 16:9 cover
SCALE_169="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p"
ffmpeg "${COMMON[@]}" -vf "$SCALE_169" -c:v libx264 -profile:v high -preset slow -crf 23 \
  -maxrate 4M -bufsize 8M -movflags +faststart "$OUT/hero-1080.mp4"
ffmpeg "${COMMON[@]}" -vf "$SCALE_169" -c:v libvpx-vp9 -b:v 0 -crf 34 -row-mt 1 -deadline good -cpu-used 2 \
  "$OUT/hero-1080.webm"

# Phones — 9:16 crop around the focal point
CROP_916="scale=-2:1280,crop=720:1280:(iw-720)*${FOCUS}/100:0,fps=30,format=yuv420p"
ffmpeg "${COMMON[@]}" -vf "$CROP_916" -c:v libx264 -profile:v high -preset slow -crf 25 \
  -maxrate 2M -bufsize 4M -movflags +faststart "$OUT/hero-mobile.mp4"

# Poster = first frame of the desktop loop (no visible jump when the video starts)
ffmpeg -hide_banner -y -i "$OUT/hero-1080.mp4" -frames:v 1 -q:v 3 "$OUT/hero-poster.jpg"
ffmpeg -hide_banner -y -i "$OUT/hero-mobile.mp4" -frames:v 1 -q:v 3 "$OUT/hero-poster-mobile.jpg"

ls -lh "$OUT"
