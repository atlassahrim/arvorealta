#!/bin/sh
# Redraws the social cards from assets/_og/*.html into assets/og*.
# Run from the repo root. The images are committed; this only regenerates
# them when the words or the look change.
#
#   sh assets/_og/render.sh                          # all three
#   sh assets/_og/render.sh brand.html:og-brand-2.jpg  # one
#
# In the cloud container, point CHROME at Playwright's Chromium:
#   CHROME=/opt/pw-browsers/chromium sh assets/_og/render.sh ...
#
# --virtual-time-budget lets the webfonts finish loading; without it the card
# is drawn in fallback serifs and every hand-broken line ending moves.
# index.html and video.html still load Google Fonts; brand.html loads the
# site's own fonts and needs no outside request.
#
# A .jpg output is shot as PNG and converted at quality 90, because the
# brand card is a photograph: 98 KB as JPEG against 861 KB as PNG. It needs
# Python with Pillow, or macOS's sips.
set -eu
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
PAIRS=${*:-"index.html:og.png video.html:og-video.png brand.html:og-brand-2.jpg"}
python3 -m http.server 8123 >/dev/null 2>&1 &
SERVER=$!
TMP=$(mktemp -d)
trap 'kill $SERVER 2>/dev/null || true; rm -rf "$TMP"' EXIT
sleep 1
for pair in $PAIRS; do
  src=${pair%%:*}; out=${pair##*:}
  "$CHROME" --headless --disable-gpu --no-sandbox --hide-scrollbars \
    --virtual-time-budget=20000 --window-size=1200,630 \
    --screenshot="$TMP/card.png" "http://localhost:8123/assets/_og/$src"
  case "$out" in
    *.jpg)
      if python3 -c "import PIL" 2>/dev/null; then
        python3 -I -c "import sys; from PIL import Image; Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2], quality=90, optimize=True, progressive=True)" "$TMP/card.png" "assets/$out"
      else
        sips -s format jpeg -s formatOptions 90 "$TMP/card.png" --out "assets/$out" >/dev/null
      fi ;;
    *) cp "$TMP/card.png" "assets/$out" ;;
  esac
done
