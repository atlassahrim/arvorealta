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
    """a planet on the line: one flat amber body in its glow, a ring round it
       at ro, and a pair of chamfered brackets bo outside the body"""
    g, h, c = r + bo, r + bo - 2, 4
    br = []
    for s in (-1, 1):
        x0, x1 = cx + s * (g - c), cx + s * g
        br.append(f"M{_n(x0)},{_n(cy - h)} L{_n(x1)},{_n(cy - h + c)} L{_n(x1)},{_n(cy + h - c)} L{_n(x0)},{_n(cy + h)}")
    o = [f'<g class="hx-pl" data-pl="{n}">',
         f'<circle class="hx-gl" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r * 3.4)}" fill="url(#hxpg-{suf})"/>',
         f'<circle class="hx-bo" cx="{_n(cx)}" cy="{_n(cy)}" r="{r}"/>',
         f'<circle class="hx-rg" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r + ro)}"/>',
         f'<path class="hx-pb" d="{" ".join(br)}"/>',
         f'<path class="hx-pc" d="M{_n(cx)},{_n(cy - h - 7)} V{_n(cy - h - 3)} M{_n(cx)},{_n(cy + h + 3)} V{_n(cy + h + 7)}"/>']
    if ring:
        o.append(f'<circle class="hx-ring" cx="{_n(cx)}" cy="{_n(cy)}" r="{_n(r + ro)}"/>')
    o.append('</g>')
    return "".join(o)
def _ruler(c, cross, H, fr, rd, dashes):
    """the beauty line's measure, which turns: ticks outside it, a faint rule
       inside, very small numbers set between the crossings and turned along
       the arc, and a scatter of short dashes, as in the reference"""
    cx, cy, r = c
    th = lambda y: math.degrees(math.asin(max(-1, min(1, (cy - y) / r))))
    mids = [(p + q) / 2 for p, q in zip(cross, cross[1:])]
    majors = [th(m) for m in mids]
    sp = (majors[0] - majors[-1]) / (len(majors) - 1)
    top, bot = th(-6), th(H + 6)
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
    vb = g.get("vx", 0)
    pa = ' preserveAspectRatio="xMinYMid meet"' if vb else ""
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
    # the texture: particles and one glitter band, under everything
    o.append(_particles(*g["dust"]))
    o.append(_band(*g["band"]))
    # the beauty line: the round ruler, its band of dots, and its two names
    cross = [O[0], O[2], O[4]]
    o.append(_ruler(B, cross, H, g["fr"], g["rd"], g["dashes"]))
    run = (f"M{_n(px(yD))},{yD} H{_n(bx_(yD))} A{B[2]},{B[2]} 0 0 1 {_n(bx_(y0))},{y0} H{_n(px(y0))}")
    o.append(f'<path class="hx-arc" d="{_left_arc(B, -4, H + 4, False)}"/>'
             f'<path class="hx-arc-hot" d="{run}"/><path class="hx-run" data-run="arc" d="{run}"/>')
    L0 = lambda y: _n(BT[2] * (_phi(BT, B[1] + bs) - _phi(BT, y)))
    o.append(f'<text class="hx-ot hx-vb" font-size="{g["fc"]}"><textPath href="#hxb-{suf}" startOffset="{L0((O[0] + O[2]) / 2)}" '
             f'text-anchor="middle" data-t="lab.hBeauty">Beauty line</textPath></text>')
    o.append(f'<text class="hx-at" font-size="{g["fa"]}"><textPath href="#hxb-{suf}" startOffset="{L0((O[2] + O[4]) / 2)}" '
             f'text-anchor="middle" data-t="lab.hArc">Few see this line</textPath></text>')
    o.append(f'<line class="hx-scan" x1="{g["scan"][0]}" x2="{g["scan"][1]}" y1="0" y2="0"/>')
    # the clarity line: the whole orbit faint, its measure, and its title
    o.append(f'<path class="hx-orb" d="{_left_arc(C, -4, H + 4, False)}"/>')
    o.append(_ticks(C, [math.degrees(_phi(C, O[j])) for j in (0, 2, 4)], g["tsk"], g["tstep"], (8, H - 8)))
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

WIDE = dict(cls="dia-w", id="w", w=1000, h=430, vx=40, speed=180,
            orb=(500, 215, 260), beauty=(1040, 215, 420), ct=38, tspan=190, bt=26,
            origins=[80, 147.5, 215, 282.5, 350], rows=[36, 147.5, 246, 282.5, 392],
            planet=13, ro=6, pb=12,
            bends={"01": 690, "02": 668, "03": 688},
            lxs=(820, 740, 776), lle=430, llx=440, drift=("11s", "13s", "9.5s"),
            le=24, br=20, bw=2.5, bh=20, bo=10, box=8, tx=8, sy=13, gy=10, gg=5, hl=44,
            fn=14, fs=10.5, fln=9, fm=7.5, fr=6.5, fc=7.5, fa=7.5,
            seg=(14, 30), dg=4, dy=8, lw=24, pr=(12, 4.2), tstep=2.5, tsk=6, rd=9,
            dashes=(22, 5), scan=(60, 600),
            dust=(90, 52, 1000, 8, 422, 3), band=(190, 40, 1000, 314, 10, 9))
PHONE = dict(cls="dia-p", id="p", w=360, h=446, speed=150,
             orb=(430, 230, 360), beauty=(700, 230, 545), ct=28, tspan=210, bt=20,
             origins=[50, 140, 230, 320, 410], rows=[50, 140, 230, 320, 410],
             planet=9.5, ro=4.5, pb=9, bends={},
             lxs=(228, 206, 214), lle=150, llx=196, drift=("11s", "13s", "9.5s"),
             le=18, br=15, bw=2, bh=17, bo=8, box=6, tx=6, sy=11, gy=8, gg=4, hl=28,
             fn=11.5, fs=7, fln=7, fm=6.5, fr=6, fc=6, fa=6,
             seg=(6, 14), dg=3.4, dy=6.5, lw=14, pr=(9, 3.4), tstep=1.5, tsk=3.5, rd=7,
             dashes=(12, 5), scan=(16, 176),
             dust=(44, 10, 350, 6, 440, 3), band=(70, 0, 360, 280, 5, 9))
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
    <p class="sr" data-t="lab.diaAlt">Purpose, brand and documents, three planets on one orbit, the clarity line.</p>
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
  "lab.diaAlt": "Three planets on one orbit named the clarity line: purpose, which is never money; brand, which is never the assets; and documents, which are never just the information. Inside it runs a second orbit, the beauty line, drawn as a round ruler, and every step crosses it on the way to its name; few see this line. Between the steps two weak, broken lines leave the clarity line and die before they reach the beauty line, each named loop: building to sell first can break this link, and having loose intel can break this link.",
  "lab.hP": "Purpose", "lab.hPs": "Never money",
  "lab.hL1a": "Building to sell first", "lab.hL1b": "can break this link.",
  "lab.hB": "Brand", "lab.hBs": "Never the assets",
  "lab.hL2a": "Having loose intel", "lab.hL2b": "can break this link.",
  "lab.hD": "Documents", "lab.hDs": "Never just the information",
  "lab.hClarity": "Clarity line", "lab.hBeauty": "Beauty line", "lab.hLoop": "Loop", "lab.hArc": "Few see this line",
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
   A readout, as in the owner's reference. A pulse runs down the clarity
   line; each planet it passes flares and its leader carries a bright bar
   to its label. At documents it turns and climbs the beauty line, which
   fills behind it and lights its brackets, and it arrives back at the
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
