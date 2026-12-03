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
# ── the owner's framework, as a readout (3 December, his red-ink pass) ──
#    Three steps on one straight line: purpose, brand and documents. The
#    line is named Clarity. Between the steps two loops leave it as weak,
#    broken lines that fade before they reach their label, named Loop. The
#    faint arc on the left is named Beauty: it takes the time that comes
#    back down the line round to the purpose again, and few see it, so it
#    carries brackets rather than strength. Everything is the brand's
#    amber, and the readout carries the reference's quiet data: a big
#    round ruler with very small numbers, planets on the line, dots and
#    short bars beside each step, particles and two dotted contours. None
#    of that data is read; it is the drawing's texture. One wide drawing
#    from 900px, one tall one below it.
def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")
def _hash(i, s):
    v = math.sin(i * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)
#   kind, number, name key, name, sub key, sub
_ROWS = [
    ("s", "01", "lab.hP",  "Purpose",       "lab.hPs",  "Never money"),
    ("l", "1",  "lab.hL1", "Built to sell", "lab.hL1s", "Money · sales · prestige"),
    ("s", "02", "lab.hB",  "Brand",         "lab.hBs",  "Never the assets"),
    ("l", "2",  "lab.hL2", "Loose intel",   "lab.hL2s", "Rework · a loose pipeline"),
    ("s", "03", "lab.hD",  "Documents",     "lab.hDs",  "Never just the information"),
]
def _lead(x0, y0, bx, y1, x1, r=7):
    """a leader: across from the line, one 45 degree bend, across to the label"""
    dy = y1 - y0
    if bx is None or abs(dy) < .5:
        return f"M{_n(x0)},{_n(y0)} H{_n(x1)}"
    s = 1 if dy > 0 else -1
    k = r / 2 ** .5
    ex = bx + abs(dy)
    return (f"M{_n(x0)},{_n(y0)} H{_n(bx - r)} Q{_n(bx)},{_n(y0)} {_n(bx + k)},{_n(y0 + s * k)} "
            f"L{_n(ex - k)},{_n(y1 - s * k)} Q{_n(ex)},{_n(y1)} {_n(ex + r)},{_n(y1)} H{_n(x1)}")
def _lead_len(x0, y0, bx, y1, x1):
    dy = abs(y1 - y0)
    return (x1 - x0) - dy + dy * 2 ** .5 if bx is not None and dy > .5 else x1 - x0
def _weak(L, a=(7, 2.4), b=(1.2, 9)):
    """a dash pattern that breaks up along its length: long dashes and short
       gaps at the line, short dashes and long gaps at the far end"""
    o, p = [], 0.0
    while p < L + 30:
        f = min(1, p / L)
        d, g = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        o += [d, g]; p += d + g
    return " ".join(_n(v) for v in o)
def _plus(x, y, s=4):
    return f'<path class="hx-px" d="M{_n(x - s)},{_n(y)} H{_n(x + s)} M{_n(x)},{_n(y - s)} V{_n(y + s)}"/>'
def _ell(sx, cy, rx, ry, phi):
    """a point on the left half-ellipse, phi in degrees from 90 (bottom) to 270 (top)"""
    f = math.radians(phi)
    px, py = sx + rx * math.cos(f), cy + ry * math.sin(f)
    nx, ny = math.cos(f) / rx, math.sin(f) / ry
    m = math.hypot(nx, ny)
    return px, py, nx / m, ny / m
def _arc_frac(rx, ry, phi):
    """the fraction of the arc's length from the bottom to phi"""
    def length(a1):
        n, s, px, py = 400, 0.0, 0.0, ry
        for i in range(1, n + 1):
            f = math.radians(90 + (a1 - 90) * i / n)
            x, y = rx * math.cos(f), ry * math.sin(f)
            s += math.hypot(x - px, y - py); px, py = x, y
        return s
    return length(phi) / length(270)
def _ticks(sx, cy, rx, ry, skip, step=5, every=6, short=4, long=9):
    o = []
    for i in range(1, int(180 / step)):
        phi = 90 + i * step
        if any(abs(phi - s) < 5 for s in skip):
            continue
        px, py, nx, ny = _ell(sx, cy, rx, ry, phi)
        ln = long if i % every == 0 else short
        o.append(f"M{_n(px + nx * 3)},{_n(py + ny * 3)} L{_n(px + nx * (3 + ln))},{_n(py + ny * (3 + ln))}")
    return f'<path class="hx-tk" d="{" ".join(o)}"/>'
def _arc_brackets(sx, cy, rx, ry, phis, a=7, w=6, f=3):
    """a pair of square brackets around the beauty line at each angle"""
    o = []
    for phi in phis:
        px, py, nx, ny = _ell(sx, cy, rx, ry, phi)
        tx, ty = -ny, nx
        d = []
        for s in (-1, 1):
            bx, by = px + s * a * tx, py + s * a * ty
            pts = [(bx + w * nx - s * f * tx, by + w * ny - s * f * ty), (bx + w * nx, by + w * ny),
                   (bx - w * nx, by - w * ny), (bx - w * nx - s * f * tx, by - w * ny - s * f * ty)]
            d.append("M" + " L".join(f"{_n(x)},{_n(y)}" for x, y in pts))
        o.append(f'<path class="hx-ab" data-k="{_arc_frac(rx, ry, phi):.3f}" d="{" ".join(d)}"/>')
    return "".join(o)
def _planet(cx, cy, r, suf, n, ring=False):
    """a planet on the line, lit from the upper left, in a pair of chamfered brackets"""
    g, h, c = r + 6, r + 4, 4
    br = []
    for s in (-1, 1):
        x0, x1 = cx + s * (g - c), cx + s * g
        br.append(f"M{_n(x0)},{_n(cy - h)} L{_n(x1)},{_n(cy - h + c)} L{_n(x1)},{_n(cy + h - c)} L{_n(x0)},{_n(cy + h)}")
    o = [f'<g class="hx-pl" data-pl="{n}">',
         f'<circle class="hx-gl" cx="{cx}" cy="{cy}" r="{_n(r * 2.7)}" fill="url(#hxpg-{suf})"/>',
         f'<circle class="hx-bo" cx="{cx}" cy="{cy}" r="{r}" fill="url(#hxpb-{suf})"/>',
         f'<circle class="hx-rm" cx="{cx}" cy="{cy}" r="{_n(r - .5)}"/>',
         f'<path class="hx-pb" d="{" ".join(br)}"/>',
         f'<path class="hx-pc" d="M{cx},{_n(cy - h - 7)} V{_n(cy - h - 3)} M{cx},{_n(cy + h + 3)} V{_n(cy + h + 7)}"/>']
    if ring:
        o.append(f'<circle class="hx-ring" cx="{cx}" cy="{cy}" r="{r + 2}"/>')
    o.append('</g>')
    return "".join(o)
def _ruler(cx, cy, r, rows, H, fr):
    """a big round ruler: its arc crosses the leaders, with very small numbers
       set between the label rows so no number sits on a line"""
    th = lambda y: math.degrees(math.asin(max(-1, min(1, (cy - y) / r))))
    mids = [(a + b) / 2 for a, b in zip(rows, rows[1:])]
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
            (x0, y0), (x1, y1) = pt(a, r), pt(a, r + ln)
            tk.append(f"M{_n(x0)},{_n(y0)} L{_n(x1)},{_n(y1)}")
        x, y = pt(m, r + 14)
        nums.append(f'<text class="hx-rn" x="{_n(x)}" y="{_n(y + fr * .36)}" font-size="{fr}" text-anchor="end">{120 + 15 * i:03d}</text>')
    (ax, ay), (bx, by) = pt(top, r), pt(bot, r)
    (ix, iy), (jx, jy) = pt(top, r - 11), pt(bot, r - 11)
    return (f'<g class="hx-ruler" data-cx="{cx}" data-cy="{cy}">'
            f'<path class="hx-rl" d="M{_n(ax)},{_n(ay)} A{r},{r} 0 0 0 {_n(bx)},{_n(by)}"/>'
            f'<path class="hx-rd" d="M{_n(ix)},{_n(iy)} A{r - 11},{r - 11} 0 0 0 {_n(jx)},{_n(jy)}"/>'
            f'<path class="hx-rt" d="{" ".join(tk)}"/>' + "".join(nums) + '</g>')
def _contour(cx, cy, rx, ry, a0, a1, seed):
    pts = []
    for i in range(0, int((a1 - a0) / 4) + 1):
        a = math.radians(a0 + i * 4)
        k = 1 + .045 * math.sin(3 * a + seed) + .03 * math.sin(5 * a + 2 * seed)
        pts.append(f"{_n(cx + rx * k * math.cos(a))},{_n(cy + ry * k * math.sin(a))}")
    return f'<path class="hx-ct" d="M{" L".join(pts)}"/>'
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

def _scan(g):
    """one drawing from a geometry: g holds every measure that differs"""
    SX, RX, RY, CY = g["sx"], g["rx"], g["ry"], g["cy"]
    W, H, LX, suf = g["w"], g["h"], g["lx"], g["id"]
    O, R, PR = g["origins"], g["rows"], g["planets"]
    y0, yD = O[0], O[-1]
    vb = g.get("vx", 0)
    pa = ' preserveAspectRatio="xMinYMid meet"' if vb else ""
    lx0, lx1 = SX + 4, LX - g["lend"]
    o = [f'<svg class="dia hx {g["cls"]}" viewBox="{vb} 0 {W - vb} {H}"{pa} data-speed="{g["speed"]}" aria-hidden="true">',
         '<defs>',
         f'<radialGradient id="hxf-{suf}"><stop offset="0" stop-color="#C9965A" stop-opacity=".13"/>'
         f'<stop offset=".5" stop-color="#C9965A" stop-opacity=".05"/><stop offset="1" stop-color="#C9965A" stop-opacity="0"/></radialGradient>',
         f'<radialGradient id="hxpb-{suf}" cx=".38" cy=".34" r=".78"><stop offset="0" stop-color="#FFF0D2"/>'
         f'<stop offset=".3" stop-color="#EBC28A"/><stop offset=".66" stop-color="#BD9059"/><stop offset="1" stop-color="#5A3D20"/></radialGradient>',
         f'<radialGradient id="hxpg-{suf}"><stop offset="0" stop-color="#E9BE80" stop-opacity=".5"/>'
         f'<stop offset=".38" stop-color="#BD9059" stop-opacity=".16"/><stop offset="1" stop-color="#BD9059" stop-opacity="0"/></radialGradient>',
         f'<linearGradient id="hxlf-{suf}" gradientUnits="userSpaceOnUse" x1="{lx0}" y1="0" x2="{lx1}" y2="0">'
         f'<stop offset="0" stop-color="#BD9059" stop-opacity=".72"/><stop offset="1" stop-color="#BD9059" stop-opacity=".1"/></linearGradient>',
         f'<path id="hxa-{suf}" d="M{SX},{_n(CY + RY - g["ti"])} A{RX - g["ti"]},{RY - g["ti"]} 0 0 1 {SX},{_n(CY - RY + g["ti"])}"/>',
         f'<path id="hxb-{suf}" d="M{SX},{_n(CY + RY + g["to"])} A{RX + g["to"]},{RY + g["to"]} 0 0 1 {SX},{_n(CY - RY - g["to"])}"/>',
         '</defs>']
    # fog, contours and particles: the texture, under everything
    fx, fy = g["fog"]
    o.append(f'<ellipse cx="{SX}" cy="{CY}" rx="{fx}" ry="{fy}" fill="url(#hxf-{suf})"/>')
    o.append(f'<ellipse cx="{SX}" cy="{y0}" rx="{_n(fx * .45)}" ry="{_n(fy * .4)}" fill="url(#hxf-{suf})"/>')
    for c in g["contours"]:
        o.append(_contour(*c))
    o.append(_particles(*g["dust"]))
    o += [_plus(x, y) for x, y in g["plus"]]
    o.append(_ruler(*g["ruler"], R, H, g["fr"]))
    # the beauty line: from documents round to purpose, with its measure,
    # its brackets and its two names, the one outside and the one inside
    arc = f"M{SX},{yD} A{RX},{RY} 0 0 1 {SX},{y0}"
    phis = g["brk"]
    o.append(_ticks(SX, CY, RX, RY, phis))
    o.append(f'<path class="hx-arc" d="{arc}"/><path class="hx-arc-hot" d="{arc}"/><path class="hx-run" data-run="arc" d="{arc}"/>')
    o.append(_arc_brackets(SX, CY, RX, RY, phis, *g["ab"]))
    o.append(f'<text class="hx-vl hx-vb" font-size="{g["fv"]}"><textPath href="#hxb-{suf}" startOffset="50%" text-anchor="middle" data-t="lab.hBeauty">Beauty</textPath></text>')
    o.append(f'<text class="hx-at" font-size="{g["fa"]}"><textPath href="#hxa-{suf}" startOffset="50%" text-anchor="middle" data-t="lab.hArc">Few see this line</textPath></text>')
    o.append(f'<line class="hx-scan" x1="{g["scan"][0]}" x2="{g["scan"][1]}" y1="0" y2="0"/>')
    # a scale beside the clarity line, broken where the planets sit
    sc = []
    for i, y in enumerate(range(int(y0) + 6, int(yD) - 5, 8)):
        if any(abs(y - O[j]) < PR[k] + 9 for k, j in enumerate((0, 2, 4))):
            continue
        sc.append(f"M{SX - 4},{y} H{SX - (11 if i % 5 == 0 else 7)}")
    o.append(f'<path class="hx-sc" d="{" ".join(sc)}"/>')
    vx_, vy_ = g["vc"]
    o.append(f'<text class="hx-vl hx-vc" x="{_n(SX - vx_)}" y="{vy_}" font-size="{g["fv"]}" text-anchor="middle" '
             f'transform="rotate(-90 {_n(SX - vx_)} {vy_})" data-t="lab.hClarity">Clarity</text>')
    si = 0
    for (kind, num, k, t, ks, ts), oy, ry in zip(_ROWS, O, R):
        bx = g["bends"].get(num)
        if kind == "s":
            pr = PR[si]; si += 1
            x0 = SX + pr + 11
            d = _lead(x0, oy, bx, ry, LX - g["le"])
            o.append(f'<g class="hx-step" data-step="{si}" data-y="{oy}">')
            o.append(f'<path class="hx-ld" d="{d}"/><path class="hx-hot" d="{d}"/>')
            # beside the planet: its number, a short bright bar on the leader, a row of dots
            o.append(f'<text class="hx-mi" x="{_n(x0 + 2)}" y="{_n(oy - 5)}" font-size="{g["fm"]}">{num}</text>')
            sb = g["seg"]
            o.append(f'<path class="hx-seg" d="M{_n(x0 + sb[0])},{oy} H{_n(x0 + sb[0] + sb[1])}"/>')
            o.append("".join(f'<circle class="hx-dt" cx="{_n(x0 + 3 + i * g["dg"])}" cy="{_n(oy + g["dy"])}" r=".9"/>' for i in range(6)))
            # the label: a bar, a box, the name, what it is never, and its readout rows
            o.append(f'<rect class="hx-br" x="{LX - g["br"]}" y="{_n(ry - g["bh"] / 2)}" width="{g["bw"]}" height="{g["bh"]}"/>')
            b = g["box"]
            o.append(f'<rect class="hx-bx" x="{_n(LX - g["bo"])}" y="{_n(ry - b / 2)}" width="{b}" height="{b}"/>'
                     f'<rect class="hx-bd" x="{_n(LX - g["bo"] + b / 2 - 1.25)}" y="{_n(ry - 1.25)}" width="2.5" height="2.5"/>')
            o.append(f'<text class="hx-nm" x="{LX + g["tx"]}" y="{_n(ry - 3)}" font-size="{g["fn"]}" data-t="{k}">{t}</text>')
            o.append(f'<text class="hx-sb" x="{LX + g["tx"]}" y="{_n(ry + g["sy"])}" font-size="{g["fs"]}" data-t="{ks}">{ts}</text>')
            gy = ry + g["sy"] + g["gy"]
            o.append("".join(f'<circle class="hx-gd" cx="{_n(LX + g["tx"] + 1 + i * g["gg"])}" cy="{_n(gy)}" r=".8"/>' for i in range(14)))
            hx0 = LX + g["tx"] + 14 * g["gg"] + 6
            o.append(f'<path class="hx-hl" d="M{_n(hx0)},{_n(gy)} H{_n(hx0 + g["hl"])}"/>'
                     f'<path class="hx-hb" d="M{_n(hx0)},{_n(gy)} H{_n(hx0 + g["hl"] * .3)}"/>')
            o.append('</g>')
        else:
            x0 = lx0
            d = _lead(x0, oy, bx, ry, lx1)
            L = _lead_len(x0, oy, bx, ry, lx1)
            o.append(f'<g class="hx-loop" data-loop="{num}">')
            o.append(f'<path class="hx-ll" d="{d}" stroke="url(#hxlf-{suf})" stroke-dasharray="{_weak(L)}"/>')
            o.append(f'<text class="hx-lw" x="{_n(x0 + g["lw"])}" y="{_n(oy - 5)}" font-size="{g["fm"]}" data-t="lab.hLoop">Loop</text>')
            o.append(f'<text class="hx-ln" x="{LX + g["tx"]}" y="{_n(ry - 3)}" font-size="{g["fln"]}" data-t="{k}">{t}</text>')
            o.append(f'<text class="hx-ls" x="{LX + g["tx"]}" y="{_n(ry + g["sy"])}" font-size="{g["fls"]}" data-t="{ks}">{ts}</text>')
            o.append(f'<circle class="hx-ldot" r="{g["pr"][1] * .7}"/>')
            o.append(f'<rect class="hx-jn" x="{SX - 1.75}" y="{oy - 1.75}" width="3.5" height="3.5"/>')
            o.append('</g>')
    # the clarity line itself, then the planets on it
    o.append(f'<path class="hx-sp" d="M{SX},{y0} V{yD}"/><path class="hx-run" data-run="spine" data-y0="{y0}" d="M{SX},{y0} V{yD}"/>')
    for i, (j, pr) in enumerate(zip((0, 2, 4), PR)):
        o.append(_planet(SX, O[j], pr, suf, i + 1, ring=(i == 0)))
    o.append(f'<g class="hx-pulse"><circle r="{g["pr"][0]}" class="halo"/><circle r="{g["pr"][1]}" class="core"/></g>')
    o.append('</svg>')
    return "".join(o)

WIDE = dict(cls="dia-w", id="w", w=1000, h=430, vx=40, speed=180,
            sx=250, rx=150, ry=119, cy=215, ti=16, to=24, fog=(250, 215),
            origins=[96, 156, 215, 274, 334], rows=[44, 130, 215, 300, 386], planets=(21, 13, 16),
            bends={"01": 470, "1": 490, "2": 490, "03": 470},
            lx=740, le=24, lend=10, br=20, bw=2.5, bh=20, bo=10, box=8, tx=8, sy=13, gy=10, gg=5, hl=44,
            fn=14, fs=10.5, fln=12.5, fls=10, fm=7.5, fr=6.5, fv=10.5, fa=9,
            seg=(26, 14), dg=4, dy=8, lw=24, vc=(28, 275), pr=(12, 4.2),
            brk=(108, 132, 228, 252), ab=(7, 6, 3),
            ruler=(1180, 215, 560), scan=(60, 430),
            contours=[(236, 222, 196, 186, 120, 395, .7), (318, 352, 96, 58, 200, 345, 2.1)],
            dust=(74, 52, 700, 8, 422, 3),
            plus=[(110, 40), (118, 404), (560, 172), (560, 258), (430, 20)])
PHONE = dict(cls="dia-p", id="p", w=360, h=446, speed=150,
             sx=108, rx=58, ry=180, cy=230, ti=12, to=20, fog=(140, 230),
             origins=[50, 140, 230, 320, 410], rows=[50, 140, 230, 320, 410], planets=(15, 10, 12),
             bends={},
             lx=196, le=18, lend=8, br=15, bw=2, bh=17, bo=8, box=6, tx=6, sy=11, gy=8, gg=4, hl=28,
             fn=11.5, fs=8.2, fln=10.5, fls=8, fm=6.5, fr=6, fv=8.5, fa=7.5,
             seg=(18, 9), dg=3.4, dy=6.5, lw=14, vc=(22, 275), pr=(9, 3.4),
             brk=(110, 134, 226, 250), ab=(5, 4.5, 2.4),
             ruler=(990, 230, 840), scan=(16, 176),
             contours=[(100, 236, 86, 214, 120, 380, .7)],
             dust=(40, 14, 176, 6, 440, 3),
             plus=[(24, 22), (30, 428)])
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
  "lab.diaAlt": "Three steps on one straight line named clarity: purpose, which is never money; brand, which is never the assets; and documents, which are never just the information. Between the steps two weak, broken lines leave the line and fade out, each named loop: a brand built to sell, and loose intel, information that is not tied to one line of decisions. A faint line named beauty runs from documents back round to purpose, and few see it.",
  "lab.hP": "Purpose", "lab.hPs": "Never money",
  "lab.hL1": "Built to sell", "lab.hL1s": "Money · sales · prestige",
  "lab.hB": "Brand", "lab.hBs": "Never the assets",
  "lab.hL2": "Loose intel", "lab.hL2s": "Rework · a loose pipeline",
  "lab.hD": "Documents", "lab.hDs": "Never just the information",
  "lab.hClarity": "Clarity", "lab.hBeauty": "Beauty", "lab.hLoop": "Loop", "lab.hArc": "Few see this line",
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
    const y0 = +spine.dataset.y0;
    const steps = qa("[data-step]").map(g => ({ g, y: +g.dataset.y, hot: g.querySelector(".hx-hot"),
      pl: q(`[data-pl="${g.dataset.step}"]`), lit: 0 }));
    const brs = qa(".hx-ab").map(b => ({ b, k: +b.dataset.k }));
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
      brs.forEach(x => x.b.classList.remove("on"));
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
      if (ruler) ruler.setAttribute("transform", `rotate(${(Math.sin(t * .38) * 1.4).toFixed(3)} ${rc})`);
      const c = (now - c0) / 1000 * SPEED;
      if (c < LS) {
        if (!has("going")) svg.classList.add("going", "scanning");
        const p = put(pulse, spine, c);
        scan.setAttribute("transform", `translate(0 ${p.y.toFixed(1)})`);
        for (const s of steps) if (!fired.has(s) && s.y - y0 <= c + .5) fire(s, now);
      } else if (c < LS + LA) {
        if (!has("beauty")) {
          svg.classList.add("beauty"); svg.classList.remove("scanning");
          for (const s of steps) if (!fired.has(s)) fire(s, now);
        }
        const a = c - LS;
        put(pulse, arc, a);
        arcHot.style.strokeDashoffset = (LA - a).toFixed(1);
        for (const x of brs) if (a / LA >= x.k) x.b.classList.add("on");
      } else if (!has("arrived")) {
        svg.classList.add("arrived"); svg.classList.remove("going");
        arcHot.style.strokeDashoffset = 0;
        brs.forEach(x => x.b.classList.add("on"));
        fire(steps[0], now);
      } else if (c > LS + LA + SPEED * (HOLD + REST)) {
        clearCycle(); c0 = now;
      } else if (c > LS + LA + SPEED * HOLD && has("beauty")) {
        svg.classList.remove("beauty", "arrived");
        brs.forEach(x => x.b.classList.remove("on"));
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
