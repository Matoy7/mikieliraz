#!/usr/bin/env bash
# Encode the hero background video for the web.
#
#   tools/encode-hero-video.sh path/to/envato-clip.mp4 [focus-x%] [start-sec] [duration-sec]
#
#   focus-x%      horizontal focal point for the mobile crop (0 = left, 50 = centre, 100 = right).
#                 Pick the spot where the hands/documents are. Default 50.
#   start-sec     where to start in the source clip. Default 0.
#   duration-sec  length of source to use. Default: the whole clip from start-sec.
#
# The loop is made seamless: the last second crossfades into the opening frames, so the
# end of the file matches its start (no jump on repeat, even with camera movement).
#
# Optional env vars for the phone version:
#   MOBILE_HEIGHT  scale the source to this height before the 720x1280 crop (default 1280;
#                  larger = tighter framing on the subject)
#   FOCUS_Y        vertical focal point for that crop, 0 = top … 100 = bottom (default 50)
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
DUR="${4:-}"
XF=1   # crossfade seconds for the seamless loop
OUT="$(cd "$(dirname "$0")/.." && pwd)/assets/video"
mkdir -p "$OUT"

TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

# 1) Trimmed source
if [ -n "$DUR" ]; then
  ffmpeg -hide_banner -loglevel error -y -ss "$START" -t "$DUR" -i "$SRC" -an -c:v libx264 -crf 12 -preset fast "$TMP/trim.mp4"
else
  ffmpeg -hide_banner -loglevel error -y -ss "$START" -i "$SRC" -an -c:v libx264 -crf 12 -preset fast "$TMP/trim.mp4"
fi
LEN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$TMP/trim.mp4")

# 2) Seamless loop master: clip[XF..end] with its last XF seconds crossfaded into clip[0..XF]
OFF=$(python3 -c "print(round($LEN - 2*$XF, 3))")
ffmpeg -hide_banner -loglevel error -y -i "$TMP/trim.mp4" -filter_complex \
  "[0:v]trim=start=$XF,setpts=PTS-STARTPTS[a];[0:v]trim=0:$XF,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=$XF:offset=$OFF,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 12 -preset fast "$TMP/loop.mp4"

COMMON=(-hide_banner -y -i "$TMP/loop.mp4" -an -map_metadata -1)

# Desktop / tablet — 16:9 cover
SCALE_169="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p"
ffmpeg "${COMMON[@]}" -vf "$SCALE_169" -c:v libx264 -profile:v high -preset slow -crf 23 \
  -maxrate 4M -bufsize 8M -movflags +faststart "$OUT/hero-1080.mp4"
ffmpeg "${COMMON[@]}" -vf "$SCALE_169" -c:v libvpx-vp9 -b:v 0 -crf 34 -row-mt 1 -deadline good -cpu-used 2 \
  "$OUT/hero-1080.webm"

# Phones — 9:16 crop around the focal point
MH="${MOBILE_HEIGHT:-1280}"; FY="${FOCUS_Y:-50}"
CROP_916="scale=-2:${MH}:flags=lanczos,crop=720:1280:(iw-720)*${FOCUS}/100:(ih-1280)*${FY}/100,fps=30,format=yuv420p"
ffmpeg "${COMMON[@]}" -vf "$CROP_916" -c:v libx264 -profile:v high -preset slow -crf 25 \
  -maxrate 2M -bufsize 4M -movflags +faststart "$OUT/hero-mobile.mp4"

# Poster = first frame of the desktop loop (no visible jump when the video starts)
ffmpeg -hide_banner -y -i "$OUT/hero-1080.mp4" -frames:v 1 -q:v 3 "$OUT/hero-poster.jpg"
ffmpeg -hide_banner -y -i "$OUT/hero-mobile.mp4" -frames:v 1 -q:v 3 "$OUT/hero-poster-mobile.jpg"

ls -lh "$OUT"
