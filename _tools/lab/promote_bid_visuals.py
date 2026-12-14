#!/usr/bin/env python3
"""Write the home page, arvorealta.com/, from the bid visuals lab.

    python3 -I _tools/lab/promote_bid_visuals.py

_lab/bid-visuals/index.html is the source and stays the place to edit.
Since 14 December it is behind the underscore, so it is never published;
preview it with `python3 -m http.server` from the repo root at
/_lab/bid-visuals/. index.html at the root is written from it, never by
hand: the lab with a live head (indexed, canonical, Open Graph). The lab
loads its two italic files from assets/fonts/ directly, as the home page
does.

Since 13 December the bid visuals page is the home page and the offer page
it replaced lives at bid-visuals/index.html. That file is hand-written and
this script never touches it.

Every replacement must match exactly once, so a lab change that moves one
of these strings fails here loudly instead of shipping a half-live head.

The lab loads Tailwind from its CDN, pinned to one version. The home page
does not: this script compiles the lab's classes with that same version
and the lab's own tailwind.config, through `npx tailwindcss@<version>`,
and writes the CSS into the page where the CDN puts it, at the end of the
head. So the home page loads nothing from a third party and runs no
script to style itself. npx needs the npm registry the first time it
fetches that version.
"""
import pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "_lab" / "bid-visuals"
DST = ROOT / "index.html"
URL = "https://arvorealta.com/"

s = (SRC / "index.html").read_text(encoding="utf-8")

title = re.search(r"<title>(.*?)</title>", s).group(1)
desc = re.search(r'<meta name="description" content="(.*?)" />', s).group(1)

HEAD_LAB = """  <!-- The home page's source, behind the underscore since 14 December,
       so it is never published. noindex for a local preview, and no
       canonical. -->
  <meta name="robots" content="noindex, nofollow" />
"""
HEAD_LIVE = f"""  <!-- The home page. Written from _lab/bid-visuals/ by
       _tools/lab/promote_bid_visuals.py: edit the lab, then rerun the
       script. Never edit this file by hand. -->
  <link rel="canonical" href="{URL}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{URL}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="https://arvorealta.com/assets/og-home-2.jpg" />
  <meta property="og:image:type" content="image/jpeg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="The Arvorealta mark over green grass with dew, and the line: Competence everyone can see." />
  <meta name="twitter:card" content="summary_large_image" />
"""

def once(text, old, new):
    n = text.count(old)
    if n != 1:
        sys.exit(f"expected one match, found {n}: {old[:70]!r}")
    return text.replace(old, new)

s = once(s, HEAD_LAB, HEAD_LIVE)

# The italic files are Google's build, not the site's own italic, so they
# have their own names in assets/fonts/. Five references: one preload and
# four @font-face rules.
n = s.count("/assets/fonts/ebgaramond-italic-google-")
if n != 5:
    sys.exit(f"expected 5 italic font references, found {n}")

# Tailwind: compile in place of the CDN. The block is the comment, the
# pinned CDN script and the config script, and it must be there once.
# Not minified: the minifier merges rules and rewrites rgb(... / .25) as
# 8-digit hex, which moved a pill's edge by 2 levels of 255 against the
# lab. Compacted instead (below), the output is the CDN's own, rule for
# rule, for 0.2 KB more once compressed.
TW = re.compile(
    r'  <!-- Tailwind CSS via its CDN.*?-->\n'
    r'  <script src="https://cdn\.tailwindcss\.com/(\d+\.\d+\.\d+)"></script>\n'
    r'  <script>\n    tailwind\.config = (\{.*?\})\s*</script>\n', re.S)
found = TW.findall(s)
if len(found) != 1:
    sys.exit(f"expected one pinned Tailwind CDN block in the lab, found {len(found)}")
version, config = found[0]
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    (tmp / "tailwind.config.js").write_text(
        f"const c = {config};\nc.content = [{str(SRC / 'index.html')!r}];\n"
        "module.exports = c;\n", encoding="utf-8")
    (tmp / "in.css").write_text(
        "@tailwind base;\n@tailwind components;\n@tailwind utilities;\n",
        encoding="utf-8")
    run = subprocess.run(
        ["npx", "--yes", f"tailwindcss@{version}", "-c", "tailwind.config.js",
         "-i", "in.css", "-o", "out.css"],
        cwd=tmp, capture_output=True, text=True)
    if run.returncode != 0:
        sys.exit("tailwind failed:\n" + run.stderr[-2000:])
    css = (tmp / "out.css").read_text(encoding="utf-8")
# Compact without minifying: drop every comment but the licence, and turn
# each run of whitespace that holds a line break into one space. CSS reads
# whitespace that way outside strings, and no string in this output spans
# a line, so the rules are unchanged: 33 KB becomes 26 KB, 4.9 KB gzipped
# against the minifier's 4.7.
css = re.sub(r"/\*[\s\S]*?\*/",
             lambda m: m.group(0) if "tailwindcss v" in m.group(0) else "", css)
css = re.sub(r"\s*\n\s*", " ", css).strip()
if len(css) < 5000 or "</style" in css:
    sys.exit(f"compiled CSS looks wrong ({len(css)} bytes)")
s = TW.sub("", s, count=1)
s = once(s, "</head>", f"""  <!-- Tailwind {version}, compiled from the lab's classes and config by
       _tools/lab/promote_bid_visuals.py. Last in the head, where the
       lab's CDN puts the CSS it writes, so the cascade is the same. -->
  <style>{css}</style>
</head>""")

# Checks: nothing still points into the lab, nothing still asks to be
# left out of search, no dashes, and the style blocks are balanced.
if re.search(r'(?:href|src)="/_?lab/|url\(/_?lab/', s):
    sys.exit("home page still links into a lab")
for bad in ("noindex", "—", "–", "cdn.tailwindcss.com", "tailwind.config"):
    if bad in s:
        sys.exit(f"home page still carries {bad!r}")
for block in re.findall(r"<style>(.*?)</style>", s, re.S):
    # Strip whole comments first, then look for a stray half. Counting
    # openers against closers misreads minified CSS, where the licence
    # comment's `*/` runs into the next rule's `*` as `*/*`.
    rest = re.sub(r"/\*.*?\*/", "", block, flags=re.S)
    if "/*" in rest or "*/" in rest or rest.count("{") != rest.count("}"):
        sys.exit("unbalanced comment or brace in a <style> block")

DST.write_text(s, encoding="utf-8")
print(f"wrote index.html with Tailwind {version} compiled in ({len(css):,} bytes of CSS)")
