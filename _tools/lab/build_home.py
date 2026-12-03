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

def between(a, b, new):
    """Replace everything from the one occurrence of a up to the next b."""
    global out
    if out.count(a) != 1:
        sys.exit(f"expected one {a[:70]!r}, found {out.count(a)}")
    i = out.index(a)
    j = out.find(b, i)
    if j < 0:
        sys.exit(f"no {b[:70]!r} after {a[:40]!r}")
    out = out[:i] + new + out[j:]

# ── the page, to the owner's two sketches (3 December) ─────────────────
#    Hero, how it works, the tenders on the radar, the tiers, and a close
#    of questions. The weights fold and the how-it-works fold of 2 December
#    are gone, because the sketches do not carry them.

# ── the rail: five folds ───────────────────────────────────────────────
sub('''  <a href="#top"   data-rail><span data-t="_r0">Bids</span><i></i></a>
  <a href="#open"  data-rail><span data-t="_r1">Tender</span><i></i></a>
  <a href="#weigh" data-rail><span data-t="_r3">Scored</span><i></i></a>
  <a href="#price" data-rail><span data-t="_r4">Cost</span><i></i></a>
  <a href="#start" data-rail><span data-t="_r5">Start</span><i></i></a>''',
'''  <a href="#top"   data-rail><span data-t="lab.r0">Identity</span><i></i></a>
  <a href="#work"  data-rail><span data-t="lab.rWork">How</span><i></i></a>
  <a href="#open"  data-rail><span data-t="lab.rOpen">Tenders</span><i></i></a>
  <a href="#price" data-rail><span data-t="lab.rTiers">Tiers</span><i></i></a>
  <a href="#start" data-rail><span data-t="lab.rStart">Questions</span><i></i></a>''')

# the bar's action is the hero's offer now, the free assessment
sub('''<div class="langs" id="langs" role="group" aria-label="Language"></div>
  <button class="act act-grad" data-cta data-t="cta">''',
    '''<div class="langs" id="langs" role="group" aria-label="Language"></div>
  <button class="act act-grad" data-cta="url" data-t="cta">''')

# ── I · the hero: the owner's line, and a field for the address ────────
#    It stays on the live page's left column rather than the sketch's
#    centre: centred, the stack lands on the man's white shirt, which is
#    the one bright object in the photograph.
#    The field is the one action, written once and used twice: here and at
#    the close. A visible label sits above it, because a placeholder is not
#    a label, and the button says what it does in the bar's own words.
def url_form(fid):
    return f'''<form class="lx-url" id="{fid}" novalidate>
      <label class="lx-lbl" for="{fid}In" data-t="lab.urlLbl">Your website</label>
      <div class="lx-pill">
        <input type="url" id="{fid}In" name="url" inputmode="url" autocomplete="url"
               placeholder="yourcompany.com" spellcheck="false">
        <button type="submit" data-t="cta">Free assessment</button>
      </div>
    </form>'''
between('    <p class="eyebrow" data-t="hero.eyebrow">', '  </div>\n</section>\n\n<!-- ACT III ─', '''    <p class="eyebrow lx-eb" data-t="lab.heroEyebrow">Identity systems</p>
    <h1><span class="ln"><span data-t="lab.h1">Health shows.</span></span></h1>
    <p class="sub" data-t="lab.heroSub">Competence shows in your signature documents.<br>Have a higher standard today.</p>
    ''' + url_form("heroUrl") + '''
''')
# the hero's ten-second loop is 3 MB; the photograph is the floor and paints
# first, and the loop is asked for only once the page has loaded and gone idle.
# A reader on Save-Data or a 2G or 3G connection never gets it: the photograph
# is the whole hero for them
sub('<video id="herov" muted playsinline loop preload="metadata"', '<video id="herov" muted playsinline loop preload="none"')
sub('mountVideo($("#herov"));', '''{ const later = f => "requestIdleCallback" in window ? requestIdleCallback(f, { timeout: 2500 }) : setTimeout(f, 800);
  const nc = navigator.connection, slow = nc && (nc.saveData || /(^|-)2g|3g/.test(nc.effectiveType || ""));
  const go = () => { if (slow) { const v = $("#herov"); if (v) v.remove(); return; } later(() => mountVideo($("#herov"))); };
  if (document.readyState === "complete") go(); else addEventListener("load", go, { once: true }); }''')

# ── fold II, new: the work, right under the hero ───────────────────────
# ── the owner's framework, as a readout (3 December, his third pass) ────
#    Two orbits, after his amber reference. The outer one is the clarity
#    line: purpose, brand and documents sit on it as planets, one size,
#    flat amber in a glow and a ring. The inner one is the beauty line,
#    drawn as the reference's round ruler: a band of dots, a faint rule,
#    ticks, very small numbers turned along it and a scatter of dashes.
#    Every step's leader crosses the beauty line, then bends to its name,
#    and the names float at three places on the right. Between the steps
#    two loops leave the clarity line as weak, broken lines that die before
#    they reach the beauty line, each ending on a small sentence saying
#    what breaks the link. Particles and one glitter band are the texture;
#    there are no background shapes. One wide drawing from 900px, one tall
#    one below it.
def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")
def _hash(i, s):
    v = math.sin(i * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)
#   kind, number, name key, name, sub key, sub. A loop's two parts are one
#   sentence, set on two lines.
_ROWS = [
    ("s", "01", "lab.hP",   "Purpose",              "lab.hPs",  "Never money"),
    ("l", "1",  "lab.hL1a", "Building to sell first", "lab.hL1b", "can break this link."),
    ("s", "02", "lab.hB",   "Brand",                "lab.hBs",  "Never the assets"),
    ("l", "2",  "lab.hL2a", "Having loose intel",   "lab.hL2b", "can break this link."),
    ("s", "03", "lab.hD",   "Documents",            "lab.hDs",  "Never just the information"),
]
def _lead(x0, y0, bx, y1, x1, r=7):
    """a leader: across from the planet, one 45 degree bend, across to the label"""
    dy = y1 - y0
    if bx is None or abs(dy) < .5:
        return f"M{_n(x0)},{_n(y0)} H{_n(x1)}"
    s = 1 if dy > 0 else -1
    k = r / 2 ** .5
    ex = bx + abs(dy)
    return (f"M{_n(x0)},{_n(y0)} H{_n(bx - r)} Q{_n(bx)},{_n(y0)} {_n(bx + k)},{_n(y0 + s * k)} "
            f"L{_n(ex - k)},{_n(y1 - s * k)} Q{_n(ex)},{_n(y1)} {_n(ex + r)},{_n(y1)} H{_n(x1)}")
def _weak(L, a=(7, 2.4), b=(1.2, 9)):
    """a dash pattern that breaks up along its length: long dashes and short
       gaps at the line, short dashes and long gaps at the far end"""
    o, p = [], 0.0
    while p < L + 30:
        f = min(1, p / L)
        d, g = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        o += [d, g]; p += d + g
    return " ".join(_n(v) for v in o)
#   An orbit is a circle (cx, cy, r) seen from its left side only: both
#   centres sit off to the right, so both lines bow towards the left.
def _ox(c, y):
    """x on the left side of orbit c at height y"""
    cx, cy, r = c
    return cx - math.sqrt(r * r - (y - cy) ** 2)
def _phi(c, y):
    """the angle of the left-side point at height y, in radians: 0 at the far left"""
    return math.asin((y - c[1]) / c[2])
def _left_arc(c, ya, yb, up):
    """an arc of orbit c from height ya to yb, bowing left; up is the
       direction of travel, which sets the sweep and the side text sits on"""
    r = c[2]
    return (f"M{_n(_ox(c, ya))},{_n(ya)} A{_n(r)},{_n(r)} 0 0 {1 if up else 0} "
            f"{_n(_ox(c, yb))},{_n(yb)}")
def _ticks(c, skip, sk, step, lim, every=4, short=3.5, long=8):
    """a measure along the outside of orbit c, broken where the planets sit
       and kept inside the drawing's own height"""
    cx, cy, r = c
    o = []
    for i in range(1, int(180 / step)):
        a = -90 + i * step
        if any(abs(a - k) < sk for k in skip):
            continue
        f = math.radians(a)
        px, py, nx, ny = cx - r * math.cos(f), cy + r * math.sin(f), -math.cos(f), math.sin(f)
        if not lim[0] <= py <= lim[1]:
            continue
        ln = long if i % every == 0 else short
        o.append(f"M{_n(px + nx * 3)},{_n(py + ny * 3)} L{_n(px + nx * (3 + ln))},{_n(py + ny * (3 + ln))}")
    return f'<path class="hx-tk" d="{" ".join(o)}"/>'
def _planet(cx, cy, r, suf, n, ro, bo, ring=False):
    """a planet on the line, as in the reference: one flat amber body in its
       glow, a ring round it at ro and a fainter ring at bo, nothing else"""
    o = [f'<g class="hx-pl" data-pl="{n}">',
         f'<circle class="hx-gl" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r * 3.4)}" fill="url(#hxpg-{suf})"/>',
         f'<circle class="hx-bo" cx="{_n(cx)}" cy="{_n(cy)}" r="{r}"/>',
         f'<circle class="hx-rg" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r + ro)}"/>',
         f'<circle class="hx-r2" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r + bo)}"/>']
    if ring:
        o.append(f'<circle class="hx-ring" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r + ro)}"/>')
    o.append('</g>')
    return "".join(o)
def _ruler(c, cross, H, fr, rd, dashes, ext=0):
    """the beauty line's measure, which turns: ticks outside it, a faint rule
       inside, very small numbers set between the crossings and turned along
       the arc, and a scatter of short dashes, as in the reference"""
    cx, cy, r = c
    th = lambda y: math.degrees(math.asin(max(-1, min(1, (cy - y) / r))))
    mids = [(p + q) / 2 for p, q in zip(cross, cross[1:])]
    majors = [th(m) for m in mids]
    sp = (majors[0] - majors[-1]) / (len(majors) - 1)
    top, bot = th(-6 - ext), th(H + 6 + ext)
    while majors[0] + sp < top: majors.insert(0, majors[0] + sp)
    while majors[-1] - sp > bot: majors.append(majors[-1] - sp)
    pt = lambda a, rr: (cx - rr * math.cos(math.radians(a)), cy - rr * math.sin(math.radians(a)))
    tk, nums = [], []
    for i, m in enumerate(majors):
        for j in range(8):
            a = m - j * sp / 8
            if a < bot: break
            ln = 10 if j == 0 else 6 if j == 4 else 3.5
            (x0, y0), (x1, y1) = pt(a, r + 2), pt(a, r + 2 + ln)
            tk.append(f"M{_n(x0)},{_n(y0)} L{_n(x1)},{_n(y1)}")
        x, y = pt(m, r + 19)
        nums.append(f'<text class="hx-rn" x="{_n(x)}" y="{_n(y + fr * .36)}" font-size="{fr}" text-anchor="middle" '
                    f'transform="rotate({_n(m - 90)} {_n(x)} {_n(y)})">{120 + 15 * i:03d}</text>')
    n, seed = dashes
    ds = []
    for i in range(n):
        a = bot + (top - bot) * _hash(i, seed)
        rr = r + 26 + 24 * _hash(i, seed + 1)
        ln = 3 + 4 * _hash(i, seed + 2)
        t = math.radians(360 * _hash(i, seed + 3))
        x, y = pt(a, rr)
        ds.append(f"M{_n(x - ln / 2 * math.cos(t))},{_n(y - ln / 2 * math.sin(t))} "
                  f"l{_n(ln * math.cos(t))},{_n(ln * math.sin(t))}")
    (ix, iy), (jx, jy) = pt(top, r - rd), pt(bot, r - rd)
    return (f'<g class="hx-ruler" data-cx="{cx}" data-cy="{cy}">'
            f'<path class="hx-rd" d="M{_n(ix)},{_n(iy)} A{r - rd},{r - rd} 0 0 0 {_n(jx)},{_n(jy)}"/>'
            f'<path class="hx-rt" d="{" ".join(tk)}"/><path class="hx-ds" d="{" ".join(ds)}"/>'
            + "".join(nums) + '</g>')
def _particles(n, x0, x1, y0, y1, seed):
    o = []
    for i in range(n):
        x = x0 + (x1 - x0) * _hash(i, seed)
        y = y0 + (y1 - y0) * _hash(i, seed + 1)
        r = .5 + 1.1 * _hash(i, seed + 2) ** 2
        c = "p1" if i % 7 == 0 else "p2" if i % 3 == 0 else "p3"
        tw = f' tw" style="--d:-{_hash(i, seed + 3) * 4:.2f}s' if i % 4 == 0 else ""
        o.append(f'<circle class="hx-pt {c}{tw}" cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}"/>')
    return "".join(o)
def _band(n, x0, x1, y, h, seed):
    """the reference's glitter streak: dust gathered on one level, thickest
       in the middle of its run and thinning to nothing at both ends"""
    o = []
    for i in range(n):
        u = _hash(i, seed)
        edge = min(u, 1 - u) * 2
        x = x0 + (x1 - x0) * u
        yy = y + (_hash(i, seed + 1) + _hash(i, seed + 2) - 1) * h * (.4 + .6 * edge)
        r = .35 + .85 * _hash(i, seed + 3) ** 2
        c = "p1" if edge > .5 and i % 3 == 0 else "p2" if edge > .25 else "p3"
        tw = f' tw" style="--d:-{_hash(i, seed + 4) * 4:.2f}s' if i % 5 == 0 else ""
        o.append(f'<circle class="hx-pt {c}{tw}" cx="{_n(x)}" cy="{_n(yy)}" r="{_n(r)}"/>')
    return "".join(o)

def _scan(g):
    """one drawing from a geometry: g holds every measure that differs"""
    W, H, suf = g["w"], g["h"], g["id"]
    C, B = g["orb"], g["beauty"]
    O, R, PR, LXS = g["origins"], g["rows"], g["planet"], g["lxs"]
    y0, yD = O[0], O[-1]
    px, bx_ = (lambda y: _ox(C, y)), (lambda y: _ox(B, y))
    vb, ext = g.get("vx", 0), g.get("ext", 0)
    pa = f' preserveAspectRatio="{g["par"]}"' if g.get("par") else ""
    # an orbit is drawn past the drawing's own height by ext, so on a screen
    # taller than the drawing the lines run on to the edge of the fold
    span = lambda c: (max(-4 - ext, c[1] - c[2] + .5), min(H + 4 + ext, c[1] + c[2] - .5))
    CT = (C[0], C[1], C[2] + g["ct"])     # where the clarity line's title runs
    BT = (B[0], B[1], B[2] - g["bt"])     # where the beauty line's two names run
    ts, bs = g["tspan"], H / 2 - 4
    o = [f'<svg class="dia hx {g["cls"]}" viewBox="{vb} 0 {W - vb} {H}"{pa} data-speed="{g["speed"]}" aria-hidden="true">',
         '<defs>',
         f'<radialGradient id="hxpg-{suf}"><stop offset="0" stop-color="#E9BE80" stop-opacity=".5"/>'
         f'<stop offset=".38" stop-color="#BD9059" stop-opacity=".16"/><stop offset="1" stop-color="#BD9059" stop-opacity="0"/></radialGradient>',
         f'<linearGradient id="hxlf-{suf}" gradientUnits="userSpaceOnUse" x1="{_n(px(O[1]))}" y1="0" x2="{g["lle"]}" y2="0">'
         f'<stop offset="0" stop-color="#BD9059" stop-opacity=".72"/><stop offset="1" stop-color="#BD9059" stop-opacity=".1"/></linearGradient>',
         f'<path id="hxc-{suf}" d="{_left_arc(CT, C[1] + ts, C[1] - ts, True)}"/>',
         f'<path id="hxb-{suf}" d="{_left_arc(BT, B[1] + bs, B[1] - bs, True)}"/>',
         '</defs>']
    # the texture lives in the fold's sky now, behind the drawing, so it can
    # move at its own depth; a drawing carries its own only if asked
    if g.get("dust"):
        o.append(_particles(*g["dust"]))
        o.append(_band(*g["band"]))
    # the beauty line: the round ruler, its band of dots, and its two names
    cross = [O[0], O[2], O[4]]
    # the ruler sits on its own depth: it moves a little against the line
    # it measures when the fold scrolls or the pointer moves
    o.append('<g class="hx-par" data-depth=".3">' + _ruler(B, cross, H, g["fr"], g["rd"], g["dashes"], ext) + '</g>')
    run = (f"M{_n(px(yD))},{yD} H{_n(bx_(yD))} A{B[2]},{B[2]} 0 0 1 {_n(bx_(y0))},{y0} H{_n(px(y0))}")
    o.append(f'<path class="hx-arc" d="{_left_arc(B, *span(B), False)}"/>'
             f'<path class="hx-arc-hot" d="{run}"/><path class="hx-run" data-run="arc" d="{run}"/>')
    L0 = lambda y: _n(BT[2] * (_phi(BT, B[1] + bs) - _phi(BT, y)))
    o.append(f'<text class="hx-ot hx-vb" font-size="{g["fc"]}"><textPath href="#hxb-{suf}" startOffset="{L0((O[0] + O[2]) / 2)}" '
             f'text-anchor="middle" data-t="lab.hBeauty">Beauty line</textPath></text>')
    o.append(f'<text class="hx-at" font-size="{g["fa"]}"><textPath href="#hxb-{suf}" startOffset="{L0((O[2] + O[4]) / 2)}" '
             f'text-anchor="middle" data-t="lab.hArc">Few see this line</textPath></text>')
    o.append(f'<line class="hx-scan" x1="{g["scan"][0]}" x2="{g["scan"][1]}" y1="0" y2="0"/>')
    # the clarity line: the whole orbit faint, its measure, and its title
    o.append(f'<path class="hx-orb" d="{_left_arc(C, *span(C), False)}"/>')
    o.append(_ticks(C, [math.degrees(_phi(C, O[j])) for j in (0, 2, 4)], g["tsk"], g["tstep"], (8 - ext, H - 8 + ext)))
    o.append(f'<text class="hx-ot hx-vc" font-size="{g["fc"]}"><textPath href="#hxc-{suf}" startOffset="50%" '
             f'text-anchor="middle" data-t="lab.hClarity">Clarity line</textPath></text>')
    si = 0
    for (kind, num, k, t, ks, ts_), oy, ry in zip(_ROWS, O, R):
        if kind == "s":
            LX = LXS[si]; si += 1
            x0 = px(oy) + PR + g["pb"] + 4
            d = _lead(x0, oy, g["bends"].get(num), ry, LX - g["le"])
            at = C[2] * (_phi(C, oy) - _phi(C, y0))
            o.append(f'<g class="hx-step" data-step="{si}" data-at="{at:.1f}">')
            o.append(f'<path class="hx-ld" d="{d}"/><path class="hx-hot" d="{d}"/>')
            # beside the planet its number and a row of dots; where the leader
            # crosses the beauty line, a short bright bar
            o.append(f'<text class="hx-mi" x="{_n(x0 + 2)}" y="{_n(oy - 5)}" font-size="{g["fm"]}">{num}</text>')
            o.append("".join(f'<circle class="hx-dt" cx="{_n(x0 + 3 + i * g["dg"])}" cy="{_n(oy + g["dy"])}" r=".9"/>' for i in range(6)))
            xc, sb = bx_(oy), g["seg"]
            o.append(f'<path class="hx-seg" d="M{_n(xc - sb[0])},{oy} H{_n(xc - sb[0] + sb[1])}"/>')
            # the label: a bar, a box, the name, what it is never, and its readout rows
            o.append(f'<rect class="hx-br" x="{LX - g["br"]}" y="{_n(ry - g["bh"] / 2)}" width="{g["bw"]}" height="{g["bh"]}"/>')
            b = g["box"]
            o.append(f'<rect class="hx-bx" x="{_n(LX - g["bo"])}" y="{_n(ry - b / 2)}" width="{b}" height="{b}"/>'
                     f'<rect class="hx-bd" x="{_n(LX - g["bo"] + b / 2 - 1.25)}" y="{_n(ry - 1.25)}" width="2.5" height="2.5"/>')
            # the words drift a little, each on its own period, like a body in orbit
            o.append(f'<g class="hx-fl" style="--fd:{g["drift"][si - 1]}">')
            o.append(f'<text class="hx-nm" x="{LX + g["tx"]}" y="{_n(ry - 3)}" font-size="{g["fn"]}" data-t="{k}">{t}</text>')
            o.append(f'<text class="hx-sb" x="{LX + g["tx"]}" y="{_n(ry + g["sy"])}" font-size="{g["fs"]}" data-t="{ks}">{ts_}</text>')
            gy = ry + g["sy"] + g["gy"]
            o.append("".join(f'<circle class="hx-gd" cx="{_n(LX + g["tx"] + 1 + i * g["gg"])}" cy="{_n(gy)}" r=".8"/>' for i in range(14)))
            hx0 = LX + g["tx"] + 14 * g["gg"] + 6
            o.append(f'<path class="hx-hl" d="M{_n(hx0)},{_n(gy)} H{_n(hx0 + g["hl"])}"/>'
                     f'<path class="hx-hb" d="M{_n(hx0)},{_n(gy)} H{_n(hx0 + g["hl"] * .3)}"/>')
            o.append('</g></g>')
        else:
            # a loop: a weak line off the clarity line that dies before the
            # beauty line, and what breaks the link, small and quiet
            jx = px(oy)
            x0, x1 = jx + 4, g["lle"]
            o.append(f'<g class="hx-loop" data-loop="{num}">')
            o.append(f'<path class="hx-ll" d="M{_n(x0)},{oy} H{x1}" stroke="url(#hxlf-{suf})" stroke-dasharray="{_weak(x1 - x0)}"/>')
            o.append(f'<text class="hx-lw" x="{_n(x0 + g["lw"])}" y="{_n(oy - 5)}" font-size="{g["fm"]}" data-t="lab.hLoop">Loop</text>')
            o.append(f'<text class="hx-ln" x="{g["llx"]}" y="{_n(oy - 1.5)}" font-size="{g["fln"]}" data-t="{k}">{t}</text>'
                     f'<text class="hx-ln" x="{g["llx"]}" y="{_n(oy - 1.5 + g["fln"] * 1.35)}" font-size="{g["fln"]}" data-t="{ks}">{ts_}</text>')
            o.append(f'<circle class="hx-ldot" r="{g["pr"][1] * .7}"/>')
            o.append(f'<rect class="hx-jn" x="{_n(jx - 1.75)}" y="{oy - 1.75}" width="3.5" height="3.5"/>')
            o.append('</g>')
    # the clarity line at full strength from purpose to documents, then the planets on it
    spine = _left_arc(C, y0, yD, False)
    o.append(f'<path class="hx-sp" d="{spine}"/><path class="hx-run" data-run="spine" d="{spine}"/>')
    for i, j in enumerate((0, 2, 4)):
        o.append(_planet(px(O[j]), O[j], PR, suf, i + 1, g["ro"], g["pb"], ring=(i == 0)))
    o.append(f'<g class="hx-pulse"><circle r="{g["pr"][0]}" class="halo"/><circle r="{g["pr"][1]}" class="core"/></g>')
    o.append('</svg>')
    return "".join(o)

#   The full drawing takes the fold: about 1.31 wide to 1 tall, which is the
#   shape of the space the fold leaves it beside its text at 1440 x 900, and
#   its orbits run on past the top and bottom (ext) to meet a taller screen.
FULL = dict(cls="dia-f", id="f", w=1064, h=720, vx=120, par="xMaxYMid meet", ext=90, speed=230,
            orb=(600, 360, 420), beauty=(1230, 360, 620), ct=42, tspan=230, bt=28,
            origins=[130, 245, 360, 475, 590], rows=[86, 245, 396, 475, 636],
            planet=15, ro=7, pb=14,
            bends={"01": 690, "02": 648, "03": 684},
            lxs=(820, 740, 780), lle=392, llx=404, drift=("11s", "13s", "9.5s"),
            le=26, br=22, bw=2.8, bh=22, bo=11, box=9, tx=9, sy=14, gy=11, gg=5.5, hl=48,
            fn=17, fs=14.4, fln=12.6, fm=10.2, fr=9, fc=10.8, fa=10.2,
            seg=(15, 33), dg=4.5, dy=9, lw=26, pr=(14, 5), tstep=1.8, tsk=5, rd=10,
            dashes=(34, 5), scan=(150, 700))
PHONE = dict(cls="dia-p", id="p", w=384, h=446, speed=150,
             orb=(430, 230, 360), beauty=(700, 230, 545), ct=28, tspan=210, bt=20,
             origins=[50, 140, 230, 320, 410], rows=[50, 140, 230, 320, 410],
             planet=9.5, ro=4.5, pb=9, bends={},
             lxs=(228, 206, 214), lle=150, llx=196, drift=("11s", "13s", "9.5s"),
             le=18, br=15, bw=2, bh=17, bo=8, box=6, tx=6, sy=11, gy=8, gg=4, hl=28,
             fn=11.5, fs=8.4, fln=8.4, fm=7.8, fr=7.2, fc=7.2, fa=7.2,
             seg=(6, 14), dg=3.4, dy=6.5, lw=14, pr=(9, 3.4), tstep=1.5, tsk=3.5, rd=7,
             dashes=(12, 5), scan=(16, 176))
def diagram_full():
    return _scan(FULL)
def diagram_phone():
    return _scan(PHONE)
def _sky():
    """the fold's texture on two depths behind the drawing: far dust that
       moves most, and the glitter band with a few brighter grains nearer"""
    far = ('<svg class="lw-sky" data-depth="1" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
           + _particles(170, 0, 1600, 0, 1000, 21) + '</svg>')
    near = ('<svg class="lw-sky lw-near" data-depth=".5" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<g transform="rotate(-9 800 500)">' + _band(320, -100, 1700, 610, 34, 9) + '</g>'
            + _particles(36, 0, 1600, 0, 1000, 33) + '</svg>')
    return far + near

# ── II · how it works: the readout takes the fold, its text beside it ───
WORK = '''
<!-- LAB · fold II: how it works. The owner's framework as a readout that
     takes the whole fold, the text to its right, on three depths -->
<section class="work" id="work" data-tone="dark" aria-labelledby="workH2">
  ''' + _sky() + '''
  <div class="wrap lw-body">
    <h2 class="lw-h rv" id="workH2" data-t="lab.workH2">Clarity first.</h2>
    <p class="sr" data-t="lab.diaAlt">Purpose, brand and documents, three planets on one orbit, the clarity line.</p>
    <div class="lw-dia">''' + diagram_full() + diagram_phone() + '''</div>
    <div class="lw-say">
      <p class="rv" data-t="lab.feed1">A brand built to sell puts money above the purpose.</p>
      <p class="rv" data-t="lab.feed2">Off the line, both become loops.</p>
    </div>
  </div>
</section>
'''
sub("\n<!-- ACT III ─", WORK + "\n<!-- ACT III ─")

# ── III · the tenders on the radar: three cards and the free review ─────
#    The record on the left, the open tender in the middle with its clock,
#    and an empty card on the right for the next one. Every id the clock
#    writes to is kept on the middle card.
OPEN = '''<section class="open lx-open" id="open" data-tone="light" aria-labelledby="openH2">
  <div class="wrap">
    <div class="lx-head">
      <p class="eyebrow lx-eb rv"><span class="lx-dot" aria-hidden="true"></span><span data-t="lab.openEyebrow">Open now</span></p>
      <h2 class="rv" id="openH2" data-t="lab.openH2">Tenders on our radar today.</h2>
    </div>
    <div class="lx-cards">
      <article class="lx-card lx-side lx-shut rv" id="openPast"></article>

      <article class="tender lx-card lx-main rv">
        <p class="tt" data-t="open.title">Waste bins, four-year framework</p>
        <p class="body" data-t="open.buyer">Søre Sunnmøre Reinhaldsverk IKS, Norway.</p>
        <div class="clock" id="clock">
          <p class="state" id="clockState">&nbsp;</p>
          <p class="shutline" id="shutline">&nbsp;</p>
          <div class="units" id="units">
            <div><b id="uD">00</b><i data-t="_uDays">days</i></div>
            <div><b id="uH">00</b><i data-t="_uHours">hours</i></div>
            <div><b id="uM">00</b><i data-t="_uMin">minutes</i></div>
          </div>
        </div>
        <div class="tl" id="tl" aria-hidden="true">
          <i class="fill" id="tlFill"></i>
          <i class="stop a"></i><i class="stop b"></i>
          <i class="now" id="tlNow"></i>
          <span class="lab a"><span data-t="_tlA">Published</span><b id="tlAv">&nbsp;</b></span>
          <span class="lab b"><span data-t="_tlB">Tender deadline</span><b id="tlBv">&nbsp;</b></span>
        </div>
        <p class="sr" id="tlSr"></p>
        <div class="files" id="openFiles" data-render="files"></div>
      </article>

      <!-- the next tender: the card is the sign-up, the radar its decoration -->
      <article class="lx-card lx-side lx-next rv" aria-labelledby="nextT">
        <div class="lx-radar" aria-hidden="true"><i></i></div>
        <p class="lx-tag" data-t="lab.nextTag">Next</p>
        <p class="tt" id="nextT" data-t="lab.nextH">Tell me when the next one opens.</p>
        <form class="lx-alert" id="alertForm" novalidate>
          <label class="lx-lbl" for="alertEm" data-t="lab.alertLbl">Your email</label>
          <div class="lx-mini">
            <input type="email" id="alertEm" name="email" autocomplete="email" inputmode="email" placeholder="you@firm.com" aria-describedby="alertErr">
            <button type="submit" data-t="lab.alertBtn">Notify me</button>
          </div>
          <p class="lx-err" id="alertErr" role="alert" hidden></p>
        </form>
      </article>
    </div>
    <div class="lx-cta rv">
      <button class="act act-grad" data-cta="page" data-t="lab.bidCta">Free bid review</button>
      <p class="draft" data-t="lab.bidNote">Reply within 24h.</p>
    </div>
  </div>
</section>
'''
between('<section class="open" id="open" data-tone="light">', '\n<!-- ACT III-b', OPEN)
# the weights fold goes, and everything that writes to it is guarded below
between('<!-- ACT III-b', '<!-- ACT V ─', '')

# ── IV · the tiers: the owner's heading, three tiers and nothing under them
cut(r'^    <p class="eyebrow rv" data-t="ladder.eyebrow">What it costs</p>\n')
cut(r'^    <p class="lede rv" data-t="ladder.lede">.*\n')
sub('''    <div class="cmp">
      <div class="freeline rv">
        <p data-t="ladder.free">The first step is free, and it is the one the whole page is asking for.</p>
        <button class="act act-grad" data-cta data-t="cta">Get your page scored</button>
      </div>
    </div>
''', '''    <p class="lx-tierfree rv"><button class="act act-grad" data-cta="url" data-t="cta">Free assessment</button></p>
''')
# the ladder: each rung after the first carries the arrow that says what
# walks up into it, drawn in the gutter from the price below to its own
sub(r'''        <p class="pr">${esc(x.price).replace("€","<span class=\"cur\">€</span>")}</p>''',
    r'''        <p class="pr">${esc(x.price).replace("€","<span class=\"cur\">€</span>")}${i ? `<span class="lx-cr" aria-hidden="true"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M0,100 H92 V0 H100"/></svg><em><b>${esc(t.ladder.tiers[i - 1].price)}</b><i>${esc(LAB["lab.credited"])}</i></em></span>` : ""}</p>''')
sub('  put("#rungs", t.ladder.tiers.map(x => `', '  put("#rungs", t.ladder.tiers.map((x, i) => `')

# ── V · the close: questions, then the footer ──────────────────────────
sub('<section class="close" id="start" data-tone="light">',
    '<section class="close lx-close" id="start" data-tone="light" aria-labelledby="closeH2">')
#   question, answer, and whether the answer is a promise only the owner can make
FAQ = [
    ("What does the free assessment look at?",
     "Your website, as a buyer or a client meets it: the mark, the type and the order the information comes in. A short written read comes back, of where your look and your competence disagree.", False),
    ("What does the free bid review cover?",
     "One page from a tender, read against the criteria it is scored on, with the points located and a note on what the next bid should carry.", False),
    ("What happens to what I send?",
     "It is read for your review and for nothing else.", True),
    ("How fast is the reply?",
     "Within 24 hours of receiving it.", True),
    ("What does the next level cost?",
     "Three tiers: €600, €2,400 and €8,000. Each one is credited in full into the one above it, and you pay once you have approved the final files.", False),
]
CLOSE = '''    <div class="lx-mid">
      <div class="lx-act">
        <h2 class="rv" id="closeH2" data-t="lab.closeH2">Find the next level<br>with zero risk.</h2>
        <div class="rv">''' + url_form("closeUrl") + '''</div>
      </div>
      <div class="lx-faq rv">
''' + "".join(f'''        <details name="faq"><summary data-t="lab.q{i}">{q}</summary><p{' class="draft"' if d else ''} data-t="lab.a{i}">{a}</p></details>
''' for i, (q, a, d) in enumerate(FAQ, 1)) + '''      </div>
    </div>
'''
between("    <!-- the brand close's signature, at size.", '    <div class="ft">', CLOSE)

# ── the dialog: a website address as well as a page ────────────────────
sub('<p class="intro" data-t="form.intro">', '<p class="intro" id="dlgIntro" data-t="form.intro">')
sub('''    <div id="dlgBody">
      <div style="margin-bottom:18px">''', '''    <div id="dlgBody">
      <div id="urlBox" hidden style="margin-bottom:18px">
        <label for="url" data-t="lab.aUrl">Your website</label>
        <input type="url" id="url" name="url" autocomplete="url" inputmode="url" spellcheck="false" placeholder="yourcompany.com">
        <p class="hint" id="urlHint" data-t="lab.aUrlHint">The address people find you at.</p>
      </div>
      <div style="margin-bottom:18px">''')
sub('<p class="hint" data-t="form.emailHint">', '<p class="hint" id="emHint" data-t="form.emailHint">')
sub('''      <div style="margin-bottom:18px">
        <label for="em" data-t="form.email">''', '''      <div id="emBox" style="margin-bottom:18px">
        <label for="em" data-t="form.email">''')
sub('<p class="hint" data-t="form.fileHint">', '<p class="hint" id="flHint" data-t="form.fileHint">')
sub('''      <div>
        <label data-t="form.file">The page</label>''', '''      <div id="fileBox">
        <label data-t="form.file">The page</label>''')

# ── a dotted underline anywhere on the page marks a promise only the owner
#    can make, explained in CLAUDE.md ──────────────────────────────────
sub("<main>\n", "<main>\n<!-- LAB: a dotted underline (.draft) marks a promise to confirm before promotion -->\n")

# ── strings: new and changed copy, English in all three languages until it
#    is approved, then translated once rather than three times ───────────
import json
FAQ_JS = "\n".join(f'  "lab.q{i}": {json.dumps(q, ensure_ascii=False)}, "lab.a{i}": {json.dumps(a, ensure_ascii=False)},'
                   for i, (q, a, d) in enumerate(FAQ, 1))
LAB_JS = r'''
/* ══ LAB strings ═════════════════════════════════════════════════════════
   New and changed copy, flat keys. English in all three languages until
   the owner approves it: translating a line twice is the cost of
   translating it before it is settled. setLang reads this first. */
const LAB = {
  "lab.r0": "Identity", "lab.rWork": "How", "lab.rOpen": "Tenders", "lab.rTiers": "Tiers", "lab.rStart": "Questions",
  "cta": "Free assessment",
  "lab.heroEyebrow": "Identity systems",
  "lab.h1": "Health shows.",
  "lab.heroSub": "Competence shows in your signature documents.<br>Have a higher standard today.",
  "lab.urlLbl": "Your website",
  "lab.workH2": "Clarity first.",
  "lab.diaAlt": "Three planets on one orbit named the clarity line: purpose, which is never money; brand, which is never the assets; and documents, which are never just the information. Inside it runs a second orbit, the beauty line, drawn as a round ruler, and every step crosses it on the way to its name; few see this line. Between the steps two weak, broken lines leave the clarity line and die before they reach the beauty line, each named loop: building to sell first can break this link, and having loose intel can break this link.",
  "lab.hP": "Purpose", "lab.hPs": "Never money",
  "lab.hL1a": "Building to sell first", "lab.hL1b": "can break this link.",
  "lab.hB": "Brand", "lab.hBs": "Never the assets",
  "lab.hL2a": "Having loose intel", "lab.hL2b": "can break this link.",
  "lab.hD": "Documents", "lab.hDs": "Never just the information",
  "lab.hClarity": "Clarity line", "lab.hBeauty": "Beauty line", "lab.hLoop": "Loop", "lab.hArc": "Few see this line",
  "lab.feed1": "A brand built to sell puts money above the purpose. Documents carry hierarchy, sequence, taste and alignment, not just information.",
  "lab.feed2": "Step off the line and time is lost in loops. Stay on it and the time comes back, with room for beauty. A mentality of lack never sees that part.",
  "lab.openEyebrow": "Open now",
  "lab.openH2": "Tenders on our radar today.",
  "lab.nextTag": "Next", "lab.nextH": "Tell me when the next one opens.",
  "lab.alertLbl": "Your email", "lab.alertBtn": "Notify me",
  "lab.alertBad": "Add an email address, so there is somewhere to send it.",
  "lab.alertDone": "Noted. You hear from us when the next one opens.",
  "lab.alertFail": "That did not go through. Try again, or write to atlas@arvorealta.com.",
  "lab.bidCta": "Free bid review",
  "lab.bidNote": "Reply within 24h.",
  "ladder.h2": "Our systems at<br>different levels.",
  "lab.credited": "credited",
  "lab.closeH2": "Find the next level<br>with zero risk.",
''' + FAQ_JS + r'''
  "lab.aTitle": "Free assessment",
  "lab.aIntro": "Send the address of your website. A short written read comes back to your email, of where your look and your competence disagree.",
  "lab.aUrl": "Your website",
  "lab.aUrlHint": "The address people find you at.",
  "lab.aEmailHint": "Where the assessment goes back to. Nothing else is sent there.",
  "lab.errUrl": "Add the address of your website.",
  "lab.errEmail": "An email address is needed, or there is nowhere to send the assessment.",
  "lab.aDone": "The assessment comes back to the address you gave. No charge and no call."
};
/* the strings that are rendered rather than bound, set in every language */
for (const l of LANGS) {
  STR[l].ladder.tiers[2].note = "Can be the first step. Your €2,400 credited if you started with the standard.";
  STR[l].ladder.tiers[2].draft = true;
}
'''
sub("\nconst $  = s => document.querySelector(s);", LAB_JS + "\nconst $  = s => document.querySelector(s);")

# setLang reads LAB before anything else
sub("    const v = (EXTRA[LANG] && EXTRA[LANG][k] != null) ? EXTRA[LANG][k] : dig(t, k);",
    "    const v = LAB[k] != null ? LAB[k] : (EXTRA[LANG] && EXTRA[LANG][k] != null) ? EXTRA[LANG][k] : dig(t, k);")
# the identity tier's note is a draft and says so
sub('        <p class="note">${esc(x.note)}</p>',
    '        <p class="note${x.draft ? " draft" : ""}">${esc(x.note)}</p>')

# ── the script, where it reached into what is gone ─────────────────────
# the record is the left card now, not a row under the open one
between('  put("#openPast", `<p class="lbl">', "\n\n  /* the bar's track widths", r'''  put("#openPast", (() => { const [title, buyer] = t.open.past[0], d = TENDERS[1]; return `
    <span class="lx-stamp" aria-hidden="true">${esc(t.open.closed)}</span>
    <div class="lx-in">
      <p class="lx-tag">${esc(t.open.closed)} · ${esc(fmt(d.deadline))}</p>
      <p class="tt">${esc(title)}</p>
      <p class="lx-buyer">${esc(buyer)}</p>
      <a class="lx-link" href="${d.notice}" target="_blank" rel="noopener">${esc(t.open.notice)}</a>
    </div>`; })());''')
# the notice link carries the tender's official title, quoted in its own
# language, which used to be a block of its own on the card
sub('''       <b>${esc(t.open.notice)}</b><i>${esc(t.open.noticeMeta)}</i></a>`);''',
    '''       <b>${esc(t.open.notice)}</b><q lang="nn">Rammeavtale for fire år på kjøp av avfallsdunkar</q><i>${esc(t.open.noticeMeta)}</i></a>`);''')
# the weights fold is gone, so nothing renders its bar or binds it
between("  /* the bar's track widths come from the data", '\n  put("#rungs"', '')
sub("  bindSegs();\n  markReveals();", "  markReveals();")
sub("""  const wr = weigh.getBoundingClientRect();
  if (!weighPlayed && wr.top < vh * .45 && wr.bottom > vh * .55) playWeigh();""",
    """  if (weigh) { const wr = weigh.getBoundingClientRect();
    if (!weighPlayed && wr.top < vh * .45 && wr.bottom > vh * .55) playWeigh(); }""")
# the fold's heading is fixed copy now; only the middle card turns at the deadline
sub("""  $("#openEyebrow").textContent = shut ? x._shutEyebrow : t.open.eyebrow;
  $("#openH2").innerHTML = shut ? x._shutH2 : t.open.h2;
""", "")
# the dialog opens in one of two modes: a website address, or a page
sub('''$$("[data-cta]").forEach(b => b.addEventListener("click", () => {
  clearErr(); dlg.showModal();
  /* focus is moved by hand. Written as lowercase autofocus in a template
     React dropped the attribute entirely and showModal fell back to the
     close button; the live property is the only thing worth checking. */
  requestAnimationFrame(() => $("#em").focus());
}));''', r'''/* LAB: two free steps share the one dialog. "url" asks for a website
   address and sends no file; "page" is the page to be scored, as before */
let MODE = "page";
function openDlg(mode, url){
  MODE = mode === "url" ? "url" : "page";
  const f = T().form, u = MODE === "url";
  const set = (s, v) => { const el = $(s); if (el) el.textContent = v; };
  const show = (s, on) => { const el = $(s); if (el) el.hidden = !on; };
  set("#dlgTitle", u ? LAB["lab.aTitle"] : f.title);
  set("#dlgIntro", u ? LAB["lab.aIntro"] : f.intro);
  set("#emHint", u ? LAB["lab.aEmailHint"] : f.emailHint);
  show("#urlBox", u); show("#fileBox", !u);
  if (u && url != null && $("#url")) $("#url").value = url;
  clearErr(); dlg.showModal();
  /* focus is moved by hand: the address first if it is still empty */
  requestAnimationFrame(() => { const el = u && $("#url") && !$("#url").value.trim() ? $("#url") : $("#em");
    if (el) el.focus(); });
}
$$("[data-cta]").forEach(b => b.addEventListener("click", () => openDlg(b.dataset.cta)));
$$(".lx-url").forEach(f => f.addEventListener("submit", e => { e.preventDefault();
  openDlg("url", f.querySelector("input").value.trim()); }));''')
sub('''function fail(msg){ errEl.textContent = msg; errEl.hidden = false; }
function clearErr(){ errEl.hidden = true; errEl.textContent = ""; }''', r'''/* LAB: the error sits under the field it is about. That field is marked
   invalid, points at the message, and takes the focus */
function fail(msg){
  const t = T().form, L = (k) => LAB[k];
  const at = [[L("lab.errUrl"), "url", "urlBox", "urlHint"],
              [t.errEmail, "em", "emBox", "emHint"], [t.errEmailBad, "em", "emBox", "emHint"], [L("lab.errEmail"), "em", "emBox", "emHint"],
              [t.errFile, "flBtn", "fileBox", "flHint"], [t.errType, "flBtn", "fileBox", "flHint"], [t.errSize, "flBtn", "fileBox", "flHint"]]
             .find(r => r[0] === msg);
  errEl.textContent = msg; errEl.hidden = false;
  if (at) { const f = $("#" + at[1]), box = $("#" + at[2]);
    if (box) box.appendChild(errEl);
    if (f) { f.setAttribute("aria-invalid", "true"); f.setAttribute("aria-describedby", at[3] + " dlgErr"); f.focus(); } }
  else { const b = $("#dlgBody"); if (b && !b.contains(errEl)) b.appendChild(errEl); }
}
function clearErr(){ errEl.hidden = true; errEl.textContent = "";
  ["url", "em", "flBtn"].forEach(id => { const f = $("#" + id); if (f) { f.removeAttribute("aria-invalid");
    const h = { url: "urlHint", em: "emHint", flBtn: "flHint" }[id]; f.setAttribute("aria-describedby", h); } }); }''')
sub("""function validate(){
  const t = T().form;""", r"""function validate(){
  const t = T().form;
  if (MODE === "url") {
    const u = ($("#url") ? $("#url").value.trim() : "").replace(/^https?:\/\//i, "");
    if (!/^[^\s\/]+\.[^\s\/]{2,}/.test(u)) return LAB["lab.errUrl"];
  }""")
sub("  if (!email) return t.errEmail;", '  if (!email) return MODE === "url" ? LAB["lab.errEmail"] : t.errEmail;')
sub("""  const f = fl.files && fl.files[0];
  if (!f) return t.errFile;""", """  if (MODE === "url") return null;
  const f = fl.files && fl.files[0];
  if (!f) return t.errFile;""")
sub('''    fd.append("file", fl.files[0]);''', r'''    if (MODE === "url") {
      let u = $("#url").value.trim();
      if (!/^https?:\/\//i.test(u)) u = "https://" + u;
      fd.append("url", u); fd.append("kind", "assessment");
    } else { fd.append("file", fl.files[0]); fd.append("kind", "bid review"); }''')
sub('''<p class="intro">${esc(t.doneBody)}</p>''', '''<p class="intro">${esc(MODE === "url" ? LAB["lab.aDone"] : t.doneBody)}</p>''')

# ── styles, appended last so they win at equal specificity ─────────────
ANIM_JS = r'''
/* ══ LAB · the big picture, in motion ══════════════════════════════════
   A readout, as in the owner's reference. A pulse runs down the clarity
   line; each planet it passes flares and its leader carries a bright bar
   to its label. At documents it turns and climbs the beauty line, which
   fills behind it, and it arrives back at the
   purpose with a ring. The two loops never arrive: their broken lines
   waver in place and a dot goes out along each and comes back. The ruler
   turns a degree or so either way. It runs while the drawing is half in
   view and never under reduced motion: nothing is hidden at rest, so the
   drawing is complete without it. */
(function bigPicture(){
  if (reduce || !("IntersectionObserver" in window)) return;
  document.querySelectorAll(".hx").forEach(svg => {
    const q = s => svg.querySelector(s), qa = s => [...svg.querySelectorAll(s)];
    const spine = q('[data-run="spine"]'), arc = q('[data-run="arc"]');
    const pulse = q(".hx-pulse"), scan = q(".hx-scan"), arcHot = q(".hx-arc-hot"), ruler = q(".hx-ruler");
    if (!spine || !arc || !pulse || !scan || !arcHot) return;
    const SPEED = +svg.dataset.speed || 170, HOLD = 1.3, REST = 1.3, BAR = 60;
    const steps = qa("[data-step]").map(g => ({ g, at: +g.dataset.at, hot: g.querySelector(".hx-hot"),
      pl: q(`[data-pl="${g.dataset.step}"]`), lit: 0 }));
    const loops = qa("[data-loop]").map((g, i) => ({ line: g.querySelector(".hx-ll"), dot: g.querySelector(".hx-ldot"), len: 0, ph: i * 1.9 }));
    const rc = ruler ? `${ruler.dataset.cx} ${ruler.dataset.cy}` : "";
    let LS = 0, LA = 0, raf = 0, on = false, t0 = 0, c0 = 0;
    const fired = new Set();
    const has = c => svg.classList.contains(c);
    const put = (el, path, d) => { const p = path.getPointAtLength(d);
      el.setAttribute("transform", `translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`); return p; };
    function fire(s, now){
      fired.add(s); s.g.classList.add("lit"); if (s.pl) s.pl.classList.add("lit"); s.lit = now;
      if (!s.hot || !s.hot.animate) return;
      const L = s.hot.getTotalLength();
      s.hot.style.strokeDasharray = `${BAR} ${L + BAR}`;
      s.hot.style.strokeDashoffset = BAR;
      s.hot.animate([{ strokeDashoffset: BAR }, { strokeDashoffset: -L }],
        { duration: 700 + L * 1.3, easing: "cubic-bezier(.3,.55,.25,1)" });
    }
    function unlit(s){ s.g.classList.remove("lit"); if (s.pl) s.pl.classList.remove("lit"); s.lit = 0; }
    function clearCycle(){
      svg.classList.remove("going", "scanning", "beauty", "arrived");
      fired.clear(); arcHot.style.strokeDashoffset = LA;
    }
    function stop(){
      on = false; cancelAnimationFrame(raf); clearCycle();
      steps.forEach(unlit);
      loops.forEach(l => { l.line.style.strokeDashoffset = ""; l.dot.style.opacity = ""; l.dot.removeAttribute("transform"); });
      if (ruler) ruler.removeAttribute("transform");
      svg.classList.remove("live");
    }
    function start(){
      LS = spine.getTotalLength(); LA = arc.getTotalLength();
      arcHot.style.strokeDasharray = `${LA} ${LA}`; arcHot.style.strokeDashoffset = LA;
      loops.forEach(l => { l.len = l.line.getTotalLength(); });
      on = true; t0 = c0 = performance.now(); svg.classList.add("live");
      raf = requestAnimationFrame(frame);
    }
    function frame(now){
      if (!on) return;
      const t = (now - t0) / 1000;
      for (const l of loops) {
        l.line.style.strokeDashoffset = (Math.sin(t * 2.2 + l.ph) * 14).toFixed(1);
        const u = (1 - Math.cos(t * 1.5 + l.ph)) / 2;
        put(l.dot, l.line, u * l.len * .55);
        l.dot.style.opacity = (.95 - u * .8).toFixed(2);
      }
      if (ruler) ruler.setAttribute("transform", `rotate(${(Math.sin(t * .38) * 1).toFixed(3)} ${rc})`);
      const c = (now - c0) / 1000 * SPEED;
      if (c < LS) {
        if (!has("going")) svg.classList.add("going", "scanning");
        const p = put(pulse, spine, c);
        scan.setAttribute("transform", `translate(0 ${p.y.toFixed(1)})`);
        for (const s of steps) if (!fired.has(s) && s.at <= c + .5) fire(s, now);
      } else if (c < LS + LA) {
        if (!has("beauty")) {
          svg.classList.add("beauty"); svg.classList.remove("scanning");
          for (const s of steps) if (!fired.has(s)) fire(s, now);
        }
        const a = c - LS;
        put(pulse, arc, a);
        arcHot.style.strokeDashoffset = (LA - a).toFixed(1);
      } else if (!has("arrived")) {
        svg.classList.add("arrived"); svg.classList.remove("going");
        arcHot.style.strokeDashoffset = 0;
        fire(steps[0], now);
      } else if (c > LS + LA + SPEED * (HOLD + REST)) {
        clearCycle(); c0 = now;
      } else if (c > LS + LA + SPEED * HOLD && has("beauty")) {
        svg.classList.remove("beauty", "arrived");
      }
      for (const s of steps) if (s.lit && now - s.lit > 1400) unlit(s);
      raf = requestAnimationFrame(frame);
    }
    new IntersectionObserver(es => es.forEach(e => {
      if (e.intersectionRatio >= .5 && !on) start();
      else if (!e.isIntersecting && on) stop();
    }), { threshold: [0, .5] }).observe(svg);
  });
})();
/* ══ LAB · the next tender, by email ═══════════════════════════════════
   The empty card is the sign-up. One field, the same endpoint as the
   dialog, marked so it can be told apart from a review. The error sits
   under the field and the field is marked invalid. */
(function alerts(){
  const f = $("#alertForm"), em = $("#alertEm"), err = $("#alertErr");
  if (!f || !em || !err) return;
  const say = m => { err.textContent = m; err.hidden = !m; if (m) em.setAttribute("aria-invalid", "true"); else em.removeAttribute("aria-invalid"); };
  em.addEventListener("input", () => { if (!err.hidden) say(""); });
  f.addEventListener("submit", async e => {
    e.preventDefault();
    const v = em.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { say(LAB["lab.alertBad"]); em.focus(); return; }
    say("");
    const btn = f.querySelector("button"); btn.disabled = true;
    try {
      const fd = new FormData();
      fd.append("email", v); fd.append("kind", "tender alert");
      fd.append("page", location.href); fd.append("language", LANG);
      const res = await fetch(INTAKE, { method: "POST", body: fd, headers: { Accept: "application/json" } });
      if (!res.ok) throw new Error("http " + res.status);
      f.innerHTML = `<p class="lx-done" role="status">${esc(LAB["lab.alertDone"])}</p>`;
    } catch (x) { say(LAB["lab.alertFail"]); btn.disabled = false; }
  });
})();
/* ══ LAB · fold II on three depths ═══════════════════════════════════════
   The far dust moves most, the glitter band about half as much, the ruler
   a little against the line it measures, and the drawing and its text not
   at all. Two inputs: the fold's place on the screen, which is what shows
   while the snap carries it in, and the pointer where there is one, which
   is what shows at rest. Eased, run only while the fold is on screen, and
   never under reduced motion. */
(function depth(){
  const sec = $("#work");
  if (reduce || !sec || !("IntersectionObserver" in window)) return;
  const layers = [...sec.querySelectorAll("[data-depth]")].map(el => ({ el, d: +el.dataset.depth,
    svg: el instanceof SVGElement && !(el instanceof SVGSVGElement) }));
  let mx = 0, my = 0, cx = 0, cy = 0, raf = 0, vis = false;
  if (matchMedia("(pointer: fine)").matches) {
    sec.addEventListener("pointermove", e => { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }, { passive: true });
    sec.addEventListener("pointerleave", () => { mx = my = 0; });
  }
  function step(){
    const r = sec.getBoundingClientRect(), vh = innerHeight;
    const p = Math.max(-1.2, Math.min(1.2, (r.top + r.height / 2 - vh / 2) / vh));
    cx += (mx - cx) * .06; cy += (my - cy) * .06;
    for (const l of layers) {
      const x = -cx * l.d * 22, y = p * l.d * 110 - cy * l.d * 14;
      l.el.style.transform = l.svg ? `translate(${x.toFixed(2)}px,${y.toFixed(2)}px)`
                                   : `translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,0)`;
    }
    raf = vis ? requestAnimationFrame(step) : 0;
  }
  new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis && !raf) raf = requestAnimationFrame(step); })
    .observe(sec);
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
