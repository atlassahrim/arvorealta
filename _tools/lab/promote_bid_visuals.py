#!/usr/bin/env python3
"""Write the live bid visuals page from its lab.

    python3 -I _tools/lab/promote_bid_visuals.py

lab/bid-visuals/index.html is the source and stays the place to edit.
bid-visuals/index.html is written from it, never by hand: the lab with a
live head (indexed, canonical, Open Graph) and its two italic font files
copied beside it, so the live page does not depend on the lab folder.

Every replacement must match exactly once, so a lab change that moves one
of these strings fails here loudly instead of shipping a half-live head.
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "lab" / "bid-visuals"
DST = ROOT / "bid-visuals"
URL = "https://arvorealta.com/bid-visuals/"

s = (SRC / "index.html").read_text(encoding="utf-8")

title = re.search(r"<title>(.*?)</title>", s).group(1)
desc = re.search(r'<meta name="description" content="(.*?)" />', s).group(1)

HEAD_LAB = """  <!-- A sandbox: reachable by link, asking search engines to leave it out.
       No canonical, so it never bids against the live pages. -->
  <meta name="robots" content="noindex, nofollow" />
"""
HEAD_LIVE = f"""  <!-- The live page. Written from lab/bid-visuals/ by
       _tools/lab/promote_bid_visuals.py: edit the lab, then rerun the
       script. Never edit this file by hand. -->
  <link rel="canonical" href="{URL}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{URL}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta name="twitter:card" content="summary" />
"""

def once(text, old, new):
    n = text.count(old)
    if n != 1:
        sys.exit(f"expected one match, found {n}: {old[:70]!r}")
    return text.replace(old, new)

s = once(s, HEAD_LAB, HEAD_LIVE)

# The italic files travel with the page; five references (one preload,
# four @font-face rules).
n = s.count("/lab/bid-visuals/fonts/")
if n != 5:
    sys.exit(f"expected 5 font references, found {n}")
s = s.replace("/lab/bid-visuals/fonts/", "/bid-visuals/fonts/")

# Checks: nothing still points into the lab, nothing still asks to be
# left out of search, no dashes, and the style blocks are balanced.
if re.search(r'(?:href|src)="/lab/|url\(/lab/', s):
    sys.exit("live page still links into /lab/")
for bad in ("noindex", "—", "–"):
    if bad in s:
        sys.exit(f"live page still carries {bad!r}")
for block in re.findall(r"<style>(.*?)</style>", s, re.S):
    if block.count("/*") != block.count("*/") or block.count("{") != block.count("}"):
        sys.exit("unbalanced comment or brace in a <style> block")

DST.mkdir(exist_ok=True)
(DST / "fonts").mkdir(exist_ok=True)
for f in sorted((SRC / "fonts").glob("*.woff2")):
    shutil.copyfile(f, DST / "fonts" / f.name)
(DST / "index.html").write_text(s, encoding="utf-8")
print(f"wrote {DST.relative_to(ROOT)}/index.html and {len(list((DST / 'fonts').glob('*.woff2')))} fonts")
