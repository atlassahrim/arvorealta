"""Take the names off a page image before it is shown as a before.

    python3 -I anonymise.py page.png out.webp \
        --pixelate 1179,38,1343,102 --blank 120,1910,486,1958

--pixelate x0,y0,x1,y1   a logo: blocks of --block px, then a soft blur,
                         so the shape says a logo was there and nothing more
--blank x0,y0,x1,y1      a copyright line, a document or model number: filled
                         with the page's own ground, read from the box's edge
--zoom                   also write <out>-check-<n>.png, each box with a
                         margin around it at twice the size, to look at

Boxes are in the image's own pixels; repeat a flag for more boxes. The
pixels are replaced, not covered, so what was there is not in the file:
a black box drawn over live text in a PDF is not a redaction, and the same
goes for a shape laid over a picture in HTML.
"""
import argparse
import pathlib
from statistics import median

from PIL import Image, ImageFilter


def box(s):
    v = [int(round(float(x))) for x in s.split(",")]
    if len(v) != 4 or v[2] <= v[0] or v[3] <= v[1]:
        raise argparse.ArgumentTypeError("a box is x0,y0,x1,y1 with x1 > x0 and y1 > y0")
    return tuple(v)


def ground(im, b, ring=4):
    """The median colour of a thin ring just outside the box."""
    x0, y0, x1, y1 = b
    W, H = im.size
    px = []
    for x in range(max(0, x0 - ring), min(W, x1 + ring)):
        for y in (max(0, y0 - ring), min(H - 1, y1 + ring - 1)):
            px.append(im.getpixel((x, y)))
    for y in range(max(0, y0 - ring), min(H, y1 + ring)):
        for x in (max(0, x0 - ring), min(W - 1, x1 + ring - 1)):
            px.append(im.getpixel((x, y)))
    return tuple(int(median(c[i] for c in px)) for i in range(3))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--pixelate", type=box, action="append", default=[])
    ap.add_argument("--blank", type=box, action="append", default=[])
    ap.add_argument("--block", type=int, default=12)
    ap.add_argument("--blur", type=float, default=2.2)
    ap.add_argument("--zoom", action="store_true")
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGB")
    for b in a.pixelate:
        reg = im.crop(b)
        w, h = reg.size
        small = reg.resize((max(1, w // a.block), max(1, h // a.block)), Image.BOX)
        im.paste(small.resize((w, h), Image.NEAREST).filter(ImageFilter.GaussianBlur(a.blur)), b[:2])
    for b in a.blank:
        im.paste(ground(im, b), b)

    out = pathlib.Path(a.out)
    fmt = {".webp": "WEBP", ".jpg": "JPEG", ".jpeg": "JPEG"}.get(out.suffix.lower(), "PNG")
    kw = {"quality": 88, "method": 6} if fmt == "WEBP" else {"quality": 88} if fmt == "JPEG" else {}
    im.save(out, fmt, **kw)
    print(f"{out}  {out.stat().st_size // 1024} KB  {len(a.pixelate)} pixelated, {len(a.blank)} blanked")

    if a.zoom:
        for n, b in enumerate(a.pixelate + a.blank, 1):
            m = 40
            c = im.crop((max(0, b[0] - m), max(0, b[1] - m), min(im.width, b[2] + m), min(im.height, b[3] + m)))
            p = out.with_name(f"{out.stem}-check-{n}.png")
            c.resize((c.width * 2, c.height * 2), Image.LANCZOS).save(p)
            print("look at", p)


if __name__ == "__main__":
    main()
