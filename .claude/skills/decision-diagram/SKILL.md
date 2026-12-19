---
name: decision-diagram
description: Rebuild one dense page (an application guide, a datasheet, a tender annex, a report page) as a diagram sheet that says the same thing in less space, or more beautifully, or more clearly, at a trade-off the owner sets on a goal dial; measure it against the original; say only what was measured; and, if asked, show the pair as a before and after proof on the site. Use this whenever the owner sends a PDF or a page and asks to rebuild, redesign, condense, compress, "turn into a diagram" or "an infographic", "make it clearer", "save space", "before and after", a proof fold, a test page, or anything for offer 01 (Decision Diagrams, the 48-hour pack, the free test page), even if he never says "diagram".
---

# Decision diagram

One dense page goes in. One sheet comes out, built from native objects
(HTML and SVG, PowerPoint shapes, Word tables), measured against the page
it replaces. If the owner wants it, the pair then goes on the site as
proof.

This skill is the whole job. `_prompts/decision-diagram.md` is the
planning half of it: read the page, name its job, choose the form, write
the plan, check the plan, build. Read that file at step 2. This file adds
what the prompt does not cover. That is the goal dial, the measured budget
and the build rules the owner's corrections taught. It is also what the
sheet may claim, and how the proof is published.

It comes from one run, 18 and 19 December 2026, on a page of a
compressor maker's published application guide. That run's goal was
space before looks. The point of the dial is that the next run can choose
otherwise.

## 0. Two rules before the page is opened

- **No client file goes into a third-party AI tool.** That is the home
  page's promise. A page from a client's old bid is still the client's
  content. Use the prompt's three ways round it: a local model, a page
  stripped of names, or the steps done by hand. A page the maker has
  published itself, as in the first run, is public material.
- **This repository is public.** Nothing that names a maker, a client or
  a prospect is committed here. That includes the file names and comments
  in generator scripts. Build in the scratchpad. Anything worth keeping
  that names them goes to `Professional/arvorealta/`. Before every commit,
  grep the diff for the maker's name and its document, model and
  controller numbers. In the first run that grep found zero, every time,
  because it was run every time.

## 1. Set the dial first

Ask the owner which goal wins, unless the request already says. The first
run used three passes on a full A4 beside a full A4 before the owner said
the saving "is not being portrayed". A goal named at the start would have
saved them. The dial also decides what the proof may claim, so it cannot
be left until the end.

| goal | height against the original's text | type | air | the sheet may claim |
|---|---|---|---|---|
| **space** | 40 to 50 per cent | body at the original's x-height, not above it | only where it separates two groups | the saving, measured: `−55%` |
| **balanced** | 55 to 70 per cent | body one step above the original | between groups and around the main drawing | a smaller saving, measured |
| **looks** | 70 to 100 per cent | generous; one figure set large | room for one focal point and a margin that is felt | no space claim; words and reading order only |
| **clarity** | not fixed: the result | whatever reads at arm's length | as the drawing needs | the measured height and words, whatever they are |

The dial is a number as well as a word. `space at 45` was the first
run's setting. It went to 40 first, and then to 45 when the owner asked
for an axis and a key that 40 had no room for. Any setting works,
provided it is stated before building and stated again with the result.

**In a fixed slot the dial moves density, not height.** A 170 × 90 mm box
in a bid is the budget already. There, `space` means every rule of the
source in the box at the tender's type floor. `looks` means fewer
elements, larger, with the rest moved to the text around it, and that
list of what moved is given to the owner.

Name the other inputs at the same time, with these defaults:

- **Subject.** Quantities, which take the FT chooser, or structure (a
  process, a timeline, a hierarchy), which takes the prompt's structure
  chooser. The first run was a process with timings, so a timeline.
- **Size and format.** An A4 sheet for a proof, a slot in a bid, a
  1920 × 1080 slide, a figure on a web page. HTML, PPTX or DOCX.
- **Reader.** An evaluator scoring a bid, an engineer installing a
  product, a buyer comparing two.
- **Look.** The client's own brand when the sheet goes back to the
  client. The site's identity when it is our own sample. Never a studio
  mark on a page a client submits under their name.
- **Type floor.** The tender's own minimum, 9 pt by default. The x-height
  matching in step 3 is how a smaller size reads the same. But a tender
  that names a point size is checked in points, so obey it literally
  there.

## 2. Choose the page, then plan it

- **Pick a page where prose carries what a drawing could**: rules,
  sequences, timings, conditions, worked examples. A page that is already
  a table has little to save. The first run took the guide's prose page
  about operating modes and left its tables alone.
- **Read the source with the tools, not by eye.**
  `python3 -I scripts/measure_page.py source.pdf <page>` prints its text
  extent, word count and body size. `pdftotext -layout` gives the text to
  plan from.
- **Run the prompt's steps 1 to 5** from `_prompts/decision-diagram.md`:
  READ, JOB, FORM, PLAN, CHECK.
- **Log the source's own faults, and do not fix them silently.** In the
  first run the guide's graph on the page before disagreed with its own
  rule, and its percentages were truncated rather than rounded
  (`10 / 15 = 66%`). The sheet draws what the text says, keeps the
  source's figures, and tells the owner. A rebuild that corrects its
  source is a different product, and the reader cannot see the change.

## 3. Measure the original and set the budget

```sh
python3 -I scripts/measure_page.py source.pdf 11 --to-mm 280 --budget 45
```

- **The original's height is its text**, from the top of the running
  header to the foot of the last line, with the page footer left out
  (`--to-mm` cuts it). The first run measured 227.7 mm of a 297 mm page.
- **The budget runs from the same top**, at the same width:
  `end = top + budget × height`. Any freed space is then the original's
  own space, and the figure means what it says.
- **Compare x-heights, not point sizes.** An x-height is the font's
  `xHeight / unitsPerEm × size`, read from the font file with fontTools.
  The first run's source set its body in a 9 pt humanist sans with a
  4.36 pt x-height. The sheet's 8.5 pt geometric sans has 4.39. So the
  saving came from the drawing and not from smaller type, and the sheet
  can say so. A space claim bought with smaller type is not a saving.

## 4. Build

Read `references/sheet-craft.md` before the first build. It holds the
detail. These are the rules that came out of the owner's corrections,
and what each one fixed:

- **One family, at most five sizes, on a strict grid.** "Too many font
  variations and misalignment" ended the second build.
- **Air only where it separates.** "Too much negative space" was the same
  note.
- **One drawing carries most of the page.** The prose turns into its
  labels. What is left goes into one key table and one short paragraph.
- **Peers are equal and centred.** "Each of the squares must also be the
  same size and the full thing centralized, obviously."
- **An axis has units and a hierarchy of ticks.** An open-ended phase
  breaks the axis, and the count restarts at 0 with plus signs after the
  break, because the clock time there is unknown.
- **A bracket's span is the source's own definition.** In the first run
  that was a run plus the shutdown after it, which is how the guide
  counts a cycle.
- **A key shows each mark at the drawing's own scale**, so the eye
  matches it without reading.
- **Every fraction carries its unit.** `10 / 15 MIN = 66%`, because the
  owner could not tell what 10 / 15 counted.
- **Separate a drawing from its explanation with space** before a rule
  or faded type. See the reference for why.
- **The chart's own palette for anything extra.** The faint lines in the
  freed half took the first phase's amber.
- **List every wording change from the source** for the owner, row by
  row.
- **A generator script, with computed geometry.** Nothing is placed by
  hand. The budget is a constant the build asserts against.

## 5. Check

```sh
node scripts/check_sheet.js sheet.html --sheet .a4 \
     --skip ".free,.rail" --budget 121.07 --png /path/sheet.png
```

The checker reports where the content starts and ends in mm, any text
that touches other text, any text past the sheet, the smallest type in
points and the word count. It exits 1 on a failure. Then:

- **Look at the screenshot**, at twice the size, with fresh eyes.
- **Check fidelity by hand.** Every figure on the sheet is in the source.
  Every rule in the source is on the sheet, or on the list of what was
  dropped.
- **Count words on both pages by one rule** (runs of letters, numbers
  left out) and state what was skipped. The first run counted 360 against
  164. A counter that also took the key's redrawn marks read 169 for the
  same sheet.

## 6. Say only what was measured

- **Height and words are measured**: `102 mm of 228`, `164 words of 360`.
- **`Faster`, `clearer` or `10×` need a reader test**: the same questions
  on either page, timed, with the group size stated. A reading time
  worked out from word counts is an estimate.
- **When the owner wants a claim nothing measures**, say so once, with
  the nearest measured figure, then do as he decides. Record it in
  `CLAUDE.md` as his claim, unmeasured. The first run had three: `10×`
  (he then dropped it), `8s scan` and `50% less work`.

## 7. Show it as proof (only if asked)

Read `references/proof-fold.md`. It covers taking the names off the
before page (`scripts/anonymise.py` replaces pixels, it does not cover
them), the caption, the viewer, the strip of figures, the lab, the
promotion to `/`, and the checks after the deploy.

## 8. Work in passes

- **Change only what was asked**, and run the check again on every pass.
- **State what a pass cost, in numbers**: "the axis needs the budget at
  45, so the sheet says −55% where it said −60%".
- **Keep the previous version** until the new one is approved.
- **Push back once when a request would print something unknown**, and
  give the alternative. Asked for a continuous count after the break, the
  first run explained that the clock time there is not known, and offered
  a restart at 0 with plus signs. That was taken.
- **Record each pass in `CLAUDE.md`** in the commit that ships it, with
  its figures.

## What the first run looked like

Page 11 of a compressor maker's published application guide: 227.7 mm
of text, 360 words, a 9 pt body, operating modes explained in prose.
The dial was at space. The budget was 40 per cent, then 45 for the axis.

The sheet's main drawing is one timeline of compressor speed over
minutes, drawn to scale: the start-up steps, the first cycle, then two
example cycles. Below it sit one key table of six rows, the formula with
both examples in minutes, and the re-entry and defrost rules. The content
measured 102.0 mm against a 102.5 mm budget, with 164 words.

The freed half carries `−55% free space for next section.` /
`Clearer and faster read.` in the first phase's amber at about 1.5:1, so
the half still reads as blank. A rail in the margin states the figures.
The pair is fold 02 of `/`, live since 19 December. `CLAUDE.md` records
every pass under *Fold 02 is a before and after pair*.

## Files

- `scripts/measure_page.py`: the original's text extent, words, sizes
  and the budget line.
- `scripts/check_sheet.js`: the rebuilt sheet's extent, overlaps, edges,
  smallest type and words. Uses the container's Playwright.
- `scripts/anonymise.py`: pixelates logos and blanks lines on a page
  image.
- `references/sheet-craft.md`: how the sheet is built.
- `references/proof-fold.md`: how the pair is published.
- `_prompts/decision-diagram.md`: the planning prompt, steps 1 to 6.
