"""Write _lab/premium/index.html from page.html with the scroll-craft engine
inlined, so the sandbox is one self-contained file. Run from anywhere:

    python3 _scrollcraft/builds/premium-home/build.py
"""
import pathlib, re, sys

here = pathlib.Path(__file__).resolve().parent
root = here.parents[2]
page = (here / "page.html").read_text()
css = (here / "scrollcraft.css").read_text()
js = (here / "scrollcraft.js").read_text()

for mark in ("/*@ENGINE_CSS@*/", "/*@ENGINE_JS@*/"):
    if page.count(mark) != 1:
        sys.exit(f"{mark} must appear exactly once in page.html")
out = page.replace("/*@ENGINE_CSS@*/", css).replace("/*@ENGINE_JS@*/", js)

# The style blocks are counted, because a stray comment opener has blanked a
# whole stylesheet on this site before without a single error.
for block in re.findall(r"<style>(.*?)</style>", out, re.S):
    if block.count("/*") != block.count("*/"):
        sys.exit("unbalanced comment in a <style> block")
    if block.count("{") != block.count("}"):
        sys.exit("unbalanced braces in a <style> block")
if "—" in out.split("<script>")[0] or "—" in re.sub(r"<script>.*?</script>", "", out, flags=re.S):
    sys.exit("an em dash is in the page")

# Behind the underscore since 14 December, when lab/premium/ came off the
# site at the owner's word: a rerun never publishes it again.
dest = root / "_lab" / "premium" / "index.html"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(out)
print(f"wrote {dest.relative_to(root)}  {len(out.encode()):,} bytes")
