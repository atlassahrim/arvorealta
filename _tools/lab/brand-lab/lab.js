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
  sub:"Beauty is never decoration. It is what appears when excellence is given disciplined form. We build identity systems above your market’s visual standard, closing the gap between your actual calibre and first-impression trust.",
  hqL:"Work email or company URL",
  hqB:"Request a 48h Visual Audit &rarr;",
  micro:"Written&nbsp;diagnostic&nbsp;in&nbsp;48&nbsp;hours&nbsp;&middot; No&nbsp;pitch&nbsp;deck&nbsp;&middot; NDA-ready",
  t1f:"15+ years", t1l:"Identity systems", t1n:"Check portfolio below",
  t2f:"4 wks", t2l:"Concept to live toolkit", t2n:"Actionable files, not shelf manuals",
  t3f:"100%", t3l:"Native Office &amp; web ready", t3n:"Your team owns every source file",
  e4:"Architecture",
  h4a:"A system your team can <em>actually</em> run.",
  sysSay:"Most brand guidelines die in a PDF folder because they ignore how serious companies operate. We engineer four disciplined layers that hold their authority from a boardroom cover to a technical submission.",
  p1t:"Mark &amp; proportion grid",
  p2t:"Typographic hierarchy",
  p3t:"Controlled colour ratio",
  p4t:"Document &amp; digital kit",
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
  invSay:"The complete identity system, at one fixed fee agreed before the work starts.",
  invCur:"Currency",
  bestL:"Best for",
  k2cr:"Fees already paid for a diagram pack or a document standard are credited in full. Credits never expire.",
  k2:"Core commission", k2n:"Full Identity System", k2term:"4 weeks &middot; fixed deadline",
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

/* the four layers: at rest every picture shows at full strength. A name
   picked, or hovered where there is a pointer, or focused from the
   keyboard, lights its own picture and quietens the other three; picking
   it again lets them all back. A click on a picture picks its layer too. */
(() => {
  const list = document.getElementById("layers"), cells = document.getElementById("cells");
  if (!list || !cells) return;
  const items = [...list.children];
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  let pick = null, hot = null;
  const show = () => {
    const q = hot != null ? hot : pick;
    cells.classList.toggle("iso", q != null);
    for (const li of items) {
      li.classList.toggle("on", li.dataset.q === q);
      li.querySelector("button").setAttribute("aria-pressed", li.dataset.q === pick ? "true" : "false");
    }
    for (const c of cells.children) c.classList.toggle("on", c.dataset.q === q);
  };
  const toggle = q => { pick = pick === q ? null : q; show(); };
  list.addEventListener("click", e => { const b = e.target.closest("button"); if (b) toggle(b.parentElement.dataset.q); });
  cells.addEventListener("click", e => { const c = e.target.closest("[data-q]"); if (c) toggle(c.dataset.q); });
  if (fine) for (const li of items) {
    li.addEventListener("pointerenter", () => { hot = li.dataset.q; show(); });
    li.addEventListener("pointerleave", () => { hot = null; show(); });
  }
  list.addEventListener("focusin", e => {
    const li = e.target.closest("li");
    if (li && e.target.matches(":focus-visible")) { hot = li.dataset.q; show(); }
  });
  list.addEventListener("focusout", () => { if (!list.matches(":hover")) { hot = null; show(); } });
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

/* the gallery: swipe the picture to change it, as well as the row of
   thumbnails under it. A touch or a pen swipes, a mouse drags, a
   trackpad's sideways stroke counts once per stroke, and the arrow keys
   work while the picture has focus. It wraps at both ends. A swipe never
   opens the viewer; a tap on the picture still does. The viewer takes the
   trackpad's stroke too; it already took a touch swipe. */
(() => {
  const stage = document.getElementById("cloud");
  if (!stage || !CELLS.length) return;
  const n = CELLS.length;
  const step = d => {
    const at0 = CELLS.findIndex(c => c.i === litK);
    const c = CELLS[(at0 + d + n) % n];
    const had = stage.contains(document.activeElement);
    lit(c.i);
    const f = cloudCells.find(el => +el.dataset.k === c.i);
    if (had && f) f.focus({ preventScroll:true });
  };
  let x0 = null, y0 = 0, pid = null, moved = false, swiped = false, fr = null;
  const settle = () => { if (fr) { fr.style.transition = ""; fr.style.transform = ""; } stage.classList.remove("swiping"); };
  stage.addEventListener("pointerdown", e => {
    if (e.button !== 0) return;
    x0 = e.clientX; y0 = e.clientY; pid = e.pointerId; moved = false; swiped = false;
    fr = stage.querySelector(".fr.lit");
  });
  stage.addEventListener("pointermove", e => {
    if (x0 === null || e.pointerId !== pid) return;
    const dx = e.clientX - x0, dy = e.clientY - y0;
    if (!moved && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) {
      moved = true; stage.classList.add("swiping");
      try { stage.setPointerCapture(pid); } catch (err) {}
    }
    if (moved && fr && !reduce) { fr.style.transition = "none"; fr.style.transform = "translateX(" + (dx * .25).toFixed(1) + "px)"; }
  });
  stage.addEventListener("pointerup", e => {
    if (x0 === null || e.pointerId !== pid) return;
    const dx = e.clientX - x0, dy = e.clientY - y0; x0 = null;
    settle();
    if (moved) { swiped = true; if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) step(dx < 0 ? 1 : -1); }
  });
  stage.addEventListener("pointercancel", () => { x0 = null; settle(); });
  stage.addEventListener("click", e => { if (swiped) { swiped = false; e.stopPropagation(); e.preventDefault(); } }, true);
  stage.addEventListener("dragstart", e => e.preventDefault());
  stage.addEventListener("keydown", e => {
    if (e.key === "ArrowRight") { e.preventDefault(); step(1); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); step(-1); }
  });
  /* one step per sideways stroke: a trackpad keeps sending events through
     its momentum, so the stroke is spent until the events pause */
  const stroke = go => {
    let acc = 0, last = 0, spent = false;
    return e => {
      if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
      e.preventDefault();
      const t = performance.now();
      if (t - last > 220) { acc = 0; spent = false; }
      last = t;
      if (spent) return;
      acc += e.deltaX;
      if (Math.abs(acc) > 50) { spent = true; go(acc > 0 ? 1 : -1); }
    };
  };
  stage.addEventListener("wheel", stroke(step), { passive:false });
  const vw = document.getElementById("view");
  if (vw) vw.addEventListener("wheel", stroke(d => show(at + d)), { passive:false });
})();
