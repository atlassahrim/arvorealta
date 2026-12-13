"""Write lab/home/index.html from bid-visuals/index.html, the offer page
that was the home page until 13 December.

Every change is a literal replacement that must match exactly once, so a
change to the live page that moves one of these strings fails loudly here
instead of producing a lab that silently differs in some other way.
"""
import math, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "bid-visuals" / "index.html").read_text(encoding="utf-8")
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
'''  <a href="#top"   data-rail><span data-t="lab.r0">Score</span><i></i></a>
  <a href="#work"  data-rail><span data-t="lab.rWork">How</span><i></i></a>
  <a href="#open"  data-rail><span data-t="lab.rOpen">Tenders</span><i></i></a>
  <a href="#price" data-rail><span data-t="lab.rTiers">Tiers</span><i></i></a>
  <a href="#start" data-rail><span data-t="lab.rStart">Start</span><i></i></a>''')

# the bar's action is the page's one ask: the free score
sub('''<div class="langs" id="langs" role="group" aria-label="Language"></div>
  <button class="act act-grad" data-cta data-t="cta">''',
    '''<div class="langs" id="langs" role="group" aria-label="Language"></div>
  <button class="act act-grad" data-cta="url" data-t="cta">''')

# ── one sky under every fold (3 December) ──────────────────────────────
#    A fixed canvas behind the whole page, so the folds are transparent
#    over one field of stars rather than five grounds. Script draws it.
sub('<div class="grain" aria-hidden="true"></div>',
    '<div class="grain" aria-hidden="true"></div>\n<canvas class="lx-sky" id="sky" aria-hidden="true"></canvas>\n<canvas class="lx-sky lx-lines" id="skyl" aria-hidden="true"></canvas>')

# ── the owner's symbol, as a sun ───────────────────────────────────────
#    The symbol is a fan: seven spokes and two arms meeting at one point,
#    under a crown, with a tip below. Flattened here out of the nested
#    transforms the file was exported with, and moved so the point the
#    spokes meet is the origin. That point, C, is the least-squares meeting
#    point of the eight openings' axes, measured once off the file.
def _n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")
def _hash(i, s):
    v = math.sin(i * 12.9898 + s * 78.233) * 43758.5453
    return v - math.floor(v)
SYM_C = (1757.935, 1587.421)
SPOKES = (155.7, 139.5, 117.2, 90.7, 63.9, 41.6, 24.8)     # degrees, anticlockwise from east
ARMS = (173.4, 6.6)
def _symbol():
    s = (ROOT / "brand" / "book-arv" / "img" / "arvo-symbol-amber-2.svg").read_text(encoding="utf-8")
    d = re.search(r'<path d="([^"]+)"', s).group(1)
    def m(a, b, c, dd, e, f): return [[a, c, e], [b, dd, f], [0, 0, 1]]
    def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    M = mul(mul(m(1, 0, 0, 1, -27.0826, 0), m(8.65059e-17, 1.41275, -3.4393, 2.10596e-16, 2063.37, 909.546)),
            m(7.15705e-16, -4.80118, 9.319, 2.34393e-16, -8009.44, 8729.07))
    tp = lambda x, y: (M[0][0] * x + M[0][1] * y + M[0][2] - SYM_C[0], M[1][0] * x + M[1][1] * y + M[1][2] - SYM_C[1])
    tok = re.findall(r"[MCZ]|-?\d*\.?\d+(?:e-?\d+)?", d)
    assert set(t for t in tok if t.isalpha()) <= set("MCZ"), "the symbol uses a command this flattener does not know"
    out, i, outer, cur, sub0 = [], 0, [], None, True
    while i < len(tok):
        t = tok[i]
        if t in "MCZ":
            out.append(t); i += 1
            if t == "Z": sub0 = False
            cmd = t; continue
        n = 2 if cmd == "M" else 6
        ps = [tp(float(tok[i + k]), float(tok[i + k + 1])) for k in range(0, n, 2)]; i += n
        out.append(" ".join(f"{x:.1f},{y:.1f}" for x, y in ps) + " ")
        if sub0:
            if cmd == "M": cur = ps[0]
            else: outer.append((cur, *ps)); cur = ps[-1]
    path = re.sub(r" ([MCZ])", r"\1", "".join(out)).strip()
    # the crown's outline, sampled, to measure how far each ray must start out
    poly = []
    for a, b, c, e in outer:
        for k in range(40):
            t = k / 40; u = 1 - t
            poly.append((u**3*a[0] + 3*u*u*t*b[0] + 3*u*t*t*c[0] + t**3*e[0],
                         u**3*a[1] + 3*u*u*t*b[1] + 3*u*t*t*c[1] + t**3*e[1]))
    def edge(adeg):
        a = math.radians(adeg); dx, dy = math.cos(a), -math.sin(a); best = 0
        for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
            ex, ey = x2 - x1, y2 - y1; den = dx * ey - dy * ex
            if abs(den) < 1e-9: continue
            t = (x1 * ey - y1 * ex) / den; u = (x1 * dy - y1 * dx) / den
            if t > 0 and 0 <= u <= 1: best = max(best, t)
        return best
    tip = max((p for p in poly), key=lambda p: p[1])
    return path, edge, tip

_LM = []
LIGHT_V = 1500          # the light's speed along the lines, in the file's units a second
def _line_mark():
    """the symbol as the shape in thin lines, not as its outline: one hairline
       down the middle of each of its strokes. The crown is the band's centre
       line, bending out to meet the silhouette at its two ends; seven ribs run
       from the point the spokes meet; a stem drops from there to the tip; and
       the base is the leaf's own lower edge, from the tip out to the ends.
       Every part runs from the tip outward, so a light can travel the shape
       in order. Returns (d, length, start, group): start is when the light
       enters that part, in seconds, and group orders the drawing-on"""
    if _LM: return _LM
    path, edge, tip = _symbol()
    def sample(sub):
        tok = re.findall(r"[MCZ]|-?\d*\.?\d+", sub); pts, cur, cmd, i = [], None, None, 0
        while i < len(tok):
            t = tok[i]
            if t in "MCZ": cmd = t; i += 1; continue
            if cmd == "M": cur = (float(tok[i]), float(tok[i + 1])); pts.append(cur); i += 2; continue
            a, b, c, e = cur, *[(float(tok[i + k]), float(tok[i + k + 1])) for k in (0, 2, 4)]; i += 6
            for k in range(1, 41):
                s = k / 40; u = 1 - s
                pts.append((u**3*a[0] + 3*u*u*s*b[0] + 3*u*s*s*c[0] + s**3*e[0],
                            u**3*a[1] + 3*u*u*s*b[1] + 3*u*s*s*c[1] + s**3*e[1]))
            cur = e
        return pts
    subs = [sample(s) for s in re.findall(r"M[^M]*", path)]
    outer, holes = subs[0], subs[1:]
    def hit(poly, adeg):
        a = math.radians(adeg); dx, dy = math.cos(a), -math.sin(a); best = None
        for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
            ex, ey = x2 - x1, y2 - y1; den = dx * ey - dy * ex
            if abs(den) < 1e-9: continue
            t = (x1 * ey - y1 * ex) / den; u = (x1 * dy - y1 * dx) / den
            if t > 0 and 0 <= u <= 1: best = t if best is None else max(best, t)
        return best
    # the crown band's inner edge is the openings' far edge; where a rib
    # stands between two openings, it is read across from either side
    rat = []
    for k in range(40, 870):
        a = k / 5; rin = max((r for r in (hit(h, a) for h in holes) if r), default=None)
        if rin: rat.append((a, rin / edge(a)))
    def ratio(a):
        lo = max((p for p in rat if p[0] <= a), default=rat[0], key=lambda p: p[0])
        hi = min((p for p in rat if p[0] >= a), default=rat[-1], key=lambda p: p[0])
        return lo[1] if hi[0] == lo[0] else lo[1] + (a - lo[0]) / (hi[0] - lo[0]) * (hi[1] - lo[1])
    P = lambda a, r: (r * math.cos(math.radians(a)), -r * math.sin(math.radians(a)))
    il = min(range(len(outer)), key=lambda i: outer[i][0])
    ir = max(range(len(outer)), key=lambda i: outer[i][0])
    it = max(range(len(outer)), key=lambda i: outer[i][1])
    L, R = outer[il], outer[ir]
    aL, aR = math.degrees(math.atan2(-L[1], L[0])), math.degrees(math.atan2(-R[1], R[0]))
    def crown_r(a):
        m = edge(a) * (1 + ratio(a)) / 2
        w = max(0, 1 - min(a - aR, aL - a) / 24); w = w * w * (3 - 2 * w)   # ease out to the point
        return m + (edge(a) - m) * w
    def run(i0, i1):
        n, seq, i = len(outer), [], i0
        while True:
            seq.append(outer[i])
            if i == i1: return seq
            i = (i + 1) % n
    # the base: the lower edge, which runs from one end through the tip to the other
    b1 = run(ir, il)
    base = b1 if it in [(ir + k) % len(outer) for k in range(len(b1))] else run(il, ir)
    k = base.index(outer[it])
    halves = [base[:k + 1][::-1], base[k:]]
    top = SPOKES[3]
    cr = [[P(a, crown_r(a)) for a in [top + s * j * .75 for j in range(int(abs(end - top) / .75) + 1)]] + [pt]
          for s, end, pt in ((-1, aR, R), (1, aL, L))]
    ribs = [[(0, 0), P(a, crown_r(a))] for a in SPOKES]
    stem = [tip, (0, 0)]
    ln = lambda pts: sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    d = lambda pts: "M" + " L".join(f"{_n(x)},{_n(y)}" for x, y in pts)
    t_rib = ln(stem) / LIGHT_V
    t_crown = t_rib + ln(ribs[3]) / LIGHT_V
    _LM.extend([(d(stem), ln(stem), 0, 0)] + [(d(h), ln(h), 0, 0) for h in halves] +
               [(d(r), ln(r), t_rib, 1) for r in ribs] + [(d(c), ln(c), t_crown, 2) for c in cr])
    return _LM

def sun_svg():
    """the symbol as a sun, drawn in thin lines: a bloom behind it, its ribs
       carried on out as rays, the crown echoed outward as a measure and as
       two waves that leave it, a light that travels the lines, and sparks.
       The origin is the point the spokes meet; every unit is the file's own.
       Line widths are in pixels times --k, which a script keeps at the
       file's units per pixel, so a hairline stays a hairline at any size"""
    path, edge, tip = _symbol()
    P = lambda a, r: (r * math.cos(math.radians(a)), -r * math.sin(math.radians(a)))
    crown = lambda s, a0=7, a1=173, st=1.5: "M" + " L".join(
        f"{_n(P(a0 + k * st, edge(a0 + k * st) * s)[0])},{_n(P(a0 + k * st, edge(a0 + k * st) * s)[1])}"
        for k in range(int((a1 - a0) / st) + 1))
    o = ['<svg class="lx-sun-svg" viewBox="-2400 -2300 4800 2700" data-k aria-hidden="true">', '<defs>',
         '<radialGradient id="sunBloom" cx="0" cy="-170" r="1650" gradientUnits="userSpaceOnUse">'
         '<stop offset="0" stop-color="#FFE7BC" stop-opacity=".46"/><stop offset=".22" stop-color="#F0C483" stop-opacity=".22"/>'
         '<stop offset=".55" stop-color="#BD9059" stop-opacity=".07"/><stop offset="1" stop-color="#BD9059" stop-opacity="0"/></radialGradient>',
         '<radialGradient id="sunRay" cx="0" cy="0" r="2900" gradientUnits="userSpaceOnUse">'
         '<stop offset=".3" stop-color="#F3CF95" stop-opacity=".8"/><stop offset=".55" stop-color="#D9A866" stop-opacity=".36"/>'
         '<stop offset="1" stop-color="#BD9059" stop-opacity="0"/></radialGradient>',
         '<filter id="sunGlow" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="22"/></filter>',
         '</defs>',
         '<circle class="sb" cx="0" cy="-170" r="1650" fill="url(#sunBloom)"/>']
    # the rays: each rib, and each end of the crown, carried on past it as a
    # hairline that fades to nothing; the low ones are shorter
    o.append('<g class="sr">')
    for i, a in enumerate((ARMS[0],) + SPOKES + (ARMS[1],)):
        (x0, y0), (x1, y1) = P(a, edge(a) + 70), P(a, edge(a) + 1080 * (.42 + .58 * math.sin(math.radians(a))))
        o.append(f'<path style="--i:{i}" d="M{_n(x0)},{_n(y0)} L{_n(x1)},{_n(y1)}"/>')
    o.append('</g>')
    # the measure: the crown's outline at 1.3 times, dotted, with ticks, very
    # small numbers turned along it and a scatter of dashes, as the readout's
    # beauty line is drawn; it turns a degree either way
    tk, nums, ds = [], [], []
    for k in range(4, 177, 2):
        r = edge(k) * 1.3
        ln = 64 if k % 10 == 0 else 26
        (ax, ay), (bx, by) = P(k, r + 20), P(k, r + 20 + ln)
        tk.append(f"M{_n(ax)},{_n(ay)} L{_n(bx)},{_n(by)}")
        if k % 20 == 10 and 18 <= k <= 162:
            nx, ny = P(k, r + 150)
            nums.append(f'<text x="{_n(nx)}" y="{_n(ny + 15)}" text-anchor="middle" '
                        f'transform="rotate({_n(90 - k)} {_n(nx)} {_n(ny)})">{k:03d}</text>')
    for i in range(30):
        a = 12 + 156 * _hash(i, 61)
        rr = edge(a) * (1.4 + .16 * _hash(i, 62))
        ln, t = 26 + 30 * _hash(i, 63), math.radians(360 * _hash(i, 64))
        x, y = P(a, rr)
        ds.append(f"M{_n(x - ln / 2 * math.cos(t))},{_n(y - ln / 2 * math.sin(t))} l{_n(ln * math.cos(t))},{_n(ln * math.sin(t))}")
    o.append(f'<g class="sm"><path class="sm-d" d="{crown(1.3)}"/><path class="sm-t" d="{" ".join(tk)}"/>'
             f'<path class="sm-s" d="{" ".join(ds)}"/>' + "".join(nums) + '</g>')
    o.append(f'<path class="so" d="{crown(1.62, 9, 171)}"/>')
    # two waves leave the crown, one after the other
    o.append(f'<path class="sw" d="{crown(1.02)}"/><path class="sw sw2" d="{crown(1.02)}"/>')
    # the mark in thin lines: a soft glow behind, the lines, which draw on
    # from the tip outward, and a light that travels them in the same order
    lm = _line_mark()
    o.append('<g class="sh">' + "".join(f'<path d="{d}"/>' for d, *_ in lm) + '</g>')
    o.append('<g class="ss">' + "".join(f'<path pathLength="100" style="--g:{g}" d="{d}"/>' for d, _, _, g in lm) + '</g>')
    o.append('<g class="sl">' + "".join(f'<path data-l="{_n(l)}" data-s="{s:.3f}" d="{d}"/>' for d, l, s, _ in lm) + '</g>')
    # sparks in the light, on the side the light goes
    o.append('<g class="sp">')
    for i in range(48):
        a = 8 + 164 * _hash(i, 71)
        x, y = P(a, edge(a) * (1.08 + .95 * _hash(i, 72) ** 1.4))
        r = 5 + 9 * _hash(i, 73) ** 2
        o.append(f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}"' + (f' class="tw" style="--d:-{_hash(i, 74) * 5:.2f}s"' if i % 3 else '') + '/>')
    o.append('</g>')
    o.append(f'<circle class="lx-tip" cx="{_n(tip[0])}" cy="{_n(tip[1])}" r="3"/>')
    o.append('</svg>')
    return "".join(o)

def mark_svg(cls):
    """the symbol alone, small, for the close: the sun again, in the same
       thin lines, now a star"""
    return (f'<svg class="{cls}" viewBox="-1700 -1000 3400 1300" data-k aria-hidden="true">'
            + "".join(f'<path d="{d}"/>' for d, *_ in _line_mark()) + '</svg>')

# the bar's mark is the same drawing, in place of the live page's gold raster
sub('<img src="/assets/img/arvo-mark-1-132.webp" alt="" width="132" height="49">', mark_svg("lx-bar-m"))

# ── I · the hero: the sun, and the one thing the page asks for ─────────
#    The photograph and its loop go. The words keep the live page's left
#    column and the symbol takes the right, shining; the sun's tip is where
#    the line starts that runs down the page. The field is the one action,
#    written once and used twice, here and at the close, in the owner's
#    sketch's form: a pill with a round arrow and the offer under it.
def url_form(fid):
    return f'''<form class="lx-url" id="{fid}" novalidate>
      <div class="lx-pill">
        <input type="url" id="{fid}In" name="url" inputmode="url" autocomplete="url"
               placeholder="Your website" aria-label="Your website" aria-describedby="{fid}Cap" spellcheck="false">
        <button type="submit" aria-label="Get a free score"><span aria-hidden="true">&rarr;</span></button>
      </div>
      <p class="lx-cap" id="{fid}Cap" data-t="lab.urlCap">Free score</p>
    </form>'''
between('  <div class="bed" aria-hidden="true">\n    <picture>', '  <div class="inner wrap">',
        '  <div class="bed" aria-hidden="true"></div>\n  <div class="lx-sun" aria-hidden="true">' + sun_svg() + '</div>\n\n')
between('    <p class="eyebrow" data-t="hero.eyebrow">', '  </div>\n</section>\n\n<!-- ACT III ─', '''    <p class="eyebrow lx-eb" data-t="lab.heroEyebrow">Public tenders</p>
    <h1><span class="ln"><span data-t="lab.h1">Documents<br>that score.</span></span></h1>
    <p class="sub" data-t="lab.heroSub">Competence shows in your signature documents.<br>We score one of yours against a live tender, free.</p>
    ''' + url_form("heroUrl") + '''
''')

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
    o = [f'<svg class="dia hx {g["cls"]}" viewBox="{vb} 0 {W - vb} {H}"{pa} data-speed="{g["speed"]}" '
         f'data-orb="{C[0]},{C[1]},{C[2]}" data-oy="{O[0]},{O[-1]}" aria-hidden="true">',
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

#   The full drawing takes the fold: about 1.26 wide to 1 tall, which is the
#   shape of the space the fold leaves it beside its text at 1440 x 900, and
#   its orbits run on past the top and bottom (ext) to meet a taller screen.
FULL = dict(cls="dia-f", id="f", w=1030, h=720, vx=120, par="xMaxYMid meet", ext=90, speed=230,
            orb=(600, 360, 420), beauty=(1230, 360, 620), ct=42, tspan=230, bt=28,
            origins=[130, 245, 360, 475, 590], rows=[86, 245, 396, 475, 636],
            planet=15, ro=7, pb=14,
            bends={"01": 690, "02": 648, "03": 684},
            lxs=(820, 740, 780), lle=392, llx=404, drift=("11s", "13s", "9.5s"),
            le=26, br=22, bw=2.8, bh=22, bo=11, box=9, tx=9, sy=14, gy=11, gg=5.5, hl=48,
            fn=17, fs=12, fln=10.5, fm=8.5, fr=7.5, fc=9, fa=8.5,
            seg=(15, 33), dg=4.5, dy=9, lw=26, pr=(14, 5), tstep=1.8, tsk=5, rd=10,
            dashes=(34, 5), scan=(150, 700))
PHONE = dict(cls="dia-p", id="p", w=360, h=446, speed=150,
             orb=(430, 230, 360), beauty=(700, 230, 545), ct=28, tspan=210, bt=20,
             origins=[50, 140, 230, 320, 410], rows=[50, 140, 230, 320, 410],
             planet=9.5, ro=4.5, pb=9, bends={},
             lxs=(228, 206, 214), lle=150, llx=196, drift=("11s", "13s", "9.5s"),
             le=18, br=15, bw=2, bh=17, bo=8, box=6, tx=6, sy=11, gy=8, gg=4, hl=28,
             fn=11.5, fs=7, fln=7, fm=6.5, fr=6, fc=6, fa=6,
             seg=(6, 14), dg=3.4, dy=6.5, lw=14, pr=(9, 3.4), tstep=1.5, tsk=3.5, rd=7,
             dashes=(12, 5), scan=(16, 176))
def diagram_full():
    return _scan(FULL)
def diagram_phone():
    return _scan(PHONE)
# ── II · how it works: the readout takes the fold, its text beside it ───
WORK = '''
<!-- LAB · fold II: how it works. The owner's framework as a readout that
     takes the whole fold, the text to its right; the page's sky behind it -->
<section class="work on-ink" id="work" data-tone="dark" aria-labelledby="workH2">
  <div class="wrap lx-head lw-head">
    <p class="eyebrow lx-eb rv" data-t="lab.workEyebrow">How does it work</p>
    <h2 class="rv" id="workH2" data-t="lab.workH2">Clarity first.</h2>
  </div>
  <div class="wrap lw-body">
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

# ── III · the tenders on the radar, and what comes back ────────────────
#    The record on the left, the open tender in the middle with its clock,
#    and on the right what the free score sends back, scored against that
#    tender: one page, redacted, labelled as an example. Under them the
#    page's one ask again. The sign-up for the next tender and the second
#    free step, the bid review, are gone: one free step, one deliverable.
OPEN = '''<section class="open lx-open on-ink" id="open" data-tone="dark" aria-labelledby="openH2">
  <div class="wrap">
    <div class="lx-head">
      <p class="eyebrow lx-eb rv"><span class="lx-dot" aria-hidden="true"></span><span data-t="lab.openEyebrow">Open now</span></p>
      <h2 class="rv" id="openH2" data-t="lab.openH2">Tenders on our radar today.</h2>
    </div>
    <div class="lx-cards">
      <article class="lx-card lx-side lx-shut rv" id="openPast"></article>

      <article class="tender lx-card lx-main rv">
        <p class="lx-tag"><span class="lx-dot" aria-hidden="true"></span><span data-t="lab.tag">Open tender</span></p>
        <p class="tt" data-t="open.title">Waste bins, four-year framework</p>
        <p class="quote">
          <b data-t="open.official">Named in the competition documents as</b>
          <span lang="nn">Rammeavtale for fire år på kjøp av avfallsdunkar</span>
        </p>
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

      <!-- what the free score sends back: one page, redacted, an example -->
      <article class="lx-card lx-side lx-spec rv" aria-labelledby="specT">
        <div class="lx-page" aria-hidden="true">
          <p class="pg-k"><span>Document review</span><span>1 / 2</span></p>
          <i class="pg-r w9"></i><i class="pg-r w6"></i>
          <div class="pg-n"><span><i class="pg-r"></i>Answered</span><span><i class="pg-r"></i>Partial</span><span><i class="pg-r"></i>Absent</span></div>
          <p class="pg-f">Finding 01</p><i class="pg-r w8 m"></i><i class="pg-r w5 s"></i>
          <p class="pg-f">Finding 02</p><i class="pg-r w7 m"></i><i class="pg-r w6 s"></i>
          <p class="pg-x">Example · redacted</p>
        </div>
        <div class="lx-in">
          <p class="lx-tag" data-t="lab.specTag">What comes back</p>
          <p class="tt" id="specT" data-t="lab.specH">One of your documents, scored against this tender.</p>
        </div>
      </article>
    </div>
    <div class="lx-cta rv">
      <button class="act act-grad" data-cta="url" data-t="cta">Free score</button>
      <p data-t="lab.ctaNote">No call. No file to send.</p>
    </div>
  </div>
</section>
'''
between('<section class="open" id="open" data-tone="light">', '\n<!-- ACT III-b', OPEN)
# the weights fold goes, and everything that writes to it is guarded below
between('<!-- ACT III-b', '<!-- ACT V ─', '')

# ── IV · the tiers: the owner's heading, three tiers and nothing under them
#    The level columns of 15 November, as the sketch drew them: the stepped
#    ladder and its credit arrows of the assessment are gone.
sub('<p class="eyebrow rv" data-t="ladder.eyebrow">What it costs</p>',
    '<p class="eyebrow lx-eb rv" data-t="ladder.eyebrow">Tiers</p>')
cut(r'^    <p class="lede rv" data-t="ladder.lede">.*\n')
sub('''    <div class="cmp">
      <div class="freeline rv">
        <p data-t="ladder.free">The first step is free, and it is the one the whole page is asking for.</p>
        <button class="act act-grad" data-cta data-t="cta">Get your page scored</button>
      </div>
    </div>
''', '')

# ── V · the close: the sun again, now a small star; the ask; three questions
sub('<section class="close" id="start" data-tone="light">',
    '<section class="close lx-close on-ink" id="start" data-tone="dark" aria-labelledby="closeH2">')
between('  <div class="bed" aria-hidden="true">\n    <img src="/assets/video/ground-paper-2-720.jpg"', '  <div class="wrap">', '')
#   question, answer, and whether the answer is a promise only the owner can make
FAQ = [
    ("What does the free score look at?",
     "One document from your website, a datasheet, a capability statement or a reference sheet, read against the criteria of a live tender. The page comes back with the points it is missing located.", False),
    ("Do I need to send a file?",
     "No. The address of your website and an email to send the score to. If the site carries no document, we write back and ask for one page instead.", True),
    ("What does the next level cost?",
     "Three tiers: €600, €2,400 and €8,000. Each one is credited in full into the one above it, and you pay once you have approved the final files.", False),
]
CLOSE = '''    <div class="lx-mid">
      <div class="lx-head">
        <div class="lx-end" aria-hidden="true">''' + mark_svg("lx-end-m") + '''</div>
        <p class="eyebrow lx-eb rv" data-t="lab.closeEyebrow">It&rsquo;s on</p>
        <h2 class="rv" id="closeH2" data-t="lab.closeH2">Find the next level<br>with zero risk.</h2>
        <div class="rv lx-closeurl">''' + url_form("closeUrl") + '''</div>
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
  "lab.r0": "Score", "lab.rWork": "How", "lab.rOpen": "Tenders", "lab.rTiers": "Tiers", "lab.rStart": "Start",
  "cta": "Free score",
  "lab.heroEyebrow": "Public tenders",
  "lab.h1": "Documents<br>that score.",
  "lab.heroSub": "Competence shows in your signature documents.<br>We score one of yours against a live tender, free.",
  "lab.urlCap": "Free score",
  "lab.workEyebrow": "How does it work",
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
  "lab.tag": "Open tender",
  "lab.specTag": "What comes back",
  "lab.specH": "One of your documents, scored against this tender.",
  "lab.ctaNote": "No call. No file to send.",
  "ladder.eyebrow": "Tiers",
  "ladder.h2": "Our systems at<br>different levels.",
  "lab.closeEyebrow": "It’s on",
  "lab.closeH2": "Find the next level<br>with zero risk.",
''' + FAQ_JS + r'''
  "lab.aTitle": "Free score",
  "lab.aIntro": "Send the address of your website. We take one document from it, score it against a live tender and send the page back to your email.",
  "lab.aUrl": "Your website",
  "lab.aUrlHint": "The address people find you at.",
  "lab.aEmailHint": "Where the score goes back to. Nothing else is sent there.",
  "lab.errUrl": "Add the address of your website.",
  "lab.errEmail": "An email address is needed, or there is nowhere to send the score.",
  "lab.aDone": "The score comes back to the address you gave. No charge and no call."
};
'''
sub("\nconst $  = s => document.querySelector(s);", LAB_JS + "\nconst $  = s => document.querySelector(s);")

# setLang reads LAB before anything else
sub('''  if (typeof tick === "function") tick();
  if (remember)''', '''  if (typeof tick === "function") tick();
  dispatchEvent(new Event("lx-layout"));
  if (remember)''')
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
      fd.append("url", u); fd.append("kind", "document score");
    } else { fd.append("file", fl.files[0]); fd.append("kind", "bid review"); }''')
sub('''<p class="intro">${esc(t.doneBody)}</p>''', '''<p class="intro">${esc(MODE === "url" ? LAB["lab.aDone"] : t.doneBody)}</p>''')

# ── styles, appended last so they win at equal specificity ─────────────
ANIM_JS = r'''
/* ══ LAB · the logo in thin lines ══════════════════════════════════════
   The sun and the close's star are drawn as hairlines. A non-scaling stroke
   would keep them thin, but Chromium then lays dashes out in screen pixels,
   which breaks the drawing-on and the light. So each drawing carries --k,
   the file's units per pixel, and the stylesheet sets widths as pixels
   times --k. Without script --k keeps the stylesheet's default. */
(function hairline(){
  const svgs = [...document.querySelectorAll("svg[data-k]")];
  if (!svgs.length) return;
  const set = () => svgs.forEach(s => {
    const w = s.clientWidth || s.getBoundingClientRect().width;
    if (w > 0) s.style.setProperty("--k", (s.viewBox.baseVal.width / w).toFixed(3));
  });
  set(); addEventListener("resize", set, { passive: true }); addEventListener("load", set);
  if ("ResizeObserver" in window) { const ro = new ResizeObserver(set); svgs.forEach(s => ro.observe(s)); }
})();
/* A light travels the sun's lines in order, at one speed: up the stem and
   out along the base, then out along the seven ribs, then from the top of
   the crown to its ends. Each part's timing comes from its own length,
   written into the markup by the build, so the hand-offs meet. */
(function sunLight(){
  if (reduce || !Element.prototype.animate) return;
  const CYC = 6800, V = ''' + str(LIGHT_V) + r''' / 1000;
  document.querySelectorAll(".lx-sun-svg .sl path").forEach(p => {
    const L = +p.dataset.l, s = +p.dataset.s * 1000, e = s + L / V;
    const D = Math.min(150, L * .4), f = Math.min(90, (e - s) * .18), o = x => Math.min(.999, x / CYC);
    p.style.strokeDasharray = D + " " + (L + D);
    p.animate([
      { offset: 0, strokeDashoffset: D, opacity: 0 }, { offset: o(s), strokeDashoffset: D, opacity: 0 },
      { offset: o(s + f), opacity: 1 }, { offset: o(e - f), opacity: 1 },
      { offset: o(e), strokeDashoffset: -L, opacity: 0 }, { offset: 1, strokeDashoffset: -L, opacity: 0 }
    ], { duration: CYC, delay: 2700, iterations: Infinity });
  });
})();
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
/* ══ LAB · the trip, from the sun to the smaller stars (3 December) ═════
   One canvas, fixed behind every fold, so the page is one sky. Three
   depths of stars move at their own speeds as the page scrolls, the near
   ones fastest, and some twinkle; two glitter bands lie across the second
   and fourth folds; near the sun the stars are faint, and they come up as
   the reader leaves it. A line leaves the sun's tip, runs down into the
   second fold and joins its clarity line above the purpose, with light
   running down it; past the documents it follows the orbit out of the
   fold. The tenders carry three stars on their cards and the tiers three
   under their columns, each with its own pulse: the past tender, the open
   one and what comes back; the credit walking up. The sun recedes as the
   page leaves it. Under reduced motion the stars hold still and nothing
   travels; the lines are drawn and stay. */
(function trip(){
  const cv = $("#sky"), cl = $("#skyl");
  if (!cv || !cl || !cv.getContext) return;
  /* two canvases: the stars on one, and on the other every line and
     constellation, which fades out under the fixed bar so no line ever
     runs behind the chrome. The helpers draw on whichever ctx holds */
  const cs = cv.getContext("2d"), cx2 = cl.getContext("2d");
  let ctx = cs;
  const sun = $(".lx-sun"), tipEl = $(".lx-tip");
  const hash = (i, s) => { const v = Math.sin(i * 12.9898 + s * 78.233) * 43758.5453; return v - Math.floor(v); };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const mod = (a, n) => ((a % n) + n) % n;
  let W = 0, H = 0, DPR = 1, stars = [], bands = [], geo = null, raf = 0;
  let mx = 0, my = 0, px = 0, py = 0;
  const t0 = performance.now(), fed = new Map();
  function sprite(r, stops){
    const c = document.createElement("canvas"); c.width = c.height = r * 2;
    const g = c.getContext("2d"), gr = g.createRadialGradient(r, r, 0, r, r, r);
    stops.forEach(([o, col]) => gr.addColorStop(o, col)); g.fillStyle = gr; g.fillRect(0, 0, r * 2, r * 2); return c;
  }
  const GLOW = sprite(64, [[0, "rgba(255,240,214,1)"], [.16, "rgba(243,210,158,.55)"], [.45, "rgba(189,144,89,.14)"], [1, "rgba(189,144,89,0)"]]);

  function build(){
    DPR = Math.min(devicePixelRatio || 1, 1.5); W = innerWidth; H = innerHeight;
    cv.width = cl.width = Math.round(W * DPR); cv.height = cl.height = Math.round(H * DPR);
    const A = W * H; stars = [];
    [{ n: A / 6500, k: .05, r: [.3, .85], a: [.16, .55], tw: .45 },
     { n: A / 19000, k: .16, r: [.55, 1.25], a: [.22, .66], tw: .3 },
     { n: A / 60000, k: .38, r: [.9, 1.7], a: [.3, .8], tw: .2, g: 1 }].forEach((L, li) => {
      for (let i = 0; i < L.n; i++) {
        const h = j => hash(i, li * 9 + j);
        stars.push({ x: h(1) * W, y: h(2), r: L.r[0] + (L.r[1] - L.r[0]) * h(3) ** 2, a: L.a[0] + (L.a[1] - L.a[0]) * h(4),
          k: L.k, tw: h(5) < L.tw, ph: h(6) * 6.283, sp: .5 + h(7) * 1.3, warm: h(8) < .6, g: !!L.g && h(9) < .5 });
      }
    });
    bands = [];
    [[1.55, -9, 0], [3.6, 7, 1]].forEach(([f, ang, s]) => {
      const pts = [];
      for (let i = 0; i < 300; i++) {
        const h = j => hash(i, 40 + s * 9 + j), u = h(1), e = Math.min(u, 1 - u) * 2;
        pts.push({ u, o: (h(2) + h(3) - 1) * 44 * (.4 + .6 * e), r: .3 + .9 * h(4) ** 2,
          a: (.12 + .6 * e) * (.45 + .55 * h(5)), tw: h(6) < .3, ph: h(7) * 6.283 });
      }
      bands.push({ f, tan: Math.tan(ang * Math.PI / 180), pts });
    });
  }
  /* where things are on the page, in page coordinates. Offsets, not
     rects, for the boxes, because a block still waiting to be revealed is
     moved by its transform and its offsets are not */
  const box = el => { let x = 0, y = 0, e = el; while (e) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; }
    return { x, y, w: el.offsetWidth, h: el.offsetHeight }; };
  function withLen(p){
    let s = 0, y0 = Infinity, y1 = -Infinity;
    p.forEach((q, i) => { if (i) s += Math.hypot(q.x - p[i - 1].x, q.y - p[i - 1].y); q.s = s; y0 = Math.min(y0, q.y); y1 = Math.max(y1, q.y); });
    p.len = s; p.y0 = y0; p.y1 = y1; return p;
  }
  function bows(S, lift){
    const p = [];
    for (let i = 0; i < S.length - 1; i++) {
      const a = S[i], b = S[i + 1], c = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 + lift };
      for (let k = i ? 1 : 0; k <= 24; k++) { const u = k / 24, v = 1 - u;
        p.push({ x: v * v * a.x + 2 * v * u * c.x + u * u * b.x, y: v * v * a.y + 2 * v * u * c.y + u * u * b.y }); }
    }
    withLen(p);
    S.forEach(st => { let best = 0, d = Infinity; p.forEach(q => { const e = Math.hypot(q.x - st.x, q.y - st.y); if (e < d) { d = e; best = q.s; } }); st.s = best; });
    return p;
  }
  function measure(){
    geo = { cons: [] };
    if (W < 900) return;
    const svg = $(".dia-f");
    if (svg && svg.getScreenCTM && svg.dataset.orb && getComputedStyle(svg).display !== "none") {
      const m = svg.getScreenCTM();
      const [ocx, ocy, orr] = svg.dataset.orb.split(",").map(Number), [y0, y1] = svg.dataset.oy.split(",").map(Number);
      const at = f => { const x = ocx - orr * Math.cos(f), y = ocy + orr * Math.sin(f);
        return { x: m.a * x + m.c * y + m.e + scrollX, y: m.b * x + m.d * y + m.f + scrollY }; };
      const phi = y => Math.asin(clamp((y - ocy) / orr, -1, 1));
      const arc = (a, b, n) => { const o = []; for (let i = 0; i <= n; i++) o.push(at(a + (b - a) * i / n)); return o; };
      const fJ = phi(y0 - 92), fP = phi(y0), fD = phi(y1);
      const tx = Math.sin(fJ), ty = Math.cos(fJ), dx = m.a * tx + m.c * ty, dy = m.b * tx + m.d * ty, dl = Math.hypot(dx, dy);
      geo.join = { arc: arc(fJ, fP, 36), t: { x: dx / dl, y: dy / dl } };
      const w = $("#work"); geo.top = w ? box(w).y : 0;
      const tail = arc(fD, Math.PI / 2, 36), end = tail[tail.length - 1];
      for (let i = 1; i <= 14; i++) tail.push({ x: end.x + i * 20, y: end.y - i * i * .35 });
      geo.tail = withLen(tail);
      geo.planet = svg.querySelector('[data-pl="1"]');
    }
    if (W < 980) return;
    const cards = [$("#openPast"), $(".lx-main"), $(".lx-spec")];
    if (cards.every(Boolean)) {
      const S = cards.map((c, i) => { const b = box(c); return { x: b.x + b.w / 2, y: b.y, r: [1.5, 2.6, 2.1][i], i, f: 0 }; });
      geo.cons.push({ kind: "tender", S, P: bows(S, -16), per: 4.6, v: 330 });
    }
    const rungs = $$("#rungs .rung");
    if (rungs.length === 3) {
      const bs = rungs.map(box), bot = Math.max(...bs.map(b => b.y + b.h)) + clamp(H * .05, 26, 48);
      const S = rungs.map((r, i) => { const st = r.querySelector(".step"), b = st ? box(st) : bs[i];
        return { x: b.x + 3, y: bot, r: [1.4, 2.3, 3.3][i], i, f: 0 }; });
      geo.cons.push({ kind: "tiers", S, P: bows(S, 0), per: 5.2, v: 300 });
    }
  }
  function at(P, s){
    let lo = 0, hi = P.length - 1;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (P[m].s < s) lo = m; else hi = m; }
    const a = P[lo], b = P[hi], u = b.s > a.s ? (s - a.s) / (b.s - a.s) : 0;
    return { x: a.x + (b.x - a.x) * u, y: a.y + (b.y - a.y) * u };
  }
  function trace(P, Y, s0, s1){
    ctx.beginPath(); let on = false;
    for (const q of P) { if (q.s < s0 || q.s > s1) continue;
      if (on) ctx.lineTo(q.x, q.y - Y); else { ctx.moveTo(q.x, q.y - Y); on = true; } }
  }
  function glow(x, y, r, a){ ctx.globalAlpha = a; ctx.drawImage(GLOW, x - r, y - r, r * 2, r * 2); ctx.globalAlpha = 1; }
  function pulse(P, s, Y, trail, a){
    const p = at(P, s);
    ctx.globalCompositeOperation = "lighter";
    glow(p.x, p.y - Y, 15, .55 * a);
    trace(P, Y, Math.max(0, s - trail), s);
    ctx.setLineDash([]); ctx.lineWidth = 1.6; ctx.strokeStyle = `rgba(243,210,158,${.55 * a})`; ctx.stroke();
    ctx.globalCompositeOperation = "source-over";
    ctx.fillStyle = `rgba(255,240,214,${a})`; ctx.beginPath(); ctx.arc(p.x, p.y - Y, 2.1, 0, 6.283); ctx.fill();
  }
  function line(P, Y, t, fade){
    ctx.lineCap = "round";
    if (fade) {
      for (let i = 1; i < P.length; i++) { const a = 1 - P[i].s / P.len;
        ctx.beginPath(); ctx.moveTo(P[i - 1].x, P[i - 1].y - Y); ctx.lineTo(P[i].x, P[i].y - Y);
        ctx.setLineDash([]); ctx.lineWidth = 1; ctx.strokeStyle = `rgba(189,144,89,${.3 * a})`; ctx.stroke(); }
    } else { trace(P, Y, 0, P.len); ctx.setLineDash([]); ctx.lineWidth = 1; ctx.strokeStyle = "rgba(189,144,89,.3)"; ctx.stroke(); }
    trace(P, Y, 0, fade ? P.len * .7 : P.len);
    ctx.setLineDash([0, 6.5]); ctx.lineDashOffset = -t * 16; ctx.lineWidth = 1.9;
    ctx.strokeStyle = "rgba(222,178,118,.5)"; ctx.stroke(); ctx.setLineDash([]); ctx.lineDashOffset = 0;
  }
  function thread(tip, t, Y, moving){
    /* down from the tip, left along the seam between the hero and fold
       two, then down into the orbit from above it, left of fold two's
       centred heading, so the line never crosses a word. Two curves that
       meet level at W, the second arriving along the orbit's own tangent */
    const J = geo.join.arc[0], g = geo.join.t, top = geo.top;
    const W = { x: J.x + .62 * (J.y - top), y: top + 6 };
    const cub = (a, b, c, e, n, o) => { for (let i = o.length ? 1 : 0; i <= n; i++) { const u = i / n, v = 1 - u;
      o.push({ x: v*v*v*a.x + 3*v*v*u*b.x + 3*v*u*u*c.x + u*u*u*e.x, y: v*v*v*a.y + 3*v*v*u*b.y + 3*v*u*u*c.y + u*u*u*e.y }); } return o; };
    const k = .4 * (J.y - W.y), p = [];
    cub(tip, { x: tip.x, y: Math.min(W.y - 2, Math.max(tip.y + 20, top - H * .05)) }, { x: W.x + .45 * (tip.x - W.x), y: W.y - 3 }, W, 48, p);
    cub(W, { x: W.x - .32 * (W.x - J.x), y: W.y + 1 }, { x: J.x - g.x * k, y: J.y - g.y * k }, J, 32, p);
    const P = withLen(p.concat(geo.join.arc.slice(1)));
    if (P.y1 < Y - 40 || P.y0 > Y + H + 40) return;
    line(P, Y, t, false);
    // the light leaving the sun is strongest at its tip
    ctx.globalCompositeOperation = "lighter"; trace(P, Y, 0, 150);
    ctx.lineWidth = 3; ctx.strokeStyle = "rgba(240,200,140,.14)"; ctx.stroke(); ctx.globalCompositeOperation = "source-over";
    if (!moving) return;
    const v = 250, gap = 2.3, n = Math.ceil(P.len / v / gap) + 1, k0 = Math.floor(t / gap);
    for (let k = k0; k > k0 - n; k--) { const s = (t - k * gap) * v;
      if (s < 0 || s > P.len) { if (s > P.len && s < P.len + v / 30 && geo.planet && !fed.has(k)) {
          fed.set(k, 1); geo.planet.classList.add("fed"); setTimeout(() => geo.planet && geo.planet.classList.remove("fed"), 900);
          if (fed.size > 20) fed.delete(fed.keys().next().value); }
        continue; }
      pulse(P, s, Y, 80, Math.min(1, s / 60, (P.len - s) / 40 + .2)); }
  }
  function tail(t, Y, moving){
    const P = geo.tail; if (P.y1 < Y - 40 || P.y0 > Y + H + 40) return;
    line(P, Y, t, true);
    if (!moving) return;
    const v = 200, gap = 2.3, n = Math.ceil(P.len / v / gap) + 1, k0 = Math.floor(t / gap);
    for (let k = k0; k > k0 - n; k--) { const s = (t - k * gap) * v; if (s < 0 || s > P.len) continue;
      pulse(P, s, Y, 60, (1 - s / P.len) * Math.min(1, s / 40)); }
  }
  function cons(c, t, Y, moving){
    const P = c.P; if (P.y1 < Y - 80 || P.y0 > Y + H + 80) return;
    trace(P, Y, 0, P.len); ctx.lineCap = "round";
    ctx.setLineDash([]); ctx.lineWidth = 1; ctx.strokeStyle = "rgba(189,144,89,.2)"; ctx.stroke();
    ctx.setLineDash([0, 5.5]); ctx.lineDashOffset = -t * 10; ctx.lineWidth = 1.7; ctx.strokeStyle = "rgba(222,178,118,.48)"; ctx.stroke();
    ctx.setLineDash([]); ctx.lineDashOffset = 0;
    const travel = P.len / c.v, u = moving ? mod(t, c.per) : -1, s = u * c.v;
    for (const st of c.S) {
      if (moving && u <= travel && Math.abs(s - st.s) < c.v / 40) st.f = 1;
      st.f = moving ? st.f * .955 : 0;
      const y = st.y - Y, dim = c.kind === "tender" && st.i === 0 ? .55 : 1;
      const tw = moving ? .82 + .18 * Math.sin(t * 1.7 + st.i * 2.1) : 1;
      ctx.globalCompositeOperation = "lighter";
      glow(st.x, y, st.r * 9 + st.f * 10, (.5 + .45 * st.f) * dim * tw);
      if (c.kind === "tender" && st.i === 1 && moving) for (let j = 0; j < 2; j++) {
        const w = mod(t / 2.6 + j * .5, 1); ctx.beginPath(); ctx.arc(st.x, y, st.r + 5 + w * 30, 0, 6.283);
        ctx.lineWidth = 1; ctx.strokeStyle = `rgba(240,204,146,${.5 * (1 - w)})`; ctx.stroke(); }
      ctx.globalCompositeOperation = "source-over";
      ctx.fillStyle = c.kind === "tender" && st.i === 0 ? "rgba(214,178,128,.7)" : "#F6DDB0";
      ctx.beginPath(); ctx.arc(st.x, y, st.r, 0, 6.283); ctx.fill();
      ctx.beginPath(); ctx.arc(st.x, y, st.r + 4.5, 0, 6.283); ctx.lineWidth = 1;
      ctx.strokeStyle = `rgba(189,144,89,${.45 * dim})`; ctx.stroke();
    }
    if (moving && u <= travel) pulse(P, s, Y, 60, Math.min(1, s / 30, (P.len - s) / 30 + .3));
  }
  function draw(now, moving){
    const t = moving ? (now - t0) / 1000 : 0, Y = scrollY;
    px += (mx - px) * .05; py += (my - py) * .05;
    if (sun && moving) { const p = clamp(Y / H, 0, 1.4);
      sun.style.transform = `translate3d(0,${(p * H * .3).toFixed(1)}px,0) scale(${(1 - p * .2).toFixed(4)})`;
      sun.style.opacity = (1 - clamp(p * .55, 0, .8)).toFixed(3); }
    ctx = cs; ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, W, H);
    // the stars: faint near the sun, up to full as the reader leaves it
    const lift = .42 + .58 * clamp(Y / H, 0, 1), TH = H * 1.25;
    for (const s of stars) {
      const k = moving ? s.k : 0;
      const x = s.x - px * k * 30, y = mod(s.y * TH - Y * k - py * k * 18, TH) - (TH - H) / 2;
      if (y < -4 || y > H + 4) continue;
      let a = s.a * lift; if (s.tw && moving) a *= .55 + .45 * Math.sin(t * s.sp + s.ph);
      if (s.g) { ctx.globalCompositeOperation = "lighter"; glow(x, y, s.r * 7, a * .5); ctx.globalCompositeOperation = "source-over"; }
      ctx.fillStyle = s.warm ? `rgba(226,184,124,${a.toFixed(3)})` : `rgba(239,236,231,${(a * .85).toFixed(3)})`;
      if (s.r < .9) ctx.fillRect(x - s.r, y - s.r, s.r * 2, s.r * 2);
      else { ctx.beginPath(); ctx.arc(x, y, s.r, 0, 6.283); ctx.fill(); }
    }
    // the glitter bands, half way between the stars and the page
    for (const b of bands) {
      const yc = H / 2 + (b.f * H - (Y + H / 2)) * (moving ? .5 : 1) - py * 9;
      if (yc < -H * .4 || yc > H * 1.4) continue;
      for (const q of b.pts) {
        const x = -.1 * W + q.u * 1.2 * W - px * 14, y = yc + (x - W / 2) * b.tan + q.o;
        if (y < -2 || y > H + 2) continue;
        let a = q.a; if (q.tw && moving) a *= .4 + .6 * Math.sin(t * 1.3 + q.ph);
        ctx.fillStyle = `rgba(217,168,102,${a.toFixed(3)})`; ctx.fillRect(x - q.r, y - q.r, q.r * 2, q.r * 2);
      }
    }
    ctx = cx2; ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, W, H);
    if (geo) {
      if (geo.join && tipEl) { const r = tipEl.getBoundingClientRect();
        thread({ x: r.left + r.width / 2 + scrollX, y: r.top + r.height / 2 + Y }, t, Y, moving); }
      if (geo.tail) tail(t, Y, moving);
      geo.cons.forEach(c => cons(c, t, Y, moving));
    }
  }
  function loop(now){ draw(now, true); raf = requestAnimationFrame(loop); }
  let queued = 0;
  const remeasure = () => { if (queued) return; queued = requestAnimationFrame(() => { queued = 0; measure(); if (reduce) draw(0, false); }); };
  build(); measure();
  addEventListener("resize", () => { build(); remeasure(); }, { passive: true });
  addEventListener("load", remeasure); addEventListener("lx-layout", remeasure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(remeasure);
  if ("ResizeObserver" in window) new ResizeObserver(remeasure).observe(document.querySelector("main"));
  if (reduce) {
    draw(0, false);
    addEventListener("scroll", () => requestAnimationFrame(() => draw(0, false)), { passive: true });
  } else {
    if (matchMedia("(pointer: fine)").matches) addEventListener("pointermove", e => {
      mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }, { passive: true });
    raf = requestAnimationFrame(loop);
  }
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
