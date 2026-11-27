#!/usr/bin/env bash
# Downloads the four UVG 1080p sequences used in this project and keeps the
# first 64 frames of each (64 x 1920 x 1080 x 1.5 bytes).
# Usage: bash scripts/download_uvg.sh <output folder>      (needs wget and 7z)
set -e
OUT=${1:-data}; mkdir -p "$OUT"
for SEQ in Beauty Bosphorus HoneyBee Jockey; do
  DST="$OUT/${SEQ}_1920x1080_120fps_64f.yuv"
  [ -f "$DST" ] && { echo "have $SEQ"; continue; }
  TMP=$(mktemp -d)
  wget -q -O "$TMP/s.7z" "https://ultravideo.fi/video/${SEQ}_1920x1080_120fps_420_8bit_YUV_RAW.7z"
  7z x -y -o"$TMP" "$TMP/s.7z" > /dev/null
  head -c $((64*1920*1080*3/2)) "$(ls "$TMP"/*.yuv | head -1)" > "$DST"
  rm -rf "$TMP"; echo "got $SEQ"
done
