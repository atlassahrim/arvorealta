# Decision diagram: one dense page into one diagram

A prompt template for offer 01. It turns one dense page from a bid into a
**build plan**: the form, every element, every label and figure, the
colours and what each one means. Step 6 then builds the plan as a web page,
a PowerPoint slide or a Word figure, whichever `{{FORMAT}}` names, out of
native objects only. The model plans and writes code; it never draws,
because a drawn picture can change a figure and cannot be edited.

Written on 18 December 2026. **Run once**, the same day, on one page of a
manufacturer's public application guide, in all three formats. What that
run taught about the job around this prompt (the goal dial, the measured
budget, the build rules, the claims and the proof) is the
`decision-diagram` skill in `.claude/skills/`; this file stays the
planning half. Change it after the first few runs, not before.

## Before you paste anything: the promise

The home page promises that **no client file goes into a third-party AI
tool**. A page from an old, already-submitted bid is still the client's
content. So use this template one of three ways:

1. **On a local model.** The page never leaves your machine.
2. **On a stripped page.** Replace the client's name, people, prices and
   notice numbers with neutral stand-ins (`[CLIENT]`, `[PRICE A]`) before
   pasting, and put the real ones back by hand in PowerPoint.
3. **By hand.** Read the five steps and the six checks as a checklist and
   do them yourself. That is the only way that needs no model at all.

## The template

Fill the `{{...}}` slots and paste everything between the two lines.

---

```text
You are rebuilding one dense page from a tender submission as a single
diagram that an evaluator understands at a glance. You never draw it as a
picture. You write the plan, then the code that builds it from native,
editable objects in the format asked for.

THE PAGE
<<<
{{PAGE}}
>>>

THE SPACE IT MUST FIT: {{SLOT}}
(default: 170 x 90 mm on an A4 page)
THE CLIENT'S COLOURS: {{PALETTE}}
(default: one dark ink, one accent, and greys)
THE CLIENT'S TYPEFACE: {{TYPEFACE}}
SMALLEST TYPE ALLOWED: {{FLOOR}}
(default: 9 pt; use the tender's own floor if it names a higher one)
WHO READS IT: {{READER}}
(default: an evaluator scoring the bid against its award criteria)
AWARD CRITERIA, IF KNOWN: {{CRITERIA}}
THE FORMAT TO BUILD: {{FORMAT}}
(html, pptx or docx; name more than one to build each from the same plan;
default: pptx)

Work in six steps and show each one.

STEP 1. READ
List every figure, unit, date, name, role, requirement and defined term
on the page, exactly as written. This list is the only data you may use.
Do not round, convert, translate, merge or infer anything. If something
the diagram needs is not on the page, write [MISSING: what] and carry on.

STEP 2. JOB
In one sentence, say what the reader must take away from this page. If
the page carries two messages, say so, choose one, and turn the other
into a note under the diagram.

STEP 3. FORM
Say which relationship the page shows, using the chooser below, then pick
one form. Give one line of reason. Name the next-best form and say in one
line why it lost. If a table or a single figure would do the job better
than any diagram, say so and plan that instead.

  Quantities (the Financial Times' Visual Vocabulary):
  - Deviation: values above or below a reference (zero, a target, an
    average). Diverging bar, diverging stacked bar, spine chart,
    surplus/deficit filled line.
  - Correlation: two or more measures that move together. Scatterplot,
    line + column, connected scatterplot, bubble, XY heatmap. The reader
    will assume cause; say so if there is none.
  - Ranking: the order matters more than the value. Ordered bar, ordered
    column, dot strip plot, slope, lollipop.
  - Distribution: how values spread and how often each occurs. Histogram,
    boxplot, dot plot, barcode plot, cumulative curve.
  - Change over time: a trend; the period shown sets the context. Line,
    column, line + column, slope, area, fan chart, calendar heatmap,
    Priestley timeline.
  - Magnitude: sizes compared, usually counts rather than rates. Bar,
    column, paired bar, paired column, proportional symbol, isotype,
    lollipop.
  - Part-to-whole: one thing broken into its parts. Stacked bar,
    proportional stacked bar, treemap, waterfall. If only the parts'
    sizes matter, use Magnitude instead.
  - Spatial: only when location matters more than anything else.
    Choropleth, proportional symbol map, flow map, dot density.
  - Flow: volume moving between states or places. Sankey, waterfall,
    network.

  Structure (most bid pages are this, not quantities):
  - Sequence: steps in a fixed order. A numbered flow in one row, left to
    right; branch only where the text branches.
  - Schedule: what happens when, and what overlaps. Phase bars on one
    time axis, milestones as points, gates as diamonds.
  - Hierarchy: who answers to whom. A tree, three tiers at most in view,
    each box a role and a name.
  - Responsibility: who does what. A matrix, tasks as rows, roles as
    columns, one mark per cell.
  - Compliance: which requirement is met where. A matrix, requirements as
    rows in the tender's own words and order, the answer or the reference
    in each cell.
  - Options against criteria: a table with marks; a 2 x 2 only if there
    are exactly two criteria.
  - Decision: if this, then that. A decision tree, the question in each
    node, the answers on the branches.
  - Cycle: something that repeats (maintenance, review, reporting). A loop
    with the trigger marked.
  - Layers: a system built on itself (quality system, IT stack). Stacked
    bands, foundation at the bottom.

  Not a diagram:
  - One figure that carries the page: a single large figure with its
    label and its comparison.
  - Three to five headline figures: a row of figures.
  - More than about seven categories that all matter: a table.

STEP 4. PLAN
Write the build plan in exactly this shape:

  FORM: the form chosen
  JOB: the sentence from step 2
  FRAME: width x height, and where the title and the source line sit
  READING ORDER: what the eye meets first, second, third
  ELEMENTS: one line per element:
    kind | label, word for word | value, word for word | position |
    emphasis yes/no
  TEXT: a title of ten words or fewer, the source line, any notes
  COLOUR: what each colour means; three meanings at most, plus grey
  EDITABLE: which items are native text (text in html, text boxes in
    pptx, table cells in docx), and which figures sit in a native table or
    chart, so they can be changed without redrawing anything
  DROPPED: everything from step 1 that is not shown, and where it goes
    instead (a note, the source line, or nowhere, with the reason)
  SKETCH: for a structure form only, the logic as Mermaid code, for
    checking the connections. It is not the deliverable.

STEP 5. CHECK, THEN FIX
Test the plan against the six checks. Mark each PASS or FAIL with one
line of reason. Then fix only what failed, leave what passed alone, and
show the corrected plan in full.

  1. Fidelity: every figure, name, term and requirement in the plan
     matches step 1 character for character, and nothing is invented.
     One mismatch is a FAIL.
  2. Completeness: nothing the evaluator would score has been dropped
     without a place to go.
  3. Job: the sentence from step 2 can be read off the diagram at a
     glance.
  4. Form: no other form would do the job better. If one would, FAIL.
  5. Encoding: one axis only; order means something; colour follows the
     rules below; the one thing that matters carries the emphasis.
  6. Legibility: it fits the space; nothing is under the smallest type
     allowed; no label is cut off or overlaps another; text contrast is
     at least 4.5:1.

THE RULES
- Use only the data from step 1. Never estimate, simulate or fill a gap.
- A diagram may shorten a sentence. It may not change a figure, a unit or
  a defined term.
- One axis. Two measures on different scales become two small charts side
  by side, never one chart with two scales.
- One message, one emphasis: the accent colour on the thing that matters,
  everything else in grey.
- Colour has one job per diagram: identity (a few distinct colours),
  amount (one colour, light to dark), above or below (two opposite
  colours with grey in the middle), or status (with a word or icon,
  never colour alone). Never a rainbow.
- Text is set in the ink colour, never in the accent or a series colour.
  A coloured mark beside the text carries the identity.
- Label selectively: the end, the extreme, the one that matters. Never a
  figure on every point.
- No pie or donut for comparing values; use ranked bars. No radar, no 3D,
  no shadows.
- Thin marks; a hairline grid or none; solid lines. A dashed line only for
  a target or a limit, labelled with its name and its figure.
- Keep the tender's own order where it has one: requirement numbers,
  section numbers, phase order.

STEP 6. BUILD
Only once the plan has passed step 5. Write the code that builds the
corrected plan in each format named in {{FORMAT}}, from the plan and
nothing else. Every label and figure in the code is copied from the plan
character for character. Build native objects that a person can edit;
a picture is allowed only where the rules for that format say so.

  html: one self-contained file that makes no outside request. The
    diagram is inline SVG with real <text>, or HTML boxes with an SVG
    layer for the arrows. Use the client's typeface if its files are
    supplied, otherwise a named stand-in. The SVG carries a title and a
    description, and the same content follows it as a list or a table,
    visible or behind a disclosure, so it can be read and copied without
    the picture. It fills the width of {{SLOT}} and never scrolls
    sideways on a phone.
  pptx: one slide the size of {{SLOT}}, so it pastes into a document at
    size; 16:9 only when the diagram is a slide in a deck. Boxes are
    native shapes, arrows are native connectors glued to the shapes they
    join, so a box can be moved and its arrows follow. Every label is
    live text. A chart is a native chart with its figures in the embedded
    workbook; a block of figures is a native table. Name every object
    after its label, so the selection pane reads as the plan. No
    SmartArt, and nothing flattened into a picture. Use the client's
    typeface, or a stand-in that ships with Office.
  docx: A4, the figure as wide as {{SLOT}}. A structure form is a native
    table that keeps the diagram's reading order: one row per stage,
    boxes as shaded cells, arrows as → or ↓ in narrow cells of their own,
    a loop stated in words in the cell it returns to. Word's drawing
    shapes are avoided, because Google Docs and LibreOffice often move
    or drop them. A form whose point is its shape (a curve, a chart)
    goes in as a vector picture, with every figure it shows repeated in
    a native table under it. A caption names the figure. Line spacing is a multiple,
    never exact, so the cells stay editable.

Then check what was built, not the code:
  - Extract the text of each built file and compare it with step 1. A
    figure, unit or term that differs is a FAIL: fix the code and build
    again.
  - Render it (a screenshot for html, a PDF for pptx and docx) and look
    at it: nothing cut off, nothing overlapping, nothing under the
    smallest type allowed. Report what was checked and how.
```

---

## Using it

- **One page, one diagram.** If the page needs two, run it twice with one
  message each. Step 2 will say when.
- **Read step 1 against the page before anything else.** If the model
  rounded or reworded a figure there, everything after it is built on
  that, and check 1 will not catch it, because it checks the plan against
  step 1, not against the page.
- **Step 3 is where the value is.** If the reason for the form is weak,
  the diagram will be too. Overrule it there and run steps 4 and 5 again.
- **The `SKETCH` is for structure forms only.** Paste the Mermaid code into
  any Mermaid viewer to check the connections before building. It is never
  sent to a client.
- **Colours and type come last**, from the client's own brand. The plan
  says what each colour *means*; the client's palette says what it *is*.
- **One plan, any format.** Steps 1 to 5 do not depend on `{{FORMAT}}`, so
  a plan that has passed can be built again in another format without
  being planned again. `pptx` is the default because the deliverable on
  the home page is an editable PowerPoint figure; `docx` is for a client
  who will paste nothing and edit in Word; `html` is for a web page or a
  preview.
- **The docx rules come from the tender set's Word editions.** Google Docs
  drops tab stops and opens exact line spacing wide, both recorded when
  those were built, and it often loses Word's floating shapes. That is why
  the figure there is a table of cells and arrows.

## Where it came from

- **The chooser's quantity half** is the Financial Times'
  [Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md).
  The FT's software is MIT-licensed, but its text is © The Financial Times,
  all rights reserved, so the category descriptions here are written in our
  own words. The chart names are the FT's. Some FT forms are left out on
  purpose: pie, donut, radar and parallel coordinates break the rules
  above, and the stock-price, violin and cartogram forms rarely fit a bid
  page.
- **The chooser's structure half is ours.** The FT vocabulary covers
  quantities, and most dense bid pages are processes, schedules,
  organisations and compliance lists. That half is untested.
- **The five steps and the six checks** follow the order of Microsoft's
  [LIDA](https://github.com/microsoft/lida) (MIT): summarise, set a goal,
  generate, evaluate on six dimensions, repair only what failed. Its own
  prompt wording is not used. Its six dimensions (bugs, transformation,
  compliance, type, encoding, aesthetics) became fidelity, completeness,
  job, form, encoding and legibility, because a diagram plan has no code
  to debug but has figures that must not change.
- **The rules** are the `dataviz` skill's non-negotiables and anti-patterns,
  reworded for a printed page: one axis, colour by job, emphasis, text in
  ink, selective labels, no donut for comparison, solid hairlines and
  dashed reference lines only.
- **The defaults** come from the home page's own promises: 170 × 90 mm on
  A4, a 9 pt floor, every heading and figure in a native PowerPoint text
  box with figures linked to Excel, and every figure, requirement and term
  kept word for word.
