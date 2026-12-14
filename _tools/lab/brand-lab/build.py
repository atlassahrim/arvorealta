"""Write lab/brand/index.html: a copy of brand/index.html carrying the
owner's draft copy of 14 December.

    python3 -I _tools/lab/brand-lab/build.py

Never edit lab/brand/index.html by hand: edit this script, lab.css or
lab.js beside it, and rerun. Every replacement must match exactly once,
so a change to /brand/ that moves one of these strings fails here loudly
instead of shipping a lab that differs somewhere nobody looked. Rerun it
after any change to brand/index.html that the lab should carry.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
s = (ROOT / "brand" / "index.html").read_text(encoding="utf-8")

def once(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f"expected one match, found {n}: {old[:80]!r}")
    s = s.replace(old, new)

def between(start, end, new, keep_end=True):
    global s
    a = s.index(start)
    b = s.index(end, a)
    s = s[:a] + new + (s[b:] if keep_end else s[b + len(end):])

# ── head ────────────────────────────────────────────────────────────────
between("<!-- The title keeps the previous brand page's", '<meta name="theme-color"',
"""<!-- A sandbox: a copy of /brand/ carrying the owner's draft copy of
     14 December. Reachable by link, asking search engines to leave it
     out, and no canonical, so it never bids against the live pages. -->
<title>Lab: brand</title>
<meta name="robots" content="noindex, nofollow">
""")

# ── fonts: the home page's own ──────────────────────────────────────────
# At the owner's word the lab's type follows the home page's rules, so it
# loads the home page's faces the way the home page does: its @font-face
# rules, read from the home page's source, so a change there arrives here
# on the next build. Montserrat reads, EB Garamond displays with Google's
# italic, Geist Mono labels. /brand/'s Geist is not loaded.
HOME = (ROOT / "_lab" / "bid-visuals" / "index.html").read_text(encoding="utf-8")
FACES = re.findall(r"@font-face\{[^}]*\}", HOME.split("</head>")[0])
if len(FACES) < 16 or not any("Montserrat" in f for f in FACES):
    sys.exit("the home page's font declarations were not found")
once('<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/ebgaramond-italic-latin.woff2" crossorigin>',
     '<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/ebgaramond-italic-google-latin.woff2" crossorigin>')
once('<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/geist-latin.woff2" crossorigin>',
     '<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/montserrat-latin.woff2" crossorigin>')
once('<link rel="stylesheet" href="/assets/fonts/ebgaramond.css">\n<link rel="stylesheet" href="/assets/fonts/geist.css">',
     '<style>\n' + "\n".join(FACES) + '\n</style>')

# ── bar and rail ────────────────────────────────────────────────────────
once('<button type="button" class="act" data-cta data-t="cta">Start a project</button>\n</header>',
     '<button type="button" class="act" data-cta data-track="identity" data-t="cta">Request brand audit</button>\n</header>')
between('<nav class="rail" aria-label="Sections">', "</nav>",
"""<nav class="rail" aria-label="Sections">
  <a href="#open" data-rail><span data-t="r0">Open</span><i></i></a>
  <a href="#alignment" data-rail><span data-t="r1">Alignment</span><i></i></a>
  <a href="#system" data-rail><span data-t="r3">Architecture</span><i></i></a>
  <a href="#direction" data-rail><span data-t="r2">Standard</span><i></i></a>
  <a href="#marks" data-rail><span data-t="r4">Work</span><i></i></a>
  <a href="#investment" data-rail><span data-t="r7">Investment</span><i></i></a>
  <a href="#start" data-rail><span data-t="r5">Start</span><i></i></a>
""")

# ── hero ────────────────────────────────────────────────────────────────
# The first figure is the owner's, since 14 December: fifteen years and
# more of identity systems. It was the gallery's own count and earliest
# year, read from /brand/'s GALLERY; git has that version.

# The headline is /brand/'s own, at the owner's word: copied from the source,
# so its three languages and its hand breaks come with it.
H1 = re.search(r'    <h1 class="disp"><span data-t="h1a">.*?</h1>\n', s).group(0)

between('  <div class="inner">\n    <p class="lbl" data-t="kicker">', "</section>",
"""  <div class="inner">
    <p class="lbl" data-t="kicker">Brand identity systems</p>
{{H1}}    <div class="foot">
      <p class="sub" data-t="sub">Beauty is never decoration. It is what appears when excellence is given disciplined form. We build identity systems above your market&rsquo;s visual standard, closing the gap between your actual calibre and first-impression trust.</p>
    </div>
    <form class="hq" id="hq" novalidate>
      <label class="sr-only" for="hqIn" data-t="hqL">Work email or company URL</label>
      <input id="hqIn" name="q" type="text" autocomplete="email" inputmode="email" data-tp="hqL" placeholder="Work email or company URL">
      <button type="submit" data-t="hqB">Request a 48h Visual Audit &rarr;</button>
    </form>
    <p class="micro" data-t="micro">Written&nbsp;diagnostic&nbsp;in&nbsp;48&nbsp;hours&nbsp;&middot; No&nbsp;pitch&nbsp;deck&nbsp;&middot; NDA-ready</p>
  </div>
  <ul class="tele">
    <li><b data-t="t1f">15+ years</b><span data-t="t1l">Identity systems</span><i data-t="t1n">Check portfolio below</i></li>
    <li><b data-t="t2f">4 wks</b><span data-t="t2l">Concept to live toolkit</span><i data-t="t2n">Actionable files, not shelf manuals</i></li>
    <li><b data-t="t3f">100%</b><span data-t="t3l">Native Office &amp; web ready</span><i data-t="t3n">Your team owns every source file</i></li>
  </ul>
""".replace("{{H1}}", H1))

# ── the system, now Architecture: four layers, their pictures beside them ─
between('<section class="spec duo flip" id="system" aria-label="The system">', "</section>",
"""<section class="spec duo flip" id="system" aria-label="Architecture" data-ta="e4">
  <div class="duo-in">
    <div class="duo-text">
      <p class="eyebrow" data-rv data-t="e4">Architecture</p>
      <h2 class="disp" data-rv data-t="h4a">A system your team can <em>actually</em> run.</h2>
      <p class="say" data-rv data-t="sysSay">Most brand guidelines die in a PDF folder because they ignore how serious companies operate. We engineer four disciplined layers that hold their authority from a boardroom cover to a technical submission.</p>
      <ol class="rules lx" id="layers" data-rv>
        <li data-q="0"><button type="button" aria-pressed="false" aria-controls="cells"><b>A</b><i data-t="p1t">Mark &amp; proportion grid</i></button></li>
        <li data-q="1"><button type="button" aria-pressed="false" aria-controls="cells"><b>B</b><i data-t="p2t">Typographic hierarchy</i></button></li>
        <li data-q="2"><button type="button" aria-pressed="false" aria-controls="cells"><b>C</b><i data-t="p3t">Controlled colour ratio</i></button></li>
        <li data-q="3"><button type="button" aria-pressed="false" aria-controls="cells"><b>D</b><i data-t="p4t">Document &amp; digital kit</i></button></li>
      </ol>
    </div>
    <div class="duo-media">
      <!-- four cells, one per layer, in the layers' order, filling the
           fold's media half: the lockup across the top, the three type
           roles and the proportion at ten, twenty, seventy side by side,
           and the mark carried onto a printed card across the foot. -->
      <div class="quad lx" id="cells" data-rv>
        <figure class="q paper" data-q="0">
          <img src="/assets/img/turva-new-3-1400.webp" width="1400" height="250" loading="lazy"
               sizes="(min-width:980px) 34vw, 86vw"
               srcset="/assets/img/turva-new-3-700.webp 700w, /assets/img/turva-new-3-1400.webp 1400w"
               alt="The Turvatikas lockup on its own stock">
        </figure>
        <figure class="q type" data-q="1" aria-hidden="true">
          <span class="ta">Headline</span><span class="tb">Reading text, set for long passages.</span><span class="tc">Label &middot; 01</span>
        </figure>
        <figure class="q band" data-q="2" aria-label="Ten, twenty, seventy">
          <span class="s1"></span><span class="s2"></span><span class="s3"></span>
        </figure>
        <figure class="q" data-q="3">
          <img src="/assets/land/turvatikas-p-1-1400.webp" width="1400" height="788" loading="lazy"
               sizes="(min-width:980px) 40vw, 86vw" alt="The Turvatikas card on bare paper">
        </figure>
      </div>
    </div>
  </div>
""")

# ── the result, now The standard ────────────────────────────────────────
once('<section class="void" id="direction" aria-label="The result">',
     '<section class="void" id="direction" aria-label="The standard" data-ta="e3">')
between('  <p class="lbl" data-rv data-t="e3">The result</p>', "</section>",
"""  <p class="lbl" data-rv data-t="e3">The standard</p>
  <h2 class="disp" data-rv data-t="h3a">Above the ceiling of your <em>sector</em>.</h2>
  <p data-rv data-t="dirSay">In technical, industrial, and advisory markets, competitors default to stock templates and safe clich&eacute;s. Raising your visual discipline changes who takes your call, and how quickly trust forms.</p>
  <ol class="tiers" data-rv>
    <li><b data-t="t1t">Market baseline</b><span data-t="t1b">Crowded templates, inconsistent decks, and improvised documents. Buyers assume average delivery before reading line one.</span></li>
    <li><b data-t="t2t">Category competitive</b><span data-t="t2b">Styled agency branding built for ads that breaks the moment internal teams open Word or PowerPoint under a deadline.</span></li>
    <li class="top"><b data-t="t3t">Arvorealta standard</b><span data-t="t3b">Quiet, architectural order across identity and working documents. Partners and buyers recognise your calibre before the first meeting.</span></li>
  </ol>
  <p class="pull" data-rv data-t="pull">When the standard is exact, careless work next to it shows immediately. The system raises the bar internally before it ever reaches a client.</p>
""")

# ── the gallery, now Selected work, and the new Investment fold after it ─
once('<p class="eyebrow" data-rv data-t="e5">The record</p>\n      <h2 class="disp" data-rv data-t="more">Each one of a kind.</h2>',
     '<p class="eyebrow" data-rv data-t="e5">Selected work</p>\n      <h2 class="disp" data-rv data-t="more">Built for companies that <em>deliver</em>.</h2>')

INVEST = """<!-- LAB ─ INVESTMENT. one fee: the identity system, centred ────────── -->
<section class="inv" id="investment" aria-labelledby="invH">
  <div class="inv-in">
    <header class="inv-head" data-rv>
      <p class="eyebrow" data-t="e7">Investment</p>
      <h2 class="disp" id="invH" data-t="invH">Clear scope. Fixed <em>fee</em>.</h2>
      <p class="say" data-t="invSay">The complete identity system, at one fixed fee agreed before the work starts.</p>
    </header>
    <article class="track lead" data-rv>
      <div class="tk-main">
        <p class="tk" data-t="k2">Core commission</p>
        <h3 data-t="k2n">Full Identity System</h3>
        <p class="price"><span class="fig" data-eur="&euro;8,000" data-chf="CHF&nbsp;7,325">&euro;8,000</span><span class="term" data-t="k2term">4 weeks &middot; fixed deadline</span></p>
        <div class="cur" id="cur" role="group" aria-label="Currency" data-ta="invCur">
          <button type="button" data-cur="eur" aria-pressed="true">EUR (&euro;)</button>
          <button type="button" data-cur="chf" aria-pressed="false">CHF</button>
        </div>
        <p class="credit" data-t="k2cr">Fees already paid for a diagram pack or a document standard are credited in full. Credits never expire.</p>
        <p class="best"><b data-t="bestL">Best for</b> <span data-t="k2best">Established companies ready to bring how they are seen in line with the calibre of their work.</span></p>
        <button type="button" class="act arw" data-cta data-track="identity" data-t="k2cta">Request a 48h Visual Audit &rarr;</button>
      </div>
      <ul class="inc">
        <li data-t="k2i1">Primary mark, construction grid &amp; usage proportions</li>
        <li data-t="k2i2">Fixed colour ratio &amp; open-licensed typographic architecture</li>
        <li data-t="k2i3">Interactive web brand book + downloadable specification kit</li>
        <li data-t="k2i4">Locked Word, PowerPoint &amp; capability document templates</li>
        <li data-t="k2i5">Complete intellectual property transfer &amp; master source files</li>
      </ul>
    </article>
  </div>
</section>

"""
once("<!-- ACT VI ─ CLOSE.", INVEST + "<!-- ACT VI ─ CLOSE.")

# ── close ───────────────────────────────────────────────────────────────
once("""    <p class="lbl" data-rv data-t="e6">Where to start</p>
    <h2 class="disp" data-rv data-t="closeH">Raise the standard.</h2>
    <p class="say" data-rv data-t="closeB">When the mark is exact, sloppy work next to it shows. The mark raises the standard quietly, for everyone.</p>
    <button type="button" class="act" data-rv data-cta data-t="cta">Start a project</button>""",
"""    <p class="lbl" data-rv data-t="e6">Start with evidence</p>
    <h2 class="disp" data-rv data-t="closeH">See the gap before you <em>commit</em>.</h2>
    <p class="say" data-rv data-t="closeB">Send us your website and one recent client document. Within 48 hours we return a concise, confidential visual audit showing exactly where perception lags behind your standard.</p>
    <button type="button" class="act arw" data-rv data-cta data-track="identity" data-t="cta2">Request Your 48h Visual Audit &rarr;</button>""")

# ── the dialog: the audit intake ────────────────────────────────────────
between('<dialog id="dlg" aria-labelledby="dlgT">', "</dialog>",
"""<dialog id="dlg" aria-labelledby="dlgT">
  <form method="dialog" class="sheet" id="sheet" novalidate>
    <div class="top">
      <div class="ttl">
        <p class="eyebrow" data-t="fE">Confidential diagnostic &middot; 48h</p>
        <h2 id="dlgT" data-t="fT">Request a visual <em>audit</em>.</h2>
      </div>
      <button type="button" class="x" id="dlgX" aria-label="Close">&#10005;</button>
    </div>
    <div id="dlgBody">
      <fieldset class="trk">
        <legend class="sr-only" data-t="fTrk">Track</legend>
        <label><input type="radio" name="track" value="identity" checked><span data-t="fT1">Full Identity System</span></label>
        <label><input type="radio" name="track" value="document"><span data-t="fT2">Document System</span></label>
        <label><input type="radio" name="track" value="test"><span data-t="fT3">24h Free Diagram Test</span></label>
      </fieldset>
      <div class="fld">
        <label for="fnm" data-t="fNm">Your name</label>
        <input type="text" id="fnm" name="name" autocomplete="name">
      </div>
      <div class="fld">
        <label for="fem" data-t="fEm">Work email</label>
        <input type="email" id="fem" name="email" autocomplete="email" inputmode="email" required aria-describedby="dlgErr">
      </div>
      <div class="fld">
        <label for="furl" data-t="fUrl">Company website URL</label>
        <input type="text" id="furl" name="url" autocomplete="url" inputmode="url">
      </div>
      <div class="fld">
        <label for="fgap" data-t="fGap">What gap are you trying to close? (Optional)</label>
        <textarea id="fgap" name="gap" rows="3"></textarea>
      </div>
      <label class="nda"><input type="checkbox" id="fnda" name="nda"><span data-t="fNda">Send a mutual NDA before we share internal documents</span></label>
      <p class="err" id="dlgErr" role="alert" hidden></p>
    </div>
    <div class="row" id="dlgActs">
      <button type="button" class="act arw" id="dlgSend" data-t="fS">Submit Audit Request &rarr;</button>
      <button type="button" class="act" id="dlgCancel" data-t="fC">Close</button>
    </div>
    <p class="alt" id="dlgAlt"></p>
  </form>
""")

# ── styles, appended last so they win ───────────────────────────────────
css = pathlib.Path(__file__).with_name("lab.css").read_text(encoding="utf-8")
once("</style>\n</head>", css + "</style>\n</head>")

# ── script: the draft's strings, in English in all three languages ──────
lab = pathlib.Path(__file__).with_name("lab.js").read_text(encoding="utf-8")
once('const LCODES = ["en","nb","fi"];', 'const LCODES = ["en","nb","fi"];\n' + lab)

# placeholders and accessible names, which innerHTML cannot reach
once("""  for (const el of document.querySelectorAll("[data-ta]")) {
    const v = t[el.dataset.ta];
    if (v != null) el.setAttribute("aria-label", v);
  }""", """  for (const el of document.querySelectorAll("[data-ta]")) {
    const v = t[el.dataset.ta];
    if (v != null) el.setAttribute("aria-label", v);
  }
  for (const el of document.querySelectorAll("[data-tp]")) {
    const v = t[el.dataset.tp];
    if (v != null) el.setAttribute("placeholder", v);
  }""")

# the intake: open on a track, carry the hero's field across
once("""function openDlg(){
  if (!dlg.showModal) { location.href = mailto(); return; }
  dlg.showModal();""", """function openDlg(track, carry){
  if (!dlg.showModal) { location.href = mailto(); return; }
  if (track) { const r = sheet.querySelector('input[name="track"][value="' + track + '"]'); if (r) r.checked = true; }
  if (carry) { if (carry.indexOf("@") > -1) $("#fem").value = carry; else $("#furl").value = carry; }
  dlg.showModal();""")
once("""  const em = $("#fem"); if (em) { em.focus({ preventScroll:true }); }
}""", """  const first = [$("#fnm"), $("#fem"), $("#furl")].find(f => f && !f.value) || $("#fem");
  first.focus({ preventScroll:true });
}""")
once("""for (const b of document.querySelectorAll("[data-cta]"))
  b.addEventListener("click", e => { e.preventDefault(); openDlg(); });""",
"""for (const b of document.querySelectorAll("[data-cta]"))
  b.addEventListener("click", e => { e.preventDefault(); openDlg(b.dataset.track); });
$("#hq").addEventListener("submit", e => {
  e.preventDefault();
  openDlg("identity", $("#hqIn").value.trim());
});""")
once("""  const em = $("#fem").value.trim(), ph = $("#fph").value.trim();
  if (!em || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em)) { dlgErr(t.fErrEm); return; }""",
"""  const em = $("#fem").value.trim();
  if (!em || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em)) {
    $("#fem").setAttribute("aria-invalid", "true"); dlgErr(t.fErrEm); $("#fem").focus(); return; }
  $("#fem").removeAttribute("aria-invalid");""")
once("""    fd.append("email", em);
    fd.append("phone", ph);""", """    fd.append("kind", "brand audit");
    fd.append("track", (sheet.querySelector('input[name="track"]:checked') || {}).value || "");
    fd.append("name", $("#fnm").value.trim());
    fd.append("email", em);
    fd.append("url", $("#furl").value.trim());
    fd.append("gap", $("#fgap").value.trim());
    fd.append("nda", $("#fnda").checked ? "yes" : "no");""")
once("""    $("#dlgBody").innerHTML =
      '<p style="font-family:\\'EB Garamond\\',Georgia,serif;font-size:1.5rem;line-height:1.15;margin-bottom:10px">' +
      esc(t.fDoneT) + '</p><p class="intro">' + esc(t.fDoneB) + '</p>';""",
"""    $("#dlgBody").innerHTML =
      '<p class="eyebrow" style="margin-bottom:10px">' + esc(t.fDoneT) + '</p><p class="intro">' + esc(t.fDoneB) + '</p>';""")
once("""    sending = false; btn.disabled = false; btn.textContent = t.fS;""",
     """    sending = false; btn.disabled = false; btn.innerHTML = t.fS;""")

# ── the numbered spine ──────────────────────────────────────────────────
# Every fold's eyebrow carries its number, as every fold's does on the home
# page. The number is an attribute and CSS writes it, because setLang
# rewrites the eyebrow's text and would take a number in the markup with it.
for n, tag in enumerate(('<p class="lbl" data-t="kicker">',
                         '<p class="eyebrow" data-t="e2">',
                         '<p class="eyebrow" data-rv data-t="e4">',
                         '<p class="lbl" data-rv data-t="e3">',
                         '<p class="eyebrow" data-rv data-t="e5">',
                         '<p class="eyebrow" data-t="e7">',
                         '<p class="lbl" data-rv data-t="e6">'), 1):
    once(tag, tag[:-1] + ' data-n="0' + str(n) + '">')

# ── checks ──────────────────────────────────────────────────────────────
# Every class the lab brings must be new to /brand/. `.vh` was the lab's
# visually-hidden helper and /brand/'s viewer header, so the lab hid the
# viewer's title and close button and broke its layout: the fifth time on
# this page a class name has meant two things.
SRC = (ROOT / "brand" / "index.html").read_text(encoding="utf-8")
for name in ("sr-only", "hq", "micro", "tele", "tiers", "pull", "inv", "inv-in", "inv-head",
             "cur", "track", "tk-main", "credit", "trk", "nda", "arw", "lx", "iso", "swiping"):
    if re.search(r"\." + re.escape(name) + r"(?![\w-])", SRC) or re.search(r'class="[^"]*\b' + re.escape(name) + r'\b', SRC):
        sys.exit("the lab's class ." + name + " already means something on /brand/")
for block in re.findall(r"<style>(.*?)</style>", s, re.S):
    rest = re.sub(r"/\*.*?\*/", "", block, flags=re.S)
    if "/*" in rest or "*/" in rest or rest.count("{") != rest.count("}"):
        sys.exit("unbalanced comment or brace in a <style> block")
for c in re.findall(r"<!--(.*?)-->", s, re.S):
    if "--" in c:
        sys.exit("a double hyphen inside an HTML comment: " + c[:60])
visible = re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S)
visible = re.sub(r"<!--.*?-->", "", visible, flags=re.S)
for d in ("—", "–"):
    if d in visible:
        i = visible.index(d)
        sys.exit("a dash in the page's markup: " + visible[max(0, i-60):i+20])
for stray in ("{{", "4-6", "When your work", "9,500", "8,700", "850", "775", "60 days"):
    if stray in visible or stray in lab:
        sys.exit("a figure that should not be on the page: " + stray)
if 'name="robots" content="noindex, nofollow"' not in s or 'rel="canonical"' in s.split("</head>")[0]:
    sys.exit("lab head is wrong")
out = ROOT / "lab" / "brand" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(s, encoding="utf-8")
print("wrote", out.relative_to(ROOT), len(s.encode()), "bytes")
