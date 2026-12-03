"""Write lab/home/index.html from index.html.

Every change is a literal replacement that must match exactly once, so a
change to the live page that moves one of these strings fails loudly here
instead of producing a lab that silently differs in some other way.
"""
import math, pathlib, re, sys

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
# ── the owner's framework, as a scan (3 December) ──────────────────────
#    Drawn in the language of his reference, an x-ray readout with
#    callouts. The company is a spine of three layers, purpose, brand and
#    documents, and the straight line through them is the clarity. Two
#    loops hang off it between the layers, where the time goes round. The
#    line runs on, gives the time back and makes room for beauty, and the
#    faint arc on the left takes beauty back to the purpose. Each layer has
#    a callout saying what it is never, lettered A to D at the right edge
#    the way the reference letters its readings; each loop has one saying
#    what it costs. One wide drawing from 900px, one tall one below it,
#    because the wide one at phone width sets its labels at four pixels.
def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")
#   kind, letter, name key, name, sub key, sub, [outcome key, outcome]
_ROWS = [
    ("s", "A", "lab.hP",  "Purpose",       "lab.hPs",  "Never money"),
    ("l", "1", "lab.hL1", "Built to sell", "lab.hL1s", "Money · sales · prestige", "lab.hO1", "Time lost"),
    ("s", "B", "lab.hB",  "Brand",         "lab.hBs",  "Never the assets"),
    ("l", "2", "lab.hL2", "Loose intel",   "lab.hL2s", "Rework · a loose pipeline", "lab.hO2", "Exposure to error"),
    ("s", "C", "lab.hD",  "Documents",     "lab.hDs",  "Never just the information"),
    ("s", "D", "lab.hY",  "Beauty",        "lab.hYs",  "Feeds the purpose"),
]
def _lead(x0, y0, bx, y1, x1, r=7):
    """a callout leader: across from the spine, one 45 degree bend, across to the label"""
    dy = y1 - y0
    if abs(dy) < .5:
        return f"M{_n(x0)},{_n(y0)} H{_n(x1)}"
    s = 1 if dy > 0 else -1
    k = r / 2 ** .5
    ex = bx + abs(dy)
    return (f"M{_n(x0)},{_n(y0)} H{_n(bx - r)} Q{_n(bx)},{_n(y0)} {_n(bx + k)},{_n(y0 + s * k)} "
            f"L{_n(ex - k)},{_n(y1 - s * k)} Q{_n(ex)},{_n(y1)} {_n(ex + r)},{_n(y1)} H{_n(x1)}")
def _diamond(x, y, s):
    return (f'<path class="hx-dm" d="M{_n(x)},{_n(y - s)} L{_n(x + s)},{_n(y)} L{_n(x)},{_n(y + s)} L{_n(x - s)},{_n(y)} Z"/>'
            f'<circle class="hx-dc" cx="{_n(x)}" cy="{_n(y)}" r="{_n(s * .34)}"/>')
def _lasso(x, y, rx, ry):
    """a loop that leaves the spine at (x, y) and comes back to it"""
    return f"M{_n(x)},{_n(y)} a{rx},{ry} 0 0 0 {2 * rx},0 a{rx},{ry} 0 0 0 {-2 * rx},0"
def _plus(x, y, s=4):
    return f'<path class="hx-px" d="M{_n(x - s)},{_n(y)} H{_n(x + s)} M{_n(x)},{_n(y - s)} V{_n(y + s)}"/>'
def _ticks(sx, cy, rx, ry, step=5, every=6, short=4, long=9):
    o = []
    for i in range(1, int(180 / step)):
        f = math.radians(90 + i * step)
        px, py = sx + rx * math.cos(f), cy + ry * math.sin(f)
        nx, ny = math.cos(f) / rx, math.sin(f) / ry
        m = math.hypot(nx, ny); nx, ny = nx / m, ny / m
        ln = long if i % every == 0 else short
        o.append(f"M{_n(px + nx * 3)},{_n(py + ny * 3)} L{_n(px + nx * (3 + ln))},{_n(py + ny * (3 + ln))}")
    return f'<path class="hx-tk" d="{" ".join(o)}"/>'

def _scan(g):
    """one drawing from a geometry: g holds every measure that differs"""
    SX, RX, RY, CY = g["sx"], g["rx"], g["ry"], g["cy"]
    W, H, LX, suf = g["w"], g["h"], g["lx"], g["id"]
    O, R = g["origins"], g["rows"]
    y0, yD = O[0], O[-1]
    vb = g.get("vx", 0)
    pa = ' preserveAspectRatio="xMinYMid meet"' if vb else ""
    o = [f'<svg class="dia hx {g["cls"]}" viewBox="{vb} 0 {W - vb} {H}"{pa} data-speed="{g["speed"]}" aria-hidden="true">',
         f'<defs><radialGradient id="hxg-{suf}"><stop offset="0" stop-color="#C9D6D2" stop-opacity=".11"/>'
         f'<stop offset=".55" stop-color="#C9D6D2" stop-opacity=".04"/><stop offset="1" stop-color="#C9D6D2" stop-opacity="0"/></radialGradient>'
         f'<path id="hxa-{suf}" d="M{SX},{_n(CY + RY - g["ti"])} A{RX - g["ti"]},{RY - g["ti"]} 0 0 1 {SX},{_n(CY - RY + g["ti"])}"/></defs>',
         f'<ellipse cx="{SX}" cy="{CY}" rx="{g["glow"][0]}" ry="{g["glow"][1]}" fill="url(#hxg-{suf})"/>']
    o += [_plus(x, y) for x, y in g["plus"]]
    # the way back: beauty to purpose, faint, with its own measure
    arc = f"M{SX},{yD} A{RX},{RY} 0 0 1 {SX},{y0}"
    o.append(_ticks(SX, CY, RX, RY))
    o.append(f'<path class="hx-arc" d="{arc}"/><path class="hx-arc-hot" d="{arc}"/><path class="hx-run" data-run="arc" d="{arc}"/>')
    o.append(f'<text class="hx-at" font-size="{g["fa"]}"><textPath href="#hxa-{suf}" startOffset="50%" text-anchor="middle" data-t="lab.hArc">Few see this line</textPath></text>')
    # the scan line rides with the pulse down the spine
    o.append(f'<line class="hx-scan" x1="{g["scan"][0]}" x2="{g["scan"][1]}" y1="0" y2="0"/>')
    for (kind, *row), oy, ry in zip(_ROWS, O, R):
        lt, k, t, ks, ts = row[:5]
        bx = g["bends"].get(lt)
        if kind == "s":
            x0 = SX + (g["ret"] + 5 if lt == "A" else 9)
            d = _lead(x0, oy, bx, ry, LX - g["le"]) if bx else f"M{_n(x0)},{oy} H{LX - g['le']}"
            beauty = " hx-beauty" if lt == "D" else ""
            o.append(f'<g class="hx-row{beauty}" data-row="{lt}" data-y="{oy}">')
            o.append(f'<path class="hx-ld" d="{d}"/><path class="hx-hot" d="{d}"/>')
            o.append(f'<rect class="hx-br" x="{LX - g["br"]}" y="{ry - g["bh"] / 2}" width="{g["bw"]}" height="{g["bh"]}"/>')
            b = g["box"]
            o.append(f'<rect class="hx-bx" x="{_n(LX - g["bo"])}" y="{_n(ry - b / 2)}" width="{b}" height="{b}"/>'
                     f'<rect class="hx-bd" x="{_n(LX - g["bo"] + b / 2 - 1.5)}" y="{_n(ry - 1.5)}" width="3" height="3"/>')
            o.append(f'<text class="hx-nm" x="{LX + g["tx"]}" y="{ry - 3}" font-size="{g["fn"]}" data-t="{k}">{t}</text>')
            o.append(f'<text class="hx-sb" x="{LX + g["tx"]}" y="{_n(ry + g["sy"])}" font-size="{g["fs"]}" data-t="{ks}">{ts}</text>')
            if g.get("cont"):
                c0, c1 = g["cont"]
                o.append(f'<path class="hx-ct" d="M{c0},{ry} H{c1}"/><rect class="hx-bd" x="{c1}" y="{ry - 2}" width="4" height="4"/>')
                o.append("".join(f'<circle class="hx-gd" cx="{c0 + 20 + i * 14}" cy="{ry + 11}" r="1.1"/>' for i in range(9)))
            o.append(f'<text class="hx-let" x="{g["lx2"]}" y="{_n(ry + g["fl"] * .36)}" font-size="{g["fl"]}" text-anchor="{g["la"]}">{lt}</text>')
            o.append(_diamond(SX, oy, g["dm"]))
            o.append('</g>')
        else:
            ko, to = row[5], row[6]
            lr = g["lasso"]
            x0 = SX + 2 * lr[0]
            d = _lead(x0, oy, bx, ry, LX - g["le"]) if bx else f"M{x0},{oy} H{LX - g['le']}"
            o.append(f'<g class="hx-loop" data-loop="{lt}">')
            o.append(f'<path class="hx-ll" d="{d}"/>')
            o.append(f'<path class="hx-orbit" d="{_lasso(SX, oy, lr[0], lr[1])}"/>')
            o.append(f'<circle class="hx-lo" cx="{LX - g["bo"] + g["box"] / 2}" cy="{ry}" r="3"/>')
            if g.get("cont"):
                o.append(f'<text class="hx-ln" x="{LX + g["tx"]}" y="{ry - 3}" font-size="{g["fln"]}" data-t="{k}">{t}</text>')
                o.append(f'<text class="hx-ls" x="{LX + g["tx"]}" y="{_n(ry + g["sy"])}" font-size="{g["fs"]}" data-t="{ks}">{ts}</text>')
                o.append(f'<path class="hx-lc" d="M{g["cont"][0]},{ry} H{g["ce"]}"/>')
                o.append(f'<text class="hx-out" x="{W - 10}" y="{ry + 4}" font-size="{g["fo"]}" text-anchor="end" data-t="{ko}">{to}</text>')
                o.append(f'<text class="hx-lap" x="{W - 10}" y="{ry + 20}" font-size="{g["fp"]}" text-anchor="end">LAP 00</text>')
            else:
                o.append(f'<text class="hx-ln" x="{LX + g["tx"]}" y="{ry - 9}" font-size="{g["fln"]}" data-t="{k}">{t}</text>')
                o.append(f'<text class="hx-ls" x="{LX + g["tx"]}" y="{ry + 5}" font-size="{g["fs"]}" data-t="{ks}">{ts}</text>')
                o.append(f'<rect class="hx-bd" x="{LX + g["tx"]}" y="{ry + 15}" width="5" height="5"/>')
                o.append(f'<text class="hx-out" x="{LX + g["tx"] + 10}" y="{ry + 20.5}" font-size="{g["fo"]}" data-t="{ko}">{to}</text>')
                o.append(f'<text class="hx-lap" x="{W - 6}" y="{ry + 20.5}" font-size="{g["fp"]}" text-anchor="end">LAP 00</text>')
            o.append(f'<g class="hx-ldot"><circle r="{g["pr"][0] * .7}" class="halo"/><circle r="{g["pr"][1] * .8}" class="core"/></g>')
            o.append(f'<circle class="hx-jn" cx="{SX}" cy="{oy}" r="2.6"/>')
            o.append('</g>')
    # the spine itself, drawn last so it sits over its own leaders
    o.append(f'<path class="hx-sp" d="M{SX},{y0} V{yD}"/><path class="hx-run" data-run="spine" data-y0="{y0}" d="M{SX},{y0} V{yD}"/>')
    tb = g["tb"]
    o.append(f'<text class="hx-tb" x="{SX + 12}" y="{tb}" font-size="{g["ft"]}" data-t="lab.hBack">Time back</text>')
    r = g["ret"]
    o.append(f'<g class="hx-ret"><circle cx="{SX}" cy="{y0}" r="{r}"/>'
             f'<path d="M{SX - r - 6},{y0} H{SX - r - 2} M{SX + r + 2},{y0} H{SX + r + 6} M{SX},{y0 - r - 6} V{y0 - r - 2} M{SX},{y0 + r + 2} V{y0 + r + 6}"/></g>')
    # redraw the diamonds of A and D over the spine
    o.append(f'<g class="hx-pulse"><circle r="{g["pr"][0]}" class="halo"/><circle r="{g["pr"][1]}" class="core"/></g>')
    o.append('</svg>')
    return "".join(o)

WIDE = dict(cls="dia-w", id="w", w=1200, h=430, vx=80, speed=170,
            sx=250, rx=150, ry=135, cy=225, ti=16, glow=(240, 215),
            origins=[90, 138, 186, 234, 282, 360], rows=[42, 114, 186, 258, 330, 402],
            bends={"A": 448, "1": 472, "2": 472, "C": 448, "D": 424},
            lx=620, le=26, br=20, bw=3, bh=22, bo=10, box=9, tx=8, sy=13,
            fn=16, fs=11.5, fln=14, fo=11.5, fp=10, fl=36, fa=10.5, ft=10.5,
            cont=(888, 1146), ce=1030, lx2=1180, la="middle",
            lasso=(66, 17), dm=6, ret=15, tb=326, pr=(12, 4.2),
            scan=(70, 420), plus=[(118, 52), (126, 398), (560, 150), (560, 294), (980, 150)])
PHONE = dict(cls="dia-p", id="p", w=360, h=520, speed=150,
             sx=66, rx=40, ry=216, cy=260, ti=14, glow=(120, 260),
             origins=[44, 128, 212, 296, 380, 476], rows=[44, 128, 212, 296, 380, 476],
             bends={},
             lx=150, le=20, br=15, bw=2.5, bh=20, bo=8, box=7, tx=6, sy=11,
             fn=12.5, fs=8.6, fln=11.5, fo=9, fp=8.5, fl=22, fa=8.5, ft=8.5,
             cont=None, lx2=354, la="end",
             lasso=(26, 15), dm=5, ret=12, tb=432, pr=(9, 3.4),
             scan=(18, 140), plus=[(30, 20), (130, 500)])
def diagram_wide():
    return _scan(WIDE)
def diagram_phone():
    return _scan(PHONE)

WORK = '''
<!-- LAB · fold II is the owner's big picture (2 December): the proof is
     seeing the whole line, and the marks are the shallow layer under it -->
<section class="work" id="work" data-tone="dark" aria-labelledby="workH2">
  <div class="wrap">
    <p class="eyebrow rv" data-t="lab.workEyebrow">The big picture</p>
    <h2 class="rv" id="workH2" data-t="lab.workH2">Clarity gives you your time back.</h2>
    <p class="sr" data-t="lab.diaAlt">Purpose, brand and documents, joined by one straight line of clarity.</p>
    <div class="lw-dia">''' + diagram_wide() + diagram_phone() + '''</div>
    <p class="lw-say lw-body" data-t="lab.feed">A brand built to sell puts money above the purpose.</p>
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
  "lab.diaAlt": "A company read as a spine of three layers, joined by one straight line. Purpose is never money, a brand is never its assets, and documents are never just the information. Between the layers two loops hang off the line: a brand built to sell, which costs time, and information that is not tied to one line of decisions, which leaves you exposed to error. The line runs on, gives the time back and makes room for beauty, and a faint line few see takes beauty back to the purpose.",
  "lab.hP": "Purpose", "lab.hPs": "Never money",
  "lab.hL1": "Built to sell", "lab.hL1s": "Money · sales · prestige", "lab.hO1": "Time lost",
  "lab.hB": "Brand", "lab.hBs": "Never the assets",
  "lab.hL2": "Loose intel", "lab.hL2s": "Rework · a loose pipeline", "lab.hO2": "Exposure to error",
  "lab.hD": "Documents", "lab.hDs": "Never just the information",
  "lab.hY": "Beauty", "lab.hYs": "Feeds the purpose",
  "lab.hBack": "Time back", "lab.hArc": "Few see this line",
  "lab.feed": "A brand built to sell puts money above the purpose. Documents carry hierarchy, sequence, taste and alignment, not just information. Off the line, both become loops. On it the time comes back, and the time makes room for beauty, which a mentality of lack keeps out of sight.",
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
ANIM_JS = r'''
/* ══ LAB · the big picture, in motion ══════════════════════════════════
   A readout, as in the owner's reference. A pulse leaves Purpose and runs
   down the spine with a scan line beside it, and each layer it passes
   lights its callout. At Documents the time comes back, at Beauty the
   pulse turns amber and climbs the faint line to Purpose, and the cycle
   starts again. The two loops run at the same speed the whole time and go
   nowhere, counting their laps. It runs while the drawing is half in view
   and never under reduced motion: nothing is hidden at rest, so the
   drawing is complete without it. */
(function bigPicture(){
  if (reduce || !("IntersectionObserver" in window)) return;
  document.querySelectorAll(".hx").forEach(svg => {
    const q = s => svg.querySelector(s), qa = s => [...svg.querySelectorAll(s)];
    const spine = q('[data-run="spine"]'), arc = q('[data-run="arc"]');
    const pulse = q(".hx-pulse"), scan = q(".hx-scan"), arcHot = q(".hx-arc-hot");
    if (!spine || !arc || !pulse || !scan || !arcHot) return;
    const SPEED = +svg.dataset.speed || 160, HOLD = 1.2, REST = 1.4, BAR = 70;
    const y0 = +spine.dataset.y0;
    const rows = qa("[data-row]").map(g => ({ g, y: +g.dataset.y, hot: g.querySelector(".hx-hot"), lit: 0 }));
    const last = rows[rows.length - 1];
    const loops = qa("[data-loop]").map(g => ({ path: g.querySelector(".hx-orbit"), dot: g.querySelector(".hx-ldot"),
      lap: g.querySelector(".hx-lap"), out: g.querySelector(".hx-out"), n: 0, len: 0 }));
    let LS = 0, LA = 0, raf = 0, on = false, t0 = 0, c0 = 0;
    const fired = new Set();
    const has = c => svg.classList.contains(c);
    const put = (el, path, d) => { const p = path.getPointAtLength(d);
      el.setAttribute("transform", `translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`); return p; };
    const pad = n => String(n % 100).padStart(2, "0");
    function fire(r, amber, now){
      r.g.classList.add("lit"); r.lit = now;
      if (!r.hot || !r.hot.animate) return;
      const L = r.hot.getTotalLength();
      r.hot.classList.toggle("amb", amber);
      r.hot.style.strokeDasharray = `${BAR} ${L + BAR}`;
      r.hot.style.strokeDashoffset = BAR;
      r.hot.animate([{ strokeDashoffset: BAR }, { strokeDashoffset: -L }],
        { duration: 700 + L * 1.4, easing: "cubic-bezier(.3,.55,.25,1)" });
    }
    function clearCycle(){
      svg.classList.remove("going", "scanning", "beauty", "arrived");
      fired.clear(); arcHot.style.strokeDashoffset = LA;
    }
    function stop(){
      on = false; cancelAnimationFrame(raf); clearCycle();
      rows.forEach(r => { r.g.classList.remove("lit"); r.lit = 0; });
      loops.forEach(l => { l.n = 0; if (l.lap) l.lap.textContent = "LAP 00"; });
      svg.classList.remove("live");
    }
    function start(){
      LS = spine.getTotalLength(); LA = arc.getTotalLength();
      arcHot.style.strokeDasharray = `${LA} ${LA}`; arcHot.style.strokeDashoffset = LA;
      loops.forEach(l => { l.len = l.path.getTotalLength(); l.n = 0; });
      on = true; t0 = c0 = performance.now(); svg.classList.add("live");
      raf = requestAnimationFrame(frame);
    }
    function frame(now){
      if (!on) return;
      const t = (now - t0) / 1000;
      for (const l of loops) {
        const d = t * SPEED; put(l.dot, l.path, d % l.len);
        const n = Math.floor(d / l.len);
        if (n !== l.n) {
          l.n = n; if (l.lap) l.lap.textContent = "LAP " + pad(n);
          if (l.out && l.out.animate) l.out.animate([{ fillOpacity: 1 }, { fillOpacity: .55 }], { duration: 650, easing: "ease-out" });
        }
      }
      const c = (now - c0) / 1000 * SPEED;
      if (c < LS) {
        if (!has("going")) svg.classList.add("going", "scanning");
        const p = put(pulse, spine, c);
        scan.setAttribute("transform", `translate(0 ${p.y.toFixed(1)})`);
        for (const r of rows) if (r !== last && !fired.has(r) && r.y - y0 <= c + .5) { fired.add(r); fire(r, false, now); }
      } else if (c < LS + LA) {
        if (!has("beauty")) { svg.classList.add("beauty"); svg.classList.remove("scanning"); fired.add(last); fire(last, true, now); }
        put(pulse, arc, c - LS);
        arcHot.style.strokeDashoffset = (LA - (c - LS)).toFixed(1);
      } else if (!has("arrived")) {
        svg.classList.add("arrived"); svg.classList.remove("going");
        arcHot.style.strokeDashoffset = 0;
        fire(rows[0], true, now);
      } else if (c > LS + LA + SPEED * (HOLD + REST)) {
        clearCycle(); c0 = now;
      } else if (c > LS + LA + SPEED * HOLD && has("beauty")) {
        svg.classList.remove("beauty", "arrived");
      }
      for (const r of rows) if (r.lit && now - r.lit > 1300) { r.g.classList.remove("lit"); r.lit = 0; }
      raf = requestAnimationFrame(frame);
    }
    new IntersectionObserver(es => es.forEach(e => {
      if (e.intersectionRatio >= .5 && !on) start();
      else if (!e.isIntersecting && on) stop();
    }), { threshold: [0, .5] }).observe(svg);
  });
})();
'''
sub('\n})();\n</script>\n</body>', '\n' + ANIM_JS + '})();\n</script>\n</body>')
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
