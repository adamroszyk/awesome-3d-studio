#!/bin/bash
# Render N deterministic frames of a demos/web page with headless Chrome (?t=...), cropped to 480x360.
# usage: capture_web.sh <page.html> <out_dir> <frames> <t_start> <t_step>
set -e; page=$1; out=$2; n=$3; t0=$4; dt=$5; mkdir -p "$out"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; here="$(cd "$(dirname "$0")" && pwd)"
for ((i=0; i<n; i++)); do
  t=$(python3 -c "print(round($t0 + $i * $dt, 4))")
  "$C" --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader --window-size=480,600 --hide-scrollbars \
    --virtual-time-budget=12000 --user-data-dir="$out/.prof" --screenshot="$out/raw.png" "file://$here/web/$page?t=$t" >/dev/null 2>&1
  ffmpeg -loglevel error -y -i "$out/raw.png" -vf crop=480:360:0:0 "$out/$(printf %03d $i).png"
done; rm -rf "$out/raw.png" "$out/.prof"
