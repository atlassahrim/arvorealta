/* ══ LAB: the owner's draft copy of 14 December ═════════════════════════
   In English in all three languages until it is approved, as earlier labs
   did: translating once, after approval, is cheaper than translating
   twice. The alignment fold and the footer keep their three languages.
   Edited from the draft only where this site's rules ask: no dashes,
   British spelling, and nothing that could not be shown to be true. */
const LAB = {
  cta:"Request brand audit",
  r0:"Open", r1:"Alignment", r3:"Architecture", r2:"Standard", r4:"Work", r7:"Investment", r5:"Start",
  kicker:"Brand identity systems",
  h1a:"When your work is ahead<br>of how it is <em>seen</em>.",
  sub:"Beauty is never decoration. It is what appears when excellence is given disciplined form. We build identity systems above your market’s visual standard, closing the gap between your actual calibre and first-impression trust.",
  hqL:"Work email or company URL",
  hqB:"Request a 48h Visual Audit &rarr;",
  micro:"Written diagnostic in 48 hours &middot; No pitch deck &middot; NDA-ready",
  t1f:"70/20/10", t1l:"Fixed colour proportion", t1n:"Built to govern every surface",
  t2f:"4-6 wks", t2l:"Concept to live toolkit", t2n:"Actionable files, not shelf manuals",
  t3f:"100%", t3l:"Native Office &amp; web ready", t3n:"Your team owns every source file",
  e4:"Architecture",
  h4a:"A system your team can <em>actually</em> run.",
  sysSay:"Most brand guidelines die in a PDF folder because they ignore how serious companies operate. We engineer four disciplined layers that hold their authority from a boardroom cover to a technical submission.",
  p1t:"Mark &amp; proportion grid",
  p1b:"A geometric emblem built on strict mathematical proportion so it reads with weight at 12mm on a contract header or across a physical sign.",
  p2t:"Typographic hierarchy",
  p2b:"Three open-licensed typefaces, one for headlines and figures, one for dense reading, one for technical labels, eliminating licensing friction for staff and partners.",
  p3t:"Controlled colour ratio",
  p3b:"A fixed dominant-ground palette engineered for contrast and calm. One dark ground, one light ground, and restrained accents: zero visual noise.",
  p4t:"Document &amp; digital kit",
  p4b:"Locked Word, PowerPoint, and capability templates paired with web tokens so every proposal, report, and email carries the same precision without a designer.",
  e3:"The standard",
  h3a:"Above the ceiling of your <em>sector</em>.",
  dirSay:"In technical, industrial, and advisory markets, competitors default to stock templates and safe clichés. Raising your visual discipline changes who takes your call, and how quickly trust forms.",
  t1t:"Market baseline",
  t1b:"Crowded templates, inconsistent decks, and improvised documents. Buyers assume average delivery before reading line one.",
  t2t:"Category competitive",
  t2b:"Styled agency branding built for ads that breaks the moment internal teams open Word or PowerPoint under a deadline.",
  t3t:"Arvorealta standard",
  t3b:"Quiet, architectural order across identity and working documents. Partners and buyers recognise your calibre before the first meeting.",
  pull:"When the standard is exact, careless work next to it shows immediately. The system raises the bar internally before it ever reaches a client.",
  e5:"Selected work",
  more:"Built for companies that <em>deliver</em>.",
  e7:"Investment",
  invH:"Clear scope. Fixed <em>fee</em>.",
  invSay:"Start with one decisive document to verify our precision, or commission the complete identity system.",
  invCur:"Currency",
  k1:"Track 01 &middot; Entry proof", k1n:"Decision Diagrams", k1term:"48-hour turnaround",
  bestL:"Best for",
  k1best:"Teams with an immediate proposal, report, or tender deadline who want to test our discipline on live work.",
  k1i1:"5 custom brand-matched diagrams engineered to exact A4 footprints",
  k1i2:"Editable native PowerPoint text boxes &amp; linked Excel charts",
  k1i3:"Zero third-party AI uploads, NDA-safe",
  k1i4:"Full fee credited toward an Identity System commissioned within 60 days",
  k1cta:"Test 1 Page Free (24h) &rarr;",
  k2:"Track 02 &middot; Core commission", k2n:"Full Identity System", k2term:"4-6 weeks",
  k2best:"Established companies ready to bring how they are seen in line with the calibre of their work.",
  k2i1:"Primary mark, construction grid &amp; usage proportions",
  k2i2:"Fixed colour ratio &amp; open-licensed typographic architecture",
  k2i3:"Interactive web brand book + downloadable specification kit",
  k2i4:"Locked Word, PowerPoint &amp; capability document templates",
  k2i5:"Complete intellectual property transfer &amp; master source files",
  k2cta:"Request a 48h Visual Audit &rarr;",
  e6:"Start with evidence",
  closeH:"See the gap before you <em>commit</em>.",
  closeB:"Send us your website and one recent client document. Within 48 hours we return a concise, confidential visual audit showing exactly where perception lags behind your standard.",
  cta2:"Request Your 48h Visual Audit &rarr;",
  fE:"Confidential diagnostic &middot; 48h",
  fT:"Request a visual <em>audit</em>.",
  fTrk:"Track", fT1:"Full Identity System", fT2:"Document System", fT3:"24h Free Diagram Test",
  fNm:"Your name", fEm:"Work email", fUrl:"Company website URL",
  fGap:"What gap are you trying to close? (Optional)",
  fNda:"Send a mutual NDA before we share internal documents",
  fS:"Submit Audit Request &rarr;", fSending:"Sending", fC:"Close",
  fErrEm:"That email address does not look right.",
  fErrSend:"That did not send. The address below always works.",
  fDry:"Nothing was sent. The address below always works.",
  fDoneT:"Logged · Response within 48 hours",
  fDoneB:"Your request is in. We will review your current footprint and reply directly by email, with no automated follow-ups.",
  fAlt:"Or write directly to",
  fMailS:"A visual audit",
  fMailB:"Hello Atlas,\n\nI would like a visual audit. Our website is:\n\n\nThe gap we are trying to close:\n\n\nThank you."
};
for (const c of LCODES) Object.assign(LANG[c], LAB);

/* the four layers: one open at a time, and its cell lit. The buttons are
   the control; a click on a cell picks its layer too. */
(() => {
  const list = document.getElementById("layers"), cells = document.getElementById("cells");
  if (!list || !cells) return;
  const items = [...list.children];
  const pick = q => {
    for (const li of items) {
      const on = li.dataset.q === q;
      li.classList.toggle("on", on);
      li.querySelector("button").setAttribute("aria-expanded", on ? "true" : "false");
      li.querySelector("p").hidden = !on;
    }
    for (const c of cells.children) c.classList.toggle("on", c.dataset.q === q);
  };
  list.addEventListener("click", e => { const b = e.target.closest("button"); if (b) pick(b.parentElement.dataset.q); });
  cells.addEventListener("click", e => { const c = e.target.closest("[data-q]"); if (c) pick(c.dataset.q); });
})();

/* the currency: each figure is stated in the markup, never converted here */
(() => {
  const box = document.getElementById("cur");
  if (!box) return;
  box.addEventListener("click", e => {
    const b = e.target.closest("button[data-cur]");
    if (!b) return;
    for (const x of box.children) x.setAttribute("aria-pressed", x === b ? "true" : "false");
    for (const f of document.querySelectorAll(".track .fig")) f.textContent = f.dataset[b.dataset.cur];
  });
})();
