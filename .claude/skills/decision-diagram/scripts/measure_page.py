#!/usr/bin/env python3
"""Measure one page of a PDF before rebuilding it: where its text starts
and ends, in mm, how many words it carries, and the size and face of its
body text. These are the figures a space budget is set against.

    python3 -I measure_page.py guide.pdf 11
    python3 -I measure_page.py guide.pdf 11 --to-mm 250    # drop the footer
    python3 -I measure_page.py guide.pdf 11 --budget 45    # print the limit

Words are counted as runs of letters, numbers left out, the same rule
check_sheet.js uses, so the two counts can be compared. The extent runs
from the top of the first word to the foot of the last, so a running
header counts and a footer is dropped with --to-mm. Look at the lowest
lines it prints before trusting the bottom figure.

Uses pdfplumber when it is installed (sizes and face names); otherwise
pdftotext -bbox from poppler, which gives the extent and words only.
"""
import argparse, collections, re, statistics, subprocess, sys

PT = 25.4 / 72  # mm per point
WORD = re.compile(r"[^\W\d_]+(?:['\u2019][^\W\d_]+)*")


def words_pdfplumber(path, page):
    import pdfplumber
    with pdfplumber.open(path) as pdf:
        p = pdf.pages[page - 1]
        ws = p.extract_words(extra_attrs=["size", "fontname"])
        return p.width, p.height, [
            dict(text=w["text"], x0=w["x0"], x1=w["x1"], top=w["top"],
                 bottom=w["bottom"], size=w["size"], font=w["fontname"]) for w in ws]


def words_pdftotext(path, page):
    out = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox", path, "-"],
                         capture_output=True, text=True, check=True).stdout
    m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', out)
    W, H = float(m.group(1)), float(m.group(2))
    ws = []
    for x0, y0, x1, y1, t in re.findall(
            r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', out):
        ws.append(dict(text=t, x0=float(x0), x1=float(x1), top=float(y0), bottom=float(y1),
                       size=None, font=None))
    return W, H, ws


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("pdf"); a.add_argument("page", type=int)
    a.add_argument("--from-mm", type=float, default=None, help="ignore words above this, from the page top")
    a.add_argument("--to-mm", type=float, default=None, help="ignore words below this, from the page top")
    a.add_argument("--budget", type=float, default=None, help="per cent of the text height the rebuild may use")
    o = a.parse_args()
    try:
        W, H, ws = words_pdfplumber(o.pdf, o.page)
        src = "pdfplumber"
    except Exception:
        W, H, ws = words_pdftotext(o.pdf, o.page)
        src = "pdftotext"
    keep = [w for w in ws
            if (o.from_mm is None or w["top"] * PT >= o.from_mm)
            and (o.to_mm is None or w["bottom"] * PT <= o.to_mm)]
    if not keep:
        sys.exit("no words in that band")
    top = min(w["top"] for w in keep); bot = max(w["bottom"] for w in keep)
    text = " ".join(w["text"] for w in keep)
    nwords = len(WORD.findall(text))
    print(f"page {o.page}: {W * PT:.1f} x {H * PT:.1f} mm  (read with {src})")
    print(f"text from {top:.1f} pt to {bot:.1f} pt = {top * PT:.1f} to {bot * PT:.1f} mm, "
          f"height {(bot - top) * PT:.1f} mm")
    print(f"words (runs of letters): {nwords}")
    sizes = [round(w["size"], 1) for w in keep if w.get("size")]
    if sizes:
        body = statistics.mode(sizes)
        faces = collections.Counter(w["font"] for w in keep if w.get("size") and round(w["size"], 1) == body)
        print(f"body size {body} pt, set in {faces.most_common(1)[0][0]}")
        print("sizes on the page: " + ", ".join(f"{s} pt x{n}" for s, n in sorted(collections.Counter(sizes).items())))
        print("x-height: read it off the face (OS/2 sxHeight / unitsPerEm) and multiply by the body size")
    if o.budget:
        lim = top * PT + o.budget / 100 * (bot - top) * PT
        used = round(o.budget / 100 * (bot - top) * PT); free = round((bot - top) * PT) - used
        print(f"budget {o.budget:g}%: content must end by {lim:.2f} mm from the top; "
              f"{used} mm used, {free} mm free, a saving of {round(free / ((bot - top) * PT) * 100)}%")
    # the lowest and highest lines, so the band can be checked by eye
    lines = collections.OrderedDict()
    for w in sorted(keep, key=lambda w: (round(w["top"]), w["x0"])):
        lines.setdefault(round(w["top"]), []).append(w["text"])
    ks = list(lines)
    print("first lines:"); [print(f"  {k * PT:6.1f} mm  {' '.join(lines[k])[:70]}") for k in ks[:3]]
    print("last lines:"); [print(f"  {k * PT:6.1f} mm  {' '.join(lines[k])[:70]}") for k in ks[-4:]]


if __name__ == "__main__":
    main()
