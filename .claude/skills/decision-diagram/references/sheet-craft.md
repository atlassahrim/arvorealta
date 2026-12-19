# How the sheet is built

The values are the first run's, on an A4 sheet in the site's identity,
with the dial at space. Treat them as a working start. The client's
brand, another size or another setting on the dial changes them. The
reasoning behind each one is what carries over.

## Contents

1. The frame
2. Type
3. Colour
4. The drawing
5. Axes, breaks and brackets
6. The key and the paragraph
7. The freed space
8. Accessibility
9. The generator
10. PowerPoint and Word
11. Traps met in the building

## 1. The frame

- **The sheet is one element, `.a4`, 210 × 297 mm**, scaled as a whole to
  fit the screen. It never reflows, because the comparison only means
  something at the page's own proportions.
- **One SVG covers the whole sheet**, with `viewBox="0 0 210 297"`, so one
  unit is one millimetre. The drawing is placed in mm and every figure in
  the generator reads as a measurement.
- **Text blocks are HTML on top**, positioned in mm (`left:15mm;
  top:78mm`), so the key table and the paragraph wrap like real text.
- **The content starts where the original's starts.** The first run
  started at 18.6 mm, the top of the original's running header, so the
  two heights are measured from the same line.
- **Margins are the original's**, here 15 mm a side, so the width is the
  same and only the height is compared.

## 2. Type

- **One family, five sizes in the content.** The first run used
  Montserrat at 11 pt (the title, capitals, 700), 9 pt (the formula),
  8.5 pt (running text and the key), 7.5 pt (headings, capitals, 700) and
  6.5 pt (the drawing's labels, capitals, 600). The two lines in the
  freed half and the rail in the margin sit outside the content and take
  their own sizes.
- **Running text at the original's x-height.** The 8.5 pt sans has a
  4.39 pt x-height, against the original's 9 pt at 4.36. Read
  `xHeight` and `unitsPerEm` from the OS/2 table with fontTools, for both
  files, before choosing a size.
- **Labels in capitals at 6.5 pt** have a 4.55 pt cap height. So no
  letter on the sheet is shorter than the original's lower case. That is
  the honest floor for a space sheet, unless the tender names a higher
  one.
- **SVG text is sized in mm**: 6.5 pt is 2.293 user units, 9 pt is 3.175
  (1 pt = 0.352778 mm).
- **Tracking on capitals**: .14em for labels and headings, .08em for the
  title.
- **A webfont subset on the page**, loaded before measuring, because a
  fallback font moves every line.

## 3. Colour

- **One ink and one accent family.** Forest `#102F27` for the drawing's
  lines and figures, a quieter `#4B5F58` for running text, a hairline
  `#C9CCC3` between key rows, and bronze `#7A5530` on the margin rail.
- **Tints of the accent tell the phases apart**: `#BD9059`, `#C9A679`,
  `#DAC3A1` and `#E8D9C2`, the lightest for the earliest phase.
- **Anything added later takes a colour already on the chart.** The faint
  lines in the freed half took the first phase's `#DAC3A1`, not a new
  grey, so they belong to the drawing.
- **For a client's sheet, their palette replaces all of this.** Keep the
  structure: one ink, a family of tints for sequence, and one quiet tone
  for prose.

## 4. The drawing

- **One drawing carries most of the page.** The first run turned two
  columns of prose about operating modes into one timeline of speed over
  minutes, drawn to scale. It shows the start-up steps, the first cycle
  and two worked examples as two consecutive cycles. Re-entry and defrost
  are two loops back to the start.
- **Drawing two separate examples as one sequence is a choice, and it is
  stated.** The source gave them apart. The sheet joined them because one
  timeline reads faster than two. The owner was told, and `CLAUDE.md`
  says so.
- **Labels sit on the drawing**, not in a legend beside it. Each one names
  the thing it touches.
- **Peers take equal cells**, the widest one's width, and the group is
  centred. The owner asked for exactly that, more than once.

## 5. Axes, breaks and brackets

- **Time gets an axis under the strip**: a tick every 5 minutes, numbers
  at the start, and the unit (`MINUTES`) at the arrow.
- **Tick hierarchy**: 5-minute ticks in forest at 45 per cent, 15-minute
  ticks in full forest and a little longer.
- **An open-ended phase breaks the axis.** The source gave the maximum
  speed no time limit, so the strip and the axis are cut with a break
  mark.
- **After the break the count restarts at 0 with plus signs**:
  `0 15 30 // 0 +15 +30 +45 +60`. A continuous count would print a clock
  time the source does not give. The plus signs keep a `15` after the cut
  from being read as the `15` before it. The owner asked which was
  clearer, and this was the answer he took.
- **A bracket's span is the source's own definition.** The guide counts
  a cycle as a run plus the shutdown after it, `Tr + Ts`, so each bracket
  runs from the start of a run to the end of the next shutdown. The
  phase name is centred under it. The bracket is a hairline at 60 per
  cent, with its ends turned up toward the ruler.
- **Every fraction carries its unit**: `10 / 15 MIN = 66%`. The guide
  writes `Tr = 10 minutes`, so the unit is the source's, not invented.

## 6. The key and the paragraph

- **One key table**, `In the chart` and `What it means`, takes the place
  of loose definitions. It had six rows in the end. The owner took out a
  seventh, `time`, which the axis already says.
- **Each mark is drawn at the drawing's own scale.** `TS 5` is 7.07 mm
  wide in the key and in the chart, so the eye matches it without
  reading.
- **Plain words where the source is long**, and every change listed for
  the owner: `a warmer room` for `increase in ambient temperature`, which
  kept the row to two lines.
- **The drawing and its explanation are held apart by space**, about
  7 mm. The owner offered space, lighter type or a line. Space won,
  because the eye groups by nearness first. A line would have sat just
  above the key's own header rule. Lighter type would have taken the
  labels below a readable contrast.
- **One short paragraph** carries what neither the drawing nor the key
  can: the rule with its two worked examples, in minutes.

## 7. The freed space

- **No box.** The owner took away the dashed outline and its tint. With
  nothing round it, the space reads as what it is: room for the next
  section.
- **Two lines, centred, at about 1.5:1**: `−55% free space for next
  section.` / `Clearer and faster read.`, 15 pt at 600, in the first
  phase's amber. Faint on purpose, so the half still reads as blank.
- **The figures go on a rail in the margin**: a bronze hairline from the
  top of the content to the budget line, dashed from there to where the
  original ended, labelled on its side in mono, `102 MM · 45%` and
  `126 MM FREE · 55%`. The two numbers add up to the original's 228.
- **Compute the claim from the budget**, not the measured content, so the
  rail and the line in the half can never disagree.

## 8. Accessibility

- **The drawing is `aria-hidden`**, and one visually hidden paragraph
  says what it shows, in sentences, with the figures.
- **Each mark in the key is hidden too**, with a visually hidden label
  beside it. The checker skips that hidden text, so it is neither counted
  nor flagged as an overlap.
- **Contrast**: running text and labels clear 4.5:1 on the sheet. Only the
  two lines in the freed half are faint, and that is the point of them.

## 9. The generator

- **One Python script writes the sheet**: a fragment of HTML and its CSS.
  The geometry is computed from the data. A segment list of `(kind,
  minutes, level, label)` and a scale `K = width / total minutes` placed
  every cell of the first run's strip.
- **The budget is constants at the top**: `ORIG`, `TOP`, `BUDGET`, then
  `LIMIT = TOP + BUDGET * ORIG`, `USED_MM`, `FREE_MM`, `SAVE_PC`. The
  build fails if the content runs past `LIMIT`.
- **Keep the last version** (`gen.prev.py`) before each pass, so a pass
  the owner rejects can be undone in one copy.
- **The script stays in the scratchpad** when its strings name the maker,
  and goes to `Professional/arvorealta/` if it is worth keeping. In the
  first run, every string naming the maker sat in the generator, never in
  this repository.

## 10. PowerPoint and Word

The prompt's step 6 has the rules. In short:

- **PPTX**: native shapes, connectors and text boxes, one per label, so a
  bid writer can edit any figure. Use the `pptx` skill's gotchas. Check
  with its `validate.py` and a render.
- **DOCX**: tables and shapes in a section of the slot's size. The
  `docx` skill applies. No exact line spacing (see *The Word editions* in
  `CLAUDE.md`).
- **The plan is the same for all three**, so build HTML first, measure it,
  then rebuild the measured plan in the other formats.

## 11. Traps met in the building

- **A class name used for two things** breaks one of them silently. Check
  a new class against the page before using it.
- **SVG text size on screen is its font size times the transform**
  (`getScreenCTM`), not its CSS value. The checker does this.
- **Measure after `document.fonts.ready`**, or the fallback font's
  metrics are what you measure.
- **Visually hidden text has real boxes** at the top left of its parent.
  Skip it, or it reads as a stray top edge and false overlaps.
- **Count dashes and special characters in Python, not with a byte
  grep**, which matched inside other UTF-8 characters and gave false
  hits.
- **The checker's skip list decides the word count.** State it beside the
  figure.
