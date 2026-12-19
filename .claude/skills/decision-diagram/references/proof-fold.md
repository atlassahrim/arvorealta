# Showing the pair as proof

How the first run's pair became fold 02 of `/`. The full record, with
every figure, is in `CLAUDE.md` under *Fold 02 is a before and after
pair, live since 19 December*. This is the procedure to repeat.

## Contents

1. Whose page it is
2. Taking the names off
3. The caption and the strip
4. The fold and its viewer
5. A lab first
6. Promoting to `/`
7. After the push

## 1. Whose page it is

- **A maker's own published document** can be shown, with its name taken
  off. The first run used a manufacturer's public application guide.
- **A client's document** is shown only with the client's written yes,
  and then under this file's rules for naming a client.
- **Never a page dressed as client work when it is not.** This file's
  rule against invented proof is the one that cannot be undone, because a
  public page stays public.

## 2. Taking the names off

- **Render the page** with `pdftoppm -r 200 -f N -l N -png source.pdf
  before`, and crop it to the page.
- **Find every clue**: the logo, the copyright line, the document number,
  model and controller numbers, a part number, a web address. Write them
  down as a grep list before touching anything.
- **Replace the pixels; never lay a shape over them**:

  ```sh
  python3 -I scripts/anonymise.py before.png proof-before-1.webp \
      --pixelate x0,y0,x1,y1 --blank x0,y0,x1,y1 --zoom
  ```

  `--pixelate` turns a logo into 12 px blocks under a soft blur. The shape
  shows a real company's logo was there, which was what the owner wanted,
  and nothing more. `--blank` fills a line with the page's own ground,
  read from the edge of the box. `--zoom` writes a close-up of each box.
  Look at every one.
- **Take the same clues off the rebuilt sheet.** In the first run the
  foot read `Page 11` where the document number had been. The source
  block lost the model and controller numbers, which a search ties to
  the maker.
- **Grep everything that will be committed**: the page, its strings in
  all three languages, the image names, the `CLAUDE.md` lines. Expect
  zero.
- **Say the limit**: the page's own sentences can still be searched.
  That is as far as anonymising a real page goes. Tell the owner before
  it goes up, and record it.
- **A new picture gets a new filename** (`proof-before-1.webp`, then
  `-2`), because caches hold an old name for at least ten minutes.

## 3. The caption and the strip

- **One sentence says what the pair is**, naming the source as a
  published document rather than client work. The first run's, the
  owner's own: `Page 11 of a manufacturer's published application guide,
  and the same content rebuilt as diagrams taking only 45% of the height
  its text takes.`
- **A line saying it is a demonstration** stood under it for a day, and
  the owner removed it. What still keeps the fold from reading as client
  work is the first sentence. If the source ever is a client's, that line
  comes back.
- **The strip of figures** carries measured figures or the owner's own
  claims, flagged once and recorded as unmeasured. Three cells, each the
  widest figure's width, each figure centred in its cell, the strip
  centred under the pair. One row from 1024 px, stacked below.
- **Check every figure in the caption against the sheet.** The strip
  read `−60%` beside a sheet that said `−55%` after the budget moved.
  Whether the strip follows is the owner's call. Ask, do not leave it.

## 4. The fold and its viewer

- **The before page is an image.** The after sheet is live markup, so
  its text is real and searchable.
- **Either page opens full size in a viewer**, with a switch between the
  two. Focus moves into the viewer, and Escape closes it.
- **The sheet's stylesheet is scoped under `.a4`**, so it cannot touch
  the rest of the page, whatever order it loads in.
- **New strings in three languages.** The Norwegian and Finnish are a
  session's, and `CLAUDE.md` says so every time.
- **Fold height**: `/` has no scroll snap, so the fold may run taller
  than a screen. On `/brand/` the snap is mandatory from 980 px up, and a
  fold taller than the screen traps the reader. Measure it before
  choosing the page.

## 5. A lab first

- **When the owner wants to see it on his own devices**, publish a copy
  of the page at `lab/<name>/`, with `noindex, nofollow`, no canonical
  and no social tags.
- **A form on a lab posts to Basin** with the lab's address in `page`,
  on the same 50 a month.
- **Delete the lab when it is promoted or dropped**, in the same commit,
  because a promoted lab is a second copy that drifts.

## 6. Promoting to `/`

- **Through the home page's own source, never around it.** Write the
  fold, the viewer, its script and its strings into
  `_lab/bid-visuals/index.html`, then run
  `python3 -I _tools/lab/promote_bid_visuals.py`, which writes
  `index.html` and compiles its Tailwind. Never edit `index.html` by
  hand.
- **Compare against the lab before deleting it.** In the first run,
  fold 02 at 1440, 1180, 820, 390 and 320 in three languages was
  identical to the pixel on `/`, fifteen of fifteen.
- **Measure what the fold changed**: every fold's height at nine sizes in
  three languages, against the page before. The rail lands within 1 px.
  No sideways scroll and no page errors. The test form posts its fields,
  and the viewer opens, takes focus and closes on Escape.
- **Record it in `CLAUDE.md`** in the same commit: what moved, the
  figures, what is left unmeasured, and what the owner decided.

## 7. After the push

- **Pushing to `main` needs the owner's word** each session, for the
  exact command. Commit on the working branch first.
- **Check the Pages run**, then fetch the live page and compare its sha1
  with the local file, and grep it for a string the change added. A
  green push is not a deployed page.
- **If `deploy-pages` fails**, start a fresh run with a workflow
  dispatch. Do not re-run the failed job, which uploads a second artifact
  and fails again.
