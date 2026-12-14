#!/bin/sh
# Redraws the social cards from assets/_og/*.html into assets/og*.
# Run from the repo root. The images are committed; this only regenerates
# them when the words or the look change.
#
#   sh assets/_og/render.sh                          # all five
#   sh assets/_og/render.sh brand.html:og-brand-2.jpg  # one
#
# In the cloud container, point CHROME at Playwright's Chromium:
#   CHROME=/opt/pw-browsers/chromium sh assets/_og/render.sh ...
#
# --virtual-time-budget lets the webfonts finish loading; without it the card
# is drawn in fallback serifs and every hand-broken line ending moves.
# The four live cards share card-2.css and load the site's own fonts, so
# they need no outside request. index.html is the older design, for
# reference/ alone, and still loads Google Fonts.
#
# A .jpg output is shot as PNG and converted at quality 90, because the
# cards are photographs or gradients: about 100 KB as JPEG against 860 KB
# as PNG. It needs Python with Pillow, or macOS's sips.
set -eu
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
PAIRS=${*:-"home.html:og-home-2.jpg brand.html:og-brand-2.jpg video.html:og-video-2.jpg bid-visuals.html:og-bid-visuals-1.jpg index.html:og.png"}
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
