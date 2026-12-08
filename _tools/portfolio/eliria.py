#!/usr/bin/env python3
"""Eliria's three frames for /brand/, laid on the owner's own base grounds.

The seventeen projects before it came as numbered 1920 x 1080 frames and
landscape.py only cuts them. Eliria has no such frames, so this builds them
from what the owner supplied, and nothing here is generated:

  - the grounds are `base (1).jpg`, `base (2).jpg` and `base (3).jpg` from the
    portfolio's own source folder in Drive (2400 x 1350): water, light, paper.
    Every frame in assets/land/ is one of these scaled to 1400 with no crop,
    measured at 1 to 3 of 255 mean difference outside the mark.
  - the mark, the wordmark and the symbol are Eliria's files in
    brand/book-eli/img/.

What sits on each ground is the owner's call, 8 December 2026:

  w  deep water   the gold mark with the name, set as on the book's cover:
                  wordmark 72.93% of the mark's width, 21.77% in, 15.2% below,
                  the block centred on the NAME (Eliria's own rule)
  l  warm light   the gold mark alone, centred on its drawing
  p  bare paper   the flat symbol in ardosia alone, at the gold mark's drawn
                  width, centred. Camel is barred on light grounds.

The gold mark's box is 300px wide at 1400. No shadow and no glow: the book
lists effects as a misuse of this mark.

    NODE_PATH=$(npm root -g) python3 _tools/portfolio/eliria.py <dir-with-the-three-base-jpgs>

Needs Pillow, ImageMagick's convert, and Node with Playwright to draw the two
SVGs (rsvg is not installed here).
"""
import os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
IMG = ROOT / "brand" / "book-eli" / "img"
OUT = ROOT / "assets" / "land"
VER = 1
W1400 = 300
BASES = {"w": "base (1).jpg", "l": "base (2).jpg", "p": "base (3).jpg"}

RENDER = r"""
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [svg, out, w] = process.argv.slice(1);
  const src = fs.readFileSync(svg, 'utf8');
  const vb = src.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
  const W = +w, H = Math.round(W * vb[3] / vb[2]);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H } });
  const data = 'data:image/svg+xml;base64,' + Buffer.from(src).toString('base64');
  await p.setContent(`<body style="margin:0;background:transparent"><img src="${data}" style="display:block;width:${W}px;height:${H}px">`);
  await p.waitForTimeout(200);
  await p.screenshot({ path: out, omitBackground: true, clip: { x: 0, y: 0, width: W, height: H } });
  await b.close();
})();
"""


def svg(name, width, tmp):
    out = Path(tmp) / (name + ".png")
    subprocess.run(["node", "-e", RENDER, str(IMG / name), str(out), str(width)], check=True)
    return Image.open(out).convert("RGBA")


def fit(im, w):
    h = round(im.height * w / im.width)
    return im.convert("RGBa").resize((round(w), h), Image.LANCZOS).convert("RGBA")


def trim(im):
    return im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())


def main(src: Path):
    gold = Image.open(IMG / "eliria-mark-1-1200.webp").convert("RGBA")
    vis = trim(gold).width / gold.width
    with tempfile.TemporaryDirectory() as tmp:
        wordmark = svg("eliria-wordmark-sand-2.svg", 1800, tmp)
        symbol = trim(svg("eliria-symbol-ardosia-1.svg", 2400, tmp))
        for g, name in BASES.items():
            base = Image.open(src / name).convert("RGBA")
            W = W1400 * base.width / 1400
            cx, cy = base.width / 2, base.height * 394 / 788
            if g == "w":
                fan, wm = fit(gold, W), fit(wordmark, 0.7293 * W)
                top = cy - (fan.height + 0.152 * W + wm.height) / 2
                left = cx - 0.58235 * W           # the name's centre is the frame's
                base.alpha_composite(fan, (round(left), round(top)))
                base.alpha_composite(wm, (round(left + 0.2177 * W),
                                          round(top + fan.height + 0.152 * W)))
            else:
                m = fit(trim(gold) if g == "l" else symbol, vis * W)
                base.alpha_composite(m, (round(cx - m.width / 2), round(cy - m.height / 2)))
            full = Path(tmp) / f"{g}.png"
            base.convert("RGB").save(full)
            for w in (1400, 480):
                dst = OUT / f"eliria-{g}-{VER}-{w}.webp"
                subprocess.run(["convert", str(full), "-resize", f"{w}x", "-strip",
                                "-quality", "80", str(dst)], check=True)
                print(" ", dst.relative_to(ROOT))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
