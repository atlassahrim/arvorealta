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
  <a href="#work"  data-rail><span data-t="lab.rWork">Work</span><i></i></a>
  <a href="#open"  data-rail><span data-t="_r1">Tender</span><i></i></a>
  <a href="#weigh" data-rail><span data-t="_r3">Scored</span><i></i></a>
  <a href="#how"   data-rail><span data-t="lab.rHow">How</span><i></i></a>
  <a href="#price" data-rail><span data-t="_r4">Cost</span><i></i></a>
  <a href="#start" data-rail><span data-t="_r5">Start</span><i></i></a>''')

# ── the hero: the second action goes to the work ───────────────────────
sub('<a class="act act-line" href="#open" data-t="hero.second">See the open tender</a>',
    '<a class="act act-line" href="#work" data-t="hero.second">See the work</a>')

# ── fold II, new: the work, right under the hero ───────────────────────
WORK = '''
<!-- LAB · the work, second, because the page sold documents and showed none -->
<section class="work" id="work" data-tone="dark" aria-labelledby="workH2">
  <div class="wrap">
    <p class="eyebrow rv" data-t="lab.workEyebrow">The work</p>
    <h2 class="rv" id="workH2" data-t="lab.workH2">Read the work before you trust it.</h2>
    <div class="lw-grid">
      <a class="lw-cell lw-doc" href="/annex/sample/" target="_blank" rel="noopener">
        <span class="lw-plate"><img src="/brand/book-arv/img/doc-annex-2-520.webp" width="520" height="735"
          alt="The first sheet of the redacted sample tender annex" loading="lazy"></span>
        <span class="lw-cap"><b data-t="lab.docT">Tender annex</b><span data-t="lab.docP">The redacted sample. The client, the sums and the notice numbers are removed from the file, not covered.</span></span>
      </a>
      <a class="lw-cell lw-mark" href="/brand/">
        <span class="lw-plate">
          <span class="lw-ba"><i data-t="lab.before">Before</i><img src="/assets/img/turva-old-3-700.webp" width="700" height="156" alt="The Turvatikas lockup before" loading="lazy"></span>
          <span class="lw-ba"><i data-t="lab.after">After</i><img src="/assets/img/turva-new-3-700.webp" width="700" height="125" alt="The Turvatikas lockup after" loading="lazy"></span>
        </span>
        <span class="lw-cap"><b>Turvatikas</b><span data-t="lab.markP">Industrial manufacturer. The same ink in both; only the drawing changed.</span></span>
      </a>
      <div class="lw-cell lw-find">
        <p class="lw-lbl" data-t="lab.findL">What a review finds</p>
        <p class="lw-big" data-t="lab.findH">Three manufacturers. Three languages. One mistake.</p>
        <p class="lw-body" data-t="lab.findP">Each document offered a ceiling, “up to”, where the tender asked for a guaranteed minimum, on the criterion worth 30 of the 100 points. None of them could see it: each had only read its own.</p>
      </div>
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
  "lab.rWork": "Work", "lab.rHow": "How",
  "hero.eyebrow": "Tender documents and brand identity",
  "hero.sub": "Arvorealta designs the documents and marks a company is judged by. Public buyers score what you hand in.",
  "hero.second": "See the work",
  "lab.workEyebrow": "The work",
  "lab.workH2": "Read the work before you trust it.",
  "lab.docT": "Tender annex",
  "lab.docP": "The redacted sample. The client, the sums and the notice numbers are removed from the file, not covered.",
  "lab.before": "Before", "lab.after": "After",
  "lab.markP": "Industrial manufacturer. The same ink in both; only the drawing changed.",
  "lab.findL": "What a review finds",
  "lab.findH": "Three manufacturers. Three languages. One mistake.",
  "lab.findP": "Each document offered a ceiling, “up to”, where the tender asked for a guaranteed minimum, on the criterion worth 30 of the 100 points. None of them could see it: each had only read its own.",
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
