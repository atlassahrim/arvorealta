"""Write lab/home/index.html from index.html.

Every change is a literal replacement that must match exactly once, so a
change to the live page that moves one of these strings fails loudly here
instead of producing a lab that silently differs in some other way.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "index.html").read_text(encoding="utf-8")
out = src

def sub(old, new, count=1):
    global out
    n = out.count(old)
    if n != count:
        sys.exit(f"expected {count} of {old[:70]!r}, found {n}")
    out = out.replace(old, new)

def cut(pattern):
    """Remove one line matching a regex."""
    global out
    rx = re.compile(pattern, re.M)
    if len(rx.findall(out)) != 1:
        sys.exit(f"expected one line for {pattern!r}")
    out = rx.sub("", out, count=1)

# ── head: a sandbox, not a second index.html ───────────────────────────
sub("<title>Arvorealta · Document standards for public tenders</title>",
    "<title>Lab: home</title>\n<meta name=\"robots\" content=\"noindex, nofollow\">")
cut(r'^<link rel="canonical".*\n')
og = re.compile(r'^<meta property="og:[a-z:]+".*\n', re.M)
assert len(og.findall(out)) == 7, "expected seven Open Graph tags"
out = og.sub("", out)
cut(r'^<meta name="twitter:card".*\n')
# the description was written twice; the second copy goes
desc = '<meta name="description" content="Public buyers score the documents you hand in. Document standards for industrial manufacturers bidding into Nordic public tenders.">\n'
assert out.count(desc) == 2, "expected the description twice"
first = out.index(desc); second = out.index(desc, first + 1)
out = out[:second] + out[second + len(desc):]
# two preloads for fonts the page never draws: no italic EB Garamond on this
# page, and no character outside the latin subset
cut(r'^<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/ebgaramond-italic-latin\.woff2" crossorigin>\n')
cut(r'^<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/ebgaramond-latin-ext\.woff2" crossorigin>\n')

# ── the rail: seven folds ──────────────────────────────────────────────
sub('''  <a href="#top"   data-rail><span data-t="_r0">Bids</span><i></i></a>
  <a href="#open"  data-rail><span data-t="_r1">Tender</span><i></i></a>
  <a href="#weigh" data-rail><span data-t="_r3">Scored</span><i></i></a>
  <a href="#price" data-rail><span data-t="_r4">Cost</span><i></i></a>
  <a href="#start" data-rail><span data-t="_r5">Start</span><i></i></a>''',
'''  <a href="#top"   data-rail><span data-t="_r0">Bids</span><i></i></a>
  <a href="#work"  data-rail><span data-t="lab.rWork">Picture</span><i></i></a>
  <a href="#open"  data-rail><span data-t="_r1">Tender</span><i></i></a>
  <a href="#weigh" data-rail><span data-t="_r3">Scored</span><i></i></a>
  <a href="#how"   data-rail><span data-t="lab.rHow">How</span><i></i></a>
  <a href="#price" data-rail><span data-t="_r4">Cost</span><i></i></a>
  <a href="#start" data-rail><span data-t="_r5">Start</span><i></i></a>''')

# ── the hero: the second action goes to the work ───────────────────────
sub('<a class="act act-line" href="#open" data-t="hero.second">See the open tender</a>',
    '<a class="act act-line" href="#work" data-t="hero.second">See the big picture</a>')

# ── fold II, new: the work, right under the hero ───────────────────────
# ── the owner's diagram of 2 December, drawn as two inline SVGs ─────────
#    Purpose, brand and documents on one straight line of clarity; a loop
#    between each pair where time is lost; to the left the line resolves
#    into time back and beauty, which returns to the purpose. One wide
#    drawing and one tall one, because the wide one shrunk to a phone
#    would set its labels at four pixels.
def _loop(x0, y1, y2, w=200, h=28):
    m = (y1 + y2) / 2; cx = x0 + w * .35
    return (f"M{x0},{y1} C{x0+w*.18},{y1} {x0+w*.25},{m-h*.85} {cx},{m} "
            f"C{x0+w*.45},{m+h*.85} {x0+w*.6},{m+h} {x0+w*.75},{m+h} "
            f"C{x0+w*.92},{m+h} {x0+w},{m+h*.5} {x0+w},{m} "
            f"C{x0+w},{m-h*.5} {x0+w*.92},{m-h} {x0+w*.75},{m-h} "
            f"C{x0+w*.6},{m-h} {x0+w*.45},{m-h*.85} {cx},{m} "
            f"C{x0+w*.25},{m+h*.85} {x0+w*.18},{y2} {x0},{y2}")
def _brace(x, y, h, q=9):
    return (f"M{x},{y-h} q{q},0 {q},{q} v{h-2*q} q0,{q} {q},{q} "
            f"q-{q},0 -{q},{q} v{h-2*q} q0,{q} -{q},{q}")
def _chev(x, y, d, s=5):
    """a small arrowhead on the straight line, pointing d = -1 left, 1 right, 2 down"""
    if d == 2: return f'<path d="M{x-s},{y-s/2} L{x},{y+s/2} L{x+s},{y-s/2}" class="dl"/>'
    return f'<path d="M{x-d*s/2},{y-s} L{x+d*s/2},{y} L{x-d*s/2},{y+s}" class="dl"/>'
_NODES = [("lab.dP", "Purpose"), ("lab.dB", "Brand"), ("lab.dD", "Documents")]
_LOOPS = [(["Money", "Sales", "Prestige"], "a"), (["Rework", "Lost intel", "Lost pipeline"], "b")]
def diagram_wide():
    W, H, X = 1200, 352, 440
    ys = [58, 183, 308]
    o = [f'<svg class="dia dia-w" viewBox="0 0 {W} {H}" preserveAspectRatio="xMinYMid meet" aria-hidden="true">',
         '<defs><marker id="ahw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="9" markerHeight="9" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#BD9059"/></marker></defs>',
         f'<path d="M{X},{ys[0]} V{ys[2]}" class="dl"/>']
    o += [f'<circle cx="{X}" cy="{y}" r="4.5" class="dd"/>' for y in ys]
    o += [f'<text class="dn" x="{X+26}" y="{y}" dominant-baseline="central" font-size="44" data-t="{k}">{t}</text>'
          for y, (k, t) in zip(ys, _NODES)]
    for a, c in ((ys[0], ys[1]), (ys[1], ys[2])):
        mid = (a + c) / 2
        o.append(f'<text class="dm dq" x="{X-15}" y="{mid}" font-size="11" text-anchor="middle" '
                 f'transform="rotate(-90 {X-15} {mid})" data-t="lab.dClarity">Clarity</text>')
    pts = [(X-140, "lab.dRes", "Resolution"), (X-280, "lab.dTime", "Time back"), (X-400, "lab.dBeauty", "Beauty")]
    o.append(f'<path d="M{X},{ys[1]} H{pts[-1][0]}" class="dl"/>')
    prev = X
    for x, k, t in pts:
        o.append(_chev((prev + x) / 2, ys[1], -1))
        o.append(f'<circle cx="{x}" cy="{ys[1]}" r="4.5" class="dd"/>')
        o.append(f'<text class="dm" x="{x}" y="{ys[1]+30}" font-size="15" text-anchor="middle" data-t="{k}">{t}</text>')
        prev = x
    bx = pts[-1][0]
    o.append(f'<path d="M{bx},{ys[1]-12} C{bx},{ys[0]-34} {X-210},{ys[0]-52} {X-16},{ys[0]-4}" class="da" marker-end="url(#ahw)"/>')
    x0 = 712
    for (words, g), (a, c) in zip(_LOOPS, ((ys[0], ys[1]), (ys[1], ys[2]))):
        y1, y2 = a + 12, c - 12; m = (a + c) / 2
        o.append(f'<path d="{_loop(x0, y1, y2)}" class="dlp"/>')
        o += [f'<circle cx="{x0}" cy="{y}" r="3" class="ddp"/>' for y in (y1, y2)]
        o.append(f'<text class="dm dq" x="{x0+150}" y="{m}" dominant-baseline="central" font-size="11" '
                 f'text-anchor="middle" data-t="lab.dLost">Time lost</text>')
        o += [f'<text class="dm dw" x="{x0+232}" y="{m+(i-1)*28}" dominant-baseline="central" font-size="14" '
              f'data-t="lab.d{g}{i}">{w}</text>' for i, w in enumerate(words)]
        o.append(f'<path d="{_brace(x0+392, m, 42)}" class="dbr"/>')
        o.append(f'<text class="de" x="{x0+420}" y="{m-13}" dominant-baseline="central" font-size="24" data-t="lab.dErr1">Exposure</text>')
        o.append(f'<text class="de" x="{x0+420}" y="{m+14}" dominant-baseline="central" font-size="24" data-t="lab.dErr2">to error</text>')
    o.append('</svg>')
    return "".join(o)
def diagram_phone():
    W, H, X = 360, 640, 52
    ys, yr = [52, 232, 412], 532
    o = [f'<svg class="dia dia-p" viewBox="0 0 {W} {H}" aria-hidden="true">',
         '<defs><marker id="ahp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#BD9059"/></marker></defs>',
         f'<path d="M{X},{ys[0]} V{yr} H{W-50}" class="dl"/>']
    o += [f'<circle cx="{X}" cy="{y}" r="4" class="dd"/>' for y in ys]
    o += [f'<text class="dn" x="{X+18}" y="{y}" dominant-baseline="central" font-size="32" data-t="{k}">{t}</text>'
          for y, (k, t) in zip(ys, _NODES)]
    mid = (ys[0] + ys[2]) / 2
    o.append(f'<text class="dm dq" x="{X-13}" y="{mid}" font-size="9.5" text-anchor="middle" '
             f'transform="rotate(-90 {X-13} {mid})" data-t="lab.dClarity">Clarity</text>')
    o.append(_chev(X, (ys[2] + yr) / 2, 2, 4.5))
    pts = [(X+86, "lab.dRes", "Resolution"), (X+176, "lab.dTime", "Time back"), (W-50, "lab.dBeauty", "Beauty")]
    prev = X
    for x, k, t in pts:
        o.append(_chev((prev + x) / 2, yr, 1, 4.5))
        o.append(f'<circle cx="{x}" cy="{yr}" r="4" class="dd"/>')
        o.append(f'<text class="dm" x="{x}" y="{yr+24}" font-size="10.5" text-anchor="middle" data-t="{k}">{t}</text>')
        prev = x
    bx = pts[-1][0]
    o.append(f'<path d="M{bx},{yr+40} C{bx},{yr+80} 14,{yr+80} 14,{yr-60} V{ys[0]+40} C14,{ys[0]} 20,{ys[0]} {X-12},{ys[0]}" class="da" marker-end="url(#ahp)"/>')
    for (words, g), (a, c) in zip(_LOOPS, ((ys[0], ys[1]), (ys[1], ys[2]))):
        y1, y2 = a + 30, c - 30; m = (a + c) / 2; x0 = X + 30
        o.append(f'<path d="{_loop(x0, y1, y2, w=150, h=26)}" class="dlp"/>')
        o += [f'<circle cx="{x0}" cy="{y}" r="2.5" class="ddp"/>' for y in (y1, y2)]
        o.append(f'<text class="dm dq" x="{x0+112}" y="{m}" dominant-baseline="central" font-size="8.5" '
                 f'text-anchor="middle" data-t="lab.dLost">Time lost</text>')
        o += [f'<text class="dm dw" x="{X+196}" y="{m-34+i*20}" dominant-baseline="central" font-size="10" '
              f'data-t="lab.d{g}{i}">{w}</text>' for i, w in enumerate(words)]
        o.append(f'<text class="de" x="{X+196}" y="{m+36}" dominant-baseline="central" font-size="15" data-t="lab.dErr">Exposure to error</text>')
    o.append('</svg>')
    return "".join(o)

WORK = '''
<!-- LAB · fold II is the owner's big picture (2 December): the proof is
     seeing the whole line, and the marks are the shallow layer under it -->
<section class="work" id="work" data-tone="dark" aria-labelledby="workH2">
  <div class="wrap">
    <p class="eyebrow rv" data-t="lab.workEyebrow">The big picture</p>
    <h2 class="rv" id="workH2" data-t="lab.workH2">Clarity gives you your time back.</h2>
    <p class="sr" data-t="lab.diaAlt">Purpose, brand and documents, joined by one straight line of clarity.</p>
    <div class="lw-dia">''' + diagram_wide() + diagram_phone() + '''</div>
    <div class="lw-say">
      <p class="lw-never"><span data-t="lab.n1">Purpose is never money.</span> <span data-t="lab.n2">A brand is never its assets.</span> <span data-t="lab.n3">Documents are never the information.</span></p>
      <p class="lw-body" data-t="lab.feed">Each one matters only because it serves the purpose.</p>
    </div>
    <p class="lw-row"><span class="lw-lbl" data-t="lab.rowL">Marks drawn for</span>
      <a href="/brand/">Turvatikas</a><a href="/brand/">Figueiredo &amp; Velloso</a><a href="/brand/">Machado Gobbo</a><a href="/brand/">Boaventura Noleto Souza Souto</a><a href="/brand/">Wright Minussi</a><a href="/brand/">Venner Advice</a><a href="/brand/">Ilha dos Remédios</a><a href="/brand/">Offrire</a><a href="/brand/">Autotrac</a></p>
  </div>
</section>
'''
sub("\n<!-- ACT III ─", WORK + "\n<!-- ACT III ─")

# ── fold V, new: how it works, between the weights and the price ───────
HOW = '''
<!-- LAB · how the free step works, and who reads the page -->
<section class="how" id="how" data-tone="light" aria-labelledby="howH2">
  <div class="wrap">
    <p class="eyebrow rv" data-t="lab.howEyebrow">How it works</p>
    <h2 class="rv" id="howH2" data-t="lab.howH2">One page in. A scored page back.</h2>
    <ol class="lh-steps">
      <li><i>01</i><b data-t="lab.s1T">Send one page</b><span data-t="lab.s1P">From a tender you lost: a method statement, a quality section, a capability answer. PDF, Word or a photo of the page.</span></li>
      <li><i>02</i><b data-t="lab.s2T">It comes back scored</b><span data-t="lab.s2P">Against the criteria it was judged on, with the points located and a note on what the next bid should carry.</span></li>
      <li><i>03</i><b data-t="lab.s3T">You decide</b><span data-t="lab.s3P">Stop there, or have the whole document rebuilt. Nothing is paid until you have approved the final files.</span></li>
    </ol>
    <div class="lh-trust">
      <div><p class="lw-lbl" data-t="lab.t1L">Who reads it</p><p class="draft" data-t="lab.t1P">Atlas Sahrim, the designer who answers your email. Nobody else.</p></div>
      <div><p class="lw-lbl" data-t="lab.t2L">What happens to the file</p><p class="draft" data-t="lab.t2P">It is used for your score and nothing else, and deleted within 30 days.</p></div>
      <div class="lh-act"><button class="act act-grad" data-cta data-t="cta">Get your page scored</button></div>
    </div>
  </div>
</section>
'''
sub("\n<!-- ACT V ─", HOW + "\n<!-- ACT V ─")

# ── the close keeps its own markup; a dotted underline anywhere on the page
#    marks a promise only the owner can make, explained in CLAUDE.md ──────
sub("<main>\n", "<main>\n<!-- LAB: a dotted underline (.draft) marks a promise to confirm before promotion -->\n")

# ── strings: new and changed copy, English in all three languages until it
#    is approved, then translated once rather than three times ───────────
LAB_JS = r'''
/* ══ LAB strings ═════════════════════════════════════════════════════════
   New and changed copy, flat keys. English in all three languages until
   the owner approves it: translating a line twice is the cost of
   translating it before it is settled. setLang reads this first. */
const LAB = {
  "lab.rWork": "Picture", "lab.rHow": "How",
  "hero.eyebrow": "Tender documents and brand identity",
  "hero.sub": "Arvorealta designs the documents and marks a company is judged by. Public buyers score what you hand in.",
  "hero.second": "See the big picture",
  "lab.workEyebrow": "The big picture",
  "lab.workH2": "Clarity gives you your time back.",
  "lab.diaAlt": "Purpose, brand and documents, joined by one straight line of clarity. Between each pair is a loop where time is lost: mistaking the purpose for money, sales or prestige, and the documents for rework, lost intel and a lost pipeline. Each loop is an exposure to error. To the left the straight line resolves: the time comes back, and with it beauty, which returns to the purpose.",
  "lab.dP": "Purpose", "lab.dB": "Brand", "lab.dD": "Documents", "lab.dClarity": "Clarity",
  "lab.dRes": "Resolution", "lab.dTime": "Time back", "lab.dBeauty": "Beauty", "lab.dLost": "Time lost",
  "lab.da0": "Money", "lab.da1": "Sales", "lab.da2": "Prestige",
  "lab.db0": "Rework", "lab.db1": "Lost intel", "lab.db2": "Lost pipeline",
  "lab.dErr1": "Exposure", "lab.dErr2": "to error", "lab.dErr": "Exposure to error",
  "lab.n1": "Purpose is never money.", "lab.n2": "A brand is never its assets.", "lab.n3": "Documents are never the information.",
  "lab.feed": "Each one matters only because it serves the purpose. If your purpose is to feed people, they have to find you and recognise you, and you have to give them a useful way to get the food. When all of that is fast, there is time to do it beautifully, and doing it beautifully is a sign of health.",
  "lab.rowL": "Marks drawn for",
  "lab.howEyebrow": "How it works",
  "lab.howH2": "One page in.<br>A scored page back.",
  "lab.s1T": "Send one page",
  "lab.s1P": "From a tender you lost: a method statement, a quality section, a capability answer. PDF, Word or a photo of the page.",
  "lab.s2T": "It comes back scored",
  "lab.s2P": "Against the criteria it was judged on, with the points located and a note on what the next bid should carry.",
  "lab.s3T": "You decide",
  "lab.s3P": "Stop there, or have the whole document rebuilt. Nothing is paid until you have approved the final files.",
  "lab.t1L": "Who reads it",
  "lab.t1P": "Atlas Sahrim, the designer who answers your email. Nobody else.",
  "lab.t2L": "What happens to the file",
  "lab.t2P": "It is used for your score and nothing else, and deleted within 30 days.",
  "ladder.lede": "Every tier credits into the one above it. Credits never expire. You pay once you have approved the final files.",
  "close.body": "Send one page from a tender you lost. It comes back scored against the criteria it was judged on, with a note on what the next one should carry."
};
/* the strings that are rendered rather than bound, set in every language */
for (const l of LANGS) {
  STR[l].gate[0] = ["Who this is for", "Manufacturers in public tenders, and law firms with a new name."];
  STR[l].open.eyebrow = "How we read a tender";
  STR[l].open.h2 = "Every tender hides its points.<br>In this one, 30 sit on four answers.";
  STR[l].ladder.tiers[2].note = "Can be the first step. Your €2,400 credited if you started with the standard.";
  STR[l].ladder.tiers[2].draft = true;
  STR[l].form.fileHint = "PDF, Word or an image of the page. Up to 10 MB. Read by one person, deleted within 30 days.";
}
'''
sub("\nconst $  = s => document.querySelector(s);", LAB_JS + "\nconst $  = s => document.querySelector(s);")

# setLang reads LAB before anything else
sub("    const v = (EXTRA[LANG] && EXTRA[LANG][k] != null) ? EXTRA[LANG][k] : dig(t, k);",
    "    const v = LAB[k] != null ? LAB[k] : (EXTRA[LANG] && EXTRA[LANG][k] != null) ? EXTRA[LANG][k] : dig(t, k);")
# the identity tier's note is a draft and says so
sub('        <p class="note">${esc(x.note)}</p>',
    '        <p class="note${x.draft ? " draft" : ""}">${esc(x.note)}</p>')

# ── styles, appended last so they win at equal specificity ─────────────
CSS = (pathlib.Path(__file__).parent / "home.css").read_text(encoding="utf-8")
sub("\n</style>\n</head>", "\n" + CSS + "\n</style>\n</head>")

dest = ROOT / "lab" / "home" / "index.html"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(out, encoding="utf-8")

# the trap CLAUDE.md records: count comment openers and braces after a splice
css = re.findall(r"<style[^>]*>(.*?)</style>", out, re.S)[0]
assert css.count("/*") == css.count("*/"), "comment openers and closers differ"
assert css.count("{") == css.count("}"), "braces differ"
print("written", dest, len(out), "bytes")
