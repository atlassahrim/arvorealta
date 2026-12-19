// Check a rebuilt sheet the way the owner will look at it: how far down
// the content runs in mm, whether any text touches other text or leaves
// the sheet, the smallest type on it in points, and its word count.
//
//   node check_sheet.js sheet.html
//   node check_sheet.js sheet.html --sheet ".a4" --skip ".zfx,.rail,.foot" \
//        --budget 121.07 --png /tmp/sheet.png
//
// --sheet  the element that is the page (default ".a4"); its width is
//          taken as --width-mm (default 210), so mm are true at any scale
// --skip   elements that are not content: the freed-space lines, a
//          margin rail, the running foot. They are left out of every count
// --budget the mm from the sheet's top by which the content must end
// --png    a screenshot of the sheet, at deviceScaleFactor 2
//
// Words are runs of letters, numbers left out, the same rule as
// measure_page.py. Exit code 1 when the budget, an overlap or the sheet
// edge fails, so it can gate a build.
const { chromium } = require('playwright');
const path = require('path');

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const file = args.find(a => !a.startsWith('--') && !args[args.indexOf(a) - 1]?.startsWith('--'));
if (!file) { console.error('usage: node check_sheet.js sheet.html [--sheet .a4] [--skip sel] [--budget mm] [--png out]'); process.exit(2); }
const url = /^https?:|^file:/.test(file) ? file : 'file://' + path.resolve(file);

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: 2 });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const r = await p.evaluate(({ sheetSel, skipSel, widthMm }) => {
    const sheet = document.querySelector(sheetSel);
    if (!sheet) return { error: 'no element matches ' + sheetSel };
    const o = sheet.getBoundingClientRect(); const mm = o.width / widthMm;
    const skip = el => !!(skipSel && el.closest(skipSel));
    // Text a screen reader hears and nobody sees (a 1px box with its
    // overflow clipped) is not on the page, so it is left out.
    const unseen = el => {
      for (let e = el; e && e !== sheet.parentElement; e = e.parentElement) {
        const cs = getComputedStyle(e), q = e.getBoundingClientRect();
        if (cs.display === 'none' || cs.visibility === 'hidden') return true;
        if ((q.width <= 2 || q.height <= 2) && (cs.overflow !== 'visible' || cs.clip !== 'auto')) return true;
      }
      return false;
    };
    const R = r => ({ x0: (r.left - o.left) / mm, y0: (r.top - o.top) / mm, x1: (r.right - o.left) / mm, y1: (r.bottom - o.top) / mm });
    const lines = [], shapes = [], sizes = [], text = [];
    const walker = document.createTreeWalker(sheet, NodeFilter.SHOW_TEXT);
    let n, id = 0;
    while ((n = walker.nextNode())) {
      const el = n.parentElement; const t = n.textContent.trim();
      if (!t || skip(el) || unseen(el)) continue;
      text.push(t); id++;
      const rg = document.createRange(); rg.selectNodeContents(n);
      [...rg.getClientRects()].filter(q => q.width > 0.5).forEach(q => lines.push({ id, t: t.slice(0, 30), ...R(q) }));
      const fs = parseFloat(getComputedStyle(el).fontSize);
      let px;
      if (el instanceof SVGElement) { const m = el.getScreenCTM(); px = fs * (m ? Math.hypot(m.a, m.b) : 1); }
      else { px = fs * (o.width / sheet.offsetWidth); }
      sizes.push({ t: t.slice(0, 30), pt: px / mm / 0.352778 });
    }
    sheet.querySelectorAll('svg line, svg path, svg rect, svg circle, svg polyline, svg polygon, svg ellipse, img').forEach(e => {
      if (!skip(e) && !unseen(e) && !e.closest('defs, marker, clipPath, pattern, symbol')) shapes.push(R(e.getBoundingClientRect()));
    });
    const all = lines.concat(shapes).filter(q => q.y1 - q.y0 > 0.05 || q.x1 - q.x0 > 0.05);
    const top = Math.min(...all.map(q => q.y0)), bottom = Math.max(...all.map(q => q.y1));
    const hits = [];
    for (let i = 0; i < lines.length; i++) for (let j = i + 1; j < lines.length; j++) {
      const A = lines[i], B = lines[j]; if (A.id === B.id) continue;
      const ix = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0), iy = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0);
      if (ix > 0.3 && iy > 0.5) hits.push(`"${A.t}" x "${B.t}" (${ix.toFixed(1)} x ${iy.toFixed(1)} mm)`);
    }
    const H = o.height / mm;
    const out = lines.filter(q => q.x0 < -0.1 || q.y0 < -0.1 || q.x1 > widthMm + 0.1 || q.y1 > H + 0.1).map(q => q.t);
    sizes.sort((a, c) => a.pt - c.pt);
    const words = (text.join(' ').match(/\p{L}+(?:['\u2019]\p{L}+)*/gu) || []).length;
    return { top, bottom, height: bottom - top, sheetH: H, hits: hits.slice(0, 20), nHits: hits.length, out: [...new Set(out)].slice(0, 10),
      smallest: sizes.slice(0, 3).map(s => `${s.pt.toFixed(2)} pt "${s.t}"`), words };
  }, { sheetSel: opt('sheet', '.a4'), skipSel: opt('skip', ''), widthMm: parseFloat(opt('width-mm', '210')) });
  if (r.error) { console.error(r.error); await b.close(); process.exit(2); }
  const budget = opt('budget') ? parseFloat(opt('budget')) : null;
  console.log(`content ${r.top.toFixed(2)} to ${r.bottom.toFixed(2)} mm, height ${r.height.toFixed(2)} mm (sheet ${r.sheetH.toFixed(1)} mm)`);
  if (budget !== null) console.log(`budget: end by ${budget} mm -> ${r.bottom <= budget ? 'PASS' : 'FAIL'}, ${(budget - r.bottom).toFixed(2)} mm to spare`);
  console.log(`text overlaps: ${r.nHits}${r.nHits ? '\n  ' + r.hits.join('\n  ') : ''}`);
  console.log(`text past the sheet: ${r.out.length ? r.out.join(' | ') : 'none'}`);
  console.log(`smallest type: ${r.smallest.join('; ')}`);
  console.log(`words (runs of letters): ${r.words}`);
  if (errs.length) console.log('page errors: ' + errs.join(' | '));
  const png = opt('png');
  if (png) { await (await p.$(opt('sheet', '.a4'))).screenshot({ path: png }); console.log('screenshot: ' + png); }
  await b.close();
  process.exit((budget !== null && r.bottom > budget) || r.nHits || r.out.length || errs.length ? 1 : 0);
})();
