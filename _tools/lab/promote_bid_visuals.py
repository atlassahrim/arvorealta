#!/usr/bin/env python3
"""Write the home page, arvorealta.com/, from the bid visuals lab.

    python3 -I _tools/lab/promote_bid_visuals.py

lab/bid-visuals/index.html is the source and stays the place to edit.
index.html at the root is written from it, never by hand: the lab with a
live head (indexed, canonical, Open Graph), and its two italic font files
copied into assets/fonts/ under their own names, so the home page does not
depend on the lab folder.

Since 13 December the bid visuals page is the home page and the offer page
it replaced lives at bid-visuals/index.html. That file is hand-written and
this script never touches it.

Every replacement must match exactly once, so a lab change that moves one
of these strings fails here loudly instead of shipping a half-live head.
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "lab" / "bid-visuals"
DST = ROOT / "index.html"
FONTS = ROOT / "assets" / "fonts"
URL = "https://arvorealta.com/"

s = (SRC / "index.html").read_text(encoding="utf-8")

title = re.search(r"<title>(.*?)</title>", s).group(1)
desc = re.search(r'<meta name="description" content="(.*?)" />', s).group(1)

HEAD_LAB = """  <!-- A sandbox: reachable by link, asking search engines to leave it out.
       No canonical, so it never bids against the live pages. -->
  <meta name="robots" content="noindex, nofollow" />
"""
HEAD_LIVE = f"""  <!-- The home page. Written from lab/bid-visuals/ by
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

# The italic files are Google's build, not the site's own italic, so they
# take their own names in assets/fonts/. Five references: one preload and
# four @font-face rules.
OLD, NEW = "/lab/bid-visuals/fonts/ebgaramond-italic-", "/assets/fonts/ebgaramond-italic-google-"
n = s.count(OLD)
if n != 5:
    sys.exit(f"expected 5 font references, found {n}")
s = s.replace(OLD, NEW)

# Checks: nothing still points into the lab, nothing still asks to be
# left out of search, no dashes, and the style blocks are balanced.
if re.search(r'(?:href|src)="/lab/|url\(/lab/', s):
    sys.exit("home page still links into /lab/")
for bad in ("noindex", "—", "–"):
    if bad in s:
        sys.exit(f"home page still carries {bad!r}")
for block in re.findall(r"<style>(.*?)</style>", s, re.S):
    if block.count("/*") != block.count("*/") or block.count("{") != block.count("}"):
        sys.exit("unbalanced comment or brace in a <style> block")

fonts = sorted((SRC / "fonts").glob("ebgaramond-italic-*.woff2"))
if len(fonts) != 2:
    sys.exit(f"expected 2 italic files in the lab, found {len(fonts)}")
for f in fonts:
    shutil.copyfile(f, FONTS / f.name.replace("ebgaramond-italic-", "ebgaramond-italic-google-"))
DST.write_text(s, encoding="utf-8")
print(f"wrote index.html and {len(fonts)} fonts in assets/fonts/")
