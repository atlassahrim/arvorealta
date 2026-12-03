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
# ── the owner's framework, drawn as two roads (3 December) ────────────
#    The same three layers, purpose, brand and documents, and two ways down
#    them. On the left the road loops: a brand built to sell, information
#    off the line. On the right it runs straight, gives the time back,
#    makes room for beauty, and beauty returns to the purpose along a faint
#    line few see. The comparison is the drawing. Two dots run both roads at
#    the same speed, so the loop road is late because it is longer, which is
#    the mechanism and not a decoration. One wide drawing and one tall one,
#    because the wide one at phone width sets its labels at four pixels.
def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")
def _fig8(x0, y1, y2, w, h):
    """a figure-of-eight between (x0,y1) and (x0,y2), bulging by w; returns
    the way in, the lobe (which starts and ends at the crossing) and the way out"""
    m = (y1 + y2) / 2; cx = x0 + w * .35
    P = lambda a, b: f"{_n(a)},{_n(b)}"
    way_in = f"C{P(x0+w*.18, y1)} {P(x0+w*.25, m-h*.85)} {P(cx, m)}"
    lobe = (f"C{P(x0+w*.45, m+h*.85)} {P(x0+w*.6, m+h)} {P(x0+w*.75, m+h)} "
            f"C{P(x0+w*.92, m+h)} {P(x0+w, m+h*.5)} {P(x0+w, m)} "
            f"C{P(x0+w, m-h*.5)} {P(x0+w*.92, m-h)} {P(x0+w*.75, m-h)} "
            f"C{P(x0+w*.6, m-h)} {P(x0+w*.45, m-h*.85)} {P(cx, m)}")
    way_out = f"C{P(x0+w*.25, m+h*.85)} {P(x0+w*.18, y2)} {P(x0, y2)}"
    return way_in, lobe, way_out
_NODES = [("lab.dP", "Purpose"), ("lab.dB", "Brand"), ("lab.dD", "Documents")]
_LOOPS = [("lab.dL1", "Built to sell", "lab.dL1s", "Money, sales, prestige"),
          ("lab.dL2", "Loose intel", "lab.dL2s", "Rework, a loose pipeline")]
def _roads(Y, XL, gap, w, h, end):
    """the loop road as drawn (each lobe once) and as run (each lobe twice)"""
    drawn = run = f"M{XL},{Y[0]}"
    for i in (0, 1):
        a, lobe, z = _fig8(XL, Y[i] + gap, Y[i+1] - gap, w, h)
        drawn += f" V{Y[i]+gap} {a} {lobe} {z} V{Y[i+1]}"
        run += f" V{Y[i]+gap} {a} {lobe} {lobe} {z} V{Y[i+1]}"
    return drawn + f" V{end}", run + f" V{end}"
def _dot(cx, cy, r, cls="dd"):
    return f'<circle cx="{_n(cx)}" cy="{_n(cy)}" r="{r}" class="{cls}"/>'
def _pt(cls, halo, core):
    return (f'<g class="pt {cls}"><circle r="{halo}" class="halo"/>'
            f'<circle r="{core}" class="core"/></g>')
def diagram_wide():
    W, H, XL, XR, XC = 1060, 372, 330, 670, 500
    Y = [64, 184, 304]
    XT, XB = 815, 960
    o = [f'<svg class="dia dia-w" viewBox="0 0 {W} {H}" preserveAspectRatio="xMinYMid meet" aria-hidden="true">',
         '<defs><marker id="ahw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs>',
         f'<text class="dm dq" x="{XL}" y="22" font-size="11" text-anchor="middle" data-t="lab.dLoops">Loops</text>',
         f'<text class="dm dq" x="{XR}" y="22" font-size="11" text-anchor="middle" data-t="lab.dClarity">Clarity</text>']
    drawn, run = _roads(Y, XL, 13, -150, 25, 330)
    o.append(f'<path d="{drawn}" class="dlp"/>')
    o.append(f'<path d="{run}" class="dr" data-run="loop"/>')
    for i, (k, t, ks, ts) in enumerate(_LOOPS):
        m = (Y[i] + Y[i+1]) / 2
        o.append(f'<text class="dm dw" x="{XL-172}" y="{_n(m-9)}" font-size="13" text-anchor="end" data-t="{k}">{t}</text>')
        o.append(f'<text class="ds" x="{XL-172}" y="{_n(m+13)}" font-size="14" text-anchor="end" data-t="{ks}">{ts}</text>')
    o.append(f'<text class="de d-lost" x="{XL}" y="352" font-size="22" text-anchor="middle" data-t="lab.dLost">Time lost</text>')
    o.append(f'<text class="dm dq" x="{XL}" y="370" font-size="10" text-anchor="middle" data-t="lab.dErr">Exposure to error</text>')
    o.append(f'<path d="M{XR},{Y[0]} V{Y[2]} H{XB}" class="dl"/>')
    o.append(f'<path d="M{XR},{Y[0]} V{Y[2]} H{XB}" class="dr" data-run="line"/>')
    back = f"M{XB},{Y[2]} C1072,{Y[2]} 1072,{Y[0]} {XR+14},{Y[0]}"
    o.append(f'<path d="{back}" class="da d-arc" marker-end="url(#ahw)"/>')
    o.append(f'<path d="{back}" class="dr" data-run="back"/>')
    o.append(f'<text class="de da-t" x="872" y="{_n((Y[0]+Y[2])/2+6)}" font-size="20" text-anchor="middle" data-t="lab.dFeeds">Beauty feeds the purpose</text>')
    for y in Y:
        o += [_dot(XL, y, 4.5), _dot(XR, y, 4.5)]
    o += [_dot(XT, Y[2], 4.5), _dot(XB, Y[2], 5.5, "dd d-beauty")]
    o.append(f'<text class="dm d-back" x="{XT}" y="{Y[2]+30}" font-size="13" text-anchor="middle" data-t="lab.dBack">Time back</text>')
    o.append(f'<text class="dm d-bt" x="{XB}" y="{Y[2]+30}" font-size="13" text-anchor="middle" data-t="lab.dBeauty">Beauty</text>')
    for j, (y, (k, t)) in enumerate(zip(Y, _NODES)):
        cls = "dn d-purpose" if j == 0 else "dn"
        o.append(f'<text class="{cls}" x="{XC}" y="{y}" dominant-baseline="central" font-size="40" text-anchor="middle" data-t="{k}">{t}</text>')
    o += [_pt("pt-loop", 11, 4.5), _pt("pt-line", 11, 4.5), '</svg>']
    return "".join(o)
def diagram_phone():
    W, H, XL, XR, XC = 360, 496, 84, 276, 180
    Y = [76, 206, 336]
    YT, YB = 404, 470
    o = [f'<svg class="dia dia-p" viewBox="0 0 {W} {H}" aria-hidden="true">',
         '<defs><marker id="ahp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs>',
         f'<text class="dm dq" x="{XL}" y="30" font-size="9.5" text-anchor="middle" data-t="lab.dLoops">Loops</text>',
         f'<text class="dm dq" x="{XR}" y="30" font-size="9.5" text-anchor="middle" data-t="lab.dClarity">Clarity</text>']
    drawn, run = _roads(Y, XL, 12, -56, 21, 392)
    o.append(f'<path d="{drawn}" class="dlp"/>')
    o.append(f'<path d="{run}" class="dr" data-run="loop"/>')
    for i, (k, t, _, _) in enumerate(_LOOPS):
        m = (Y[i] + Y[i+1]) / 2
        o.append(f'<text class="dm dw" x="13" y="{_n(m)}" font-size="8.5" text-anchor="middle" '
                 f'transform="rotate(-90 13 {_n(m)})" data-t="{k}">{t}</text>')
    o.append(f'<text class="de d-lost" x="{XL}" y="418" font-size="17" text-anchor="middle" data-t="lab.dLost">Time lost</text>')
    o.append(f'<text class="dm dq" x="{XL}" y="436" font-size="8" text-anchor="middle" data-t="lab.dErr">Exposure to error</text>')
    o.append(f'<path d="M{XR},{Y[0]} V{YB}" class="dl"/>')
    o.append(f'<path d="M{XR},{Y[0]} V{YB}" class="dr" data-run="line"/>')
    back = f"M{XR},{YB} C346,{YB} 346,{Y[0]} {XR+12},{Y[0]}"
    o.append(f'<path d="{back}" class="da d-arc" marker-end="url(#ahp)"/>')
    o.append(f'<path d="{back}" class="dr" data-run="back"/>')
    o.append(f'<text class="de da-t" x="318" y="{_n((Y[0]+YB)/2)}" font-size="13" text-anchor="middle" '
             f'transform="rotate(-90 318 {_n((Y[0]+YB)/2)})" data-t="lab.dFeeds">Beauty feeds the purpose</text>')
    for y in Y:
        o += [_dot(XL, y, 3.5), _dot(XR, y, 3.5)]
    o += [_dot(XR, YT, 3.5), _dot(XR, YB, 4.5, "dd d-beauty")]
    o.append(f'<text class="dm d-back" x="{XR-14}" y="{YT}" dominant-baseline="central" font-size="10" text-anchor="end" data-t="lab.dBack">Time back</text>')
    o.append(f'<text class="dm d-bt" x="{XR-14}" y="{YB}" dominant-baseline="central" font-size="10" text-anchor="end" data-t="lab.dBeauty">Beauty</text>')
    for j, (y, (k, t)) in enumerate(zip(Y, _NODES)):
        cls = "dn d-purpose" if j == 0 else "dn"
        o.append(f'<text class="{cls}" x="{XC}" y="{y}" dominant-baseline="central" font-size="25" text-anchor="middle" data-t="{k}">{t}</text>')
    o += [_pt("pt-loop", 8, 3.5), _pt("pt-line", 8, 3.5), '</svg>']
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
      <p class="lw-never"><span data-t="lab.n1">Purpose is never money.</span> <span data-t="lab.n2">A brand is never its assets.</span> <span data-t="lab.n3">Documents are never just the information.</span></p>
      <p class="lw-body" data-t="lab.feed">A brand built to sell puts money above the purpose.</p>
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
  "lab.diaAlt": "Purpose, brand and documents, and two roads down them. On the first the road loops: a brand built to sell, and information that is not tied to one line of decisions. It ends in time lost and an exposure to error. On the second the road runs straight. It gives the time back, the time makes room for beauty, and beauty returns to the purpose.",
  "lab.dP": "Purpose", "lab.dB": "Brand", "lab.dD": "Documents",
  "lab.dLoops": "Loops", "lab.dClarity": "Clarity",
  "lab.dL1": "Built to sell", "lab.dL1s": "Money, sales, prestige",
  "lab.dL2": "Loose intel", "lab.dL2s": "Rework, a loose pipeline",
  "lab.dLost": "Time lost", "lab.dErr": "Exposure to error",
  "lab.dBack": "Time back", "lab.dBeauty": "Beauty", "lab.dFeeds": "Beauty feeds the purpose",
  "lab.n1": "Purpose is never money.", "lab.n2": "A brand is never its assets.", "lab.n3": "Documents are never just the information.",
  "lab.feed": "A brand built to sell puts money above the purpose. Documents carry more than information: hierarchy, sequence, taste and alignment. The time a straight line gives back makes room for beauty, and a mentality of lack hides how beauty serves the purpose.",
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
sub('\n})();\n</script>\n</body>', '\n/* ══ LAB · the big picture, in motion ══════════════════════════════════\n   Two dots leave Purpose at the same speed. The one on the loop road takes\n   the longer way round and ends in time lost. The one on the straight\n   road arrives, gives the time back, turns amber at Beauty and returns to\n   Purpose along the faint line few see. It runs when the drawing is half in\n   view and again each time the fold comes back, and never under reduced\n   motion: nothing is hidden at rest, so the drawing is complete without it. */\n(function bigPicture(){\n  if (reduce || !("IntersectionObserver" in window)) return;\n  const SPEED = 230;                       // units of drawing per second, both roads\n  document.querySelectorAll(".dia").forEach(svg => {\n    const q = s => svg.querySelector(s);\n    const runL = q(\'[data-run="loop"]\'), runA = q(\'[data-run="line"]\'), runB = q(\'[data-run="back"]\');\n    const pL = q(".pt-loop"), pA = q(".pt-line"), arc = q(".d-arc");\n    if (!runL || !runA || !runB || !pL || !pA) return;\n    let LL = 0, LA = 0, LB = 0, raf = 0, state = "idle";\n    const put = (g, path, len) => { const p = path.getPointAtLength(len);\n      g.setAttribute("transform", `translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`); };\n    function reset(){\n      cancelAnimationFrame(raf); state = "idle";\n      svg.classList.remove("run", "beauty", "arrived", "lost");\n      pL.style.opacity = pA.style.opacity = ""; arc.style.strokeOpacity = "";\n    }\n    function run(){\n      reset(); state = "running";\n      LL = runL.getTotalLength(); LA = runA.getTotalLength(); LB = runB.getTotalLength();\n      const end = Math.max(LL, LA + LB);\n      put(pL, runL, 0); put(pA, runA, 0);\n      svg.classList.add("run");\n      const t0 = performance.now();\n      (function frame(now){\n        const d = (now - t0) / 1000 * SPEED;\n        if (d < LL) put(pL, runL, d);\n        else if (!svg.classList.contains("lost")) { put(pL, runL, LL); svg.classList.add("lost"); pL.style.opacity = "0"; }\n        if (d < LA) put(pA, runA, d);\n        else {\n          svg.classList.add("beauty");\n          const k = Math.min(1, (d - LA) / LB);\n          put(pA, runB, k * LB);\n          arc.style.strokeOpacity = (.32 + .58 * Math.sin(Math.PI * k)).toFixed(3);\n          if (k >= 1 && !svg.classList.contains("arrived")) {\n            svg.classList.add("arrived"); pA.style.opacity = "0"; arc.style.strokeOpacity = "";\n          }\n        }\n        if (d < end + SPEED * .4) raf = requestAnimationFrame(frame); else state = "done";\n      })(t0);\n    }\n    new IntersectionObserver(es => es.forEach(e => {\n      if (e.intersectionRatio >= .5 && state === "idle") run();\n      else if (!e.isIntersecting && state !== "idle") reset();\n    }), { threshold: [0, .5] }).observe(svg);\n  });\n})();\n})();\n</script>\n</body>')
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
