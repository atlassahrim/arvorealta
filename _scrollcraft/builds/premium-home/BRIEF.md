# Brief: a premium arvorealta.com homepage

Interviewed. The owner answers one question at a time, 12 December 2026.
The sandbox will be `lab/premium/`. The live `/` does not change unless he
promotes it.

## 1. Feel

> Should feel like contemplative space. A Japanese garden, earth, stone,
> plants, wood.
>
> Explee is one reference. Not a hard rule

Note: CLAUDE.md calls explee.com the core design reference and also says the
owner outranks it. For this build it is one reference among others, and the
garden leads.

## 2. Journey

> The journey in the garden. Starting at a big tree, moving into stones, old
> furniture, sand then moving water. Each section finding supporting text and
> intel, with graphics and animations when useful.

The sequence, as stations: tree, stones, old furniture, sand, moving water.
Session's note, not his words: `árvore alta` is Portuguese for a tall tree, so
the page opens on the firm's own name.

## 3. Energy curve

> Calm through tree and stones, intense at moving water

Not stated: old furniture and sand. Read as the rise between the calm and the
intense, so the energy climbs from furniture through sand into water. Session's
reading, to confirm.

## 4. Feeling curve and the one moment

> Wonder at the tree, decision at the stones, certainty or acceptance at the
> water.

| station | feeling | energy |
|---|---|---|
| tree | wonder | calm |
| stones | decision | calm |
| old furniture | not stated | rising |
| sand | not stated | rising |
| moving water | certainty or acceptance | intense |

**The one moment:**

> I feel like the stones would deliver useful live data for industrial
> manufacturers in a pleasant way, so that would be told.

So the remembered moment is at the stones, a calm station, and not at the
water, the loud one. Energy peaks at the water and the moment people tell is
the stones.

The tell-someone sentence is the owner's, and it replaced the session's
draft: *It's the site where a garden showed me my documents can bring my
core offer before it's read.*

**Constraint for the build:** live data on a static page is either derived in
the browser from stored facts (a clock counting to a real deadline) or fetched
from a public source. Nothing on it is invented, and every figure is a factual
claim about a live procurement, read by the people running it.

## 5. The thing no other site does

> The one thing the website needs done is presenting a version of branding and
> design of industrial manufacturers that feels simple, brief and beautiful.
> Easy to understand and beautiful to read about. That is not exclusive to a
> section. That is the whole page feel

This is a standard for the whole page, not a device. What follows from it:
short copy at every station, nothing that needs explaining, and reading that
is a pleasure in itself.

The signature move is still to find. Its seed is the answer to 4b: the stones
deliver live tender data in a pleasant way.

## 6. Range

> Premium-minimal with editorial type

Premium-minimal governs the space and the objects: few, quiet, generous air.
Editorial governs the type: EB Garamond leads, set large and with care, so
reading is the pleasure answer 5 asks for.

## 7. One world or distinct scenes

> One unbroken world, a walk through the garden

Worldflight: one continuous garden, and the scroll is the walk along its path.
The stations hand over to each other with no cuts.

## 8. Assets

> This is a reference image for what I am expecting. The warm palette, the
> long way, the materials. But each stop with lots of white space and one
> focus. We don't need to use available assets.

The image is `_references/garden-1.jpg`, 1442 × 2576, supplied 12 December.
Its source is not known, so it is a reference only and never goes on a page.
What it gives:

- **Palette:** late sun, low and warm. Deep pine greens, honey-brown wood,
  cream and ochre stone, and dark water carrying the warm reflections.
- **The long way:** the eye travels from the table in the foreground, over
  the water, past the stones, to the pavilion and its lantern.
- **Materials:** old wood with lattice, weathered porous stone, still water,
  pine, fern.
- **Its architecture is Chinese classical** (Suzhou style: lattice screens,
  Taihu stones, the round screen, the lantern). The brief said a Japanese
  garden. Prompts take this image's palette, light and materials, plus the
  Japanese restraint of one focus per stop.

What he adds to it: **each stop has lots of white space and one focus.** The
reference is full. The page is not. Each station is one object in quiet
space, reached along one long warm walk.

The current assets are not needed.

**Then, the same day, the medium:**

> Drawn in code pixelated style. When we have the structure ready, we can
> upgrade it with Kie or midjourney.

So nothing is generated yet. The whole garden is drawn by the page's own
script on a small canvas and scaled up with hard pixel edges. Generation
comes after the structure is approved, and CLAUDE.md allows it for an
abstract ground that claims no client's work.

---

## Planning, from the eight answers

### The feeling curve

| station | feeling | energy | what causes it |
|---|---|---|---|
| tree | wonder | calm | one old tree at full scale in empty warm light; the firm's name, said once |
| stones | decision | calm | the stones carry the live tender data, legible at a glance; **the peak** |
| old furniture | trust *(authored)* | rising | worn wood that has held up: the document standard, made once and used for years |
| sand | clarity *(authored)* | rising | raked lines as a system: the price ladder, each tier credited into the next |
| moving water | certainty or acceptance | intense | the water moves for the first time; the one action, and the page lets go |

The feelings for furniture and sand are the session's and wait for his word.

### The peak

At the stones: *"The garden showed me which tenders are open right now, and how
many points sit on each answer."* The remembered moment is calm. The loudest
station is the water. The two are kept apart on purpose.

### Tell-someone sentence

> It's the site where a garden showed me my documents can bring my core offer
> before it's read.

The owner's sentence, 12 December. It moves the weight from the stones to the
whole walk: the garden is the argument that form carries an offer before a
word is read, which is what the firm sells.

### Authored silence

The tree. One headline, no figures, no action for the length of the first leg.
It is wonder, not dead scroll.

---

## The build, 12 December

The sandbox is `lab/premium/index.html`, `noindex, nofollow`, no canonical.
It is written by `build.py` from `page.html`, which inlines the two engine
files copied unedited from the skill. **Edit `page.html` and rerun the
build; never edit the lab file.** The build also checks that every `<style>`
block balances its comments and braces and that the page has no em dash.

### Grammar: continuous world

Answer 7 was one unbroken walk, so this is §2.4, worldflight: one fixed
stage, five weighted legs, copy windows written from the same holds the
camera uses. Why the other seven lost:

- **Scrubbed film, scene cuts, the pinned specimen:** each is scenes or one
  object, and the owner asked for one world with no cuts.
- **The editorial longread:** reading leads there and the world is a
  margin. Here the walk is the argument.
- **The range grid, the energy cut, the single-screen hero:** a range is
  products, energy is the opposite of calm, and one screen cannot be a
  walk.

### How the garden is drawn

**The first build was a side-on scroll; the owner asked for a walk.** His
words: *a walk in the garden, not linear horizontal or vertical*, with the
same pixel drawings. So the garden now has a ground plan and the camera
walks through it at eye height.

- **A ground plan in metres.** x runs east and z north, and the eye is
  1.6 up. The path is a spline through eleven points, from the pine in
  the south to the lake in the north. The five stops are points on it.
- **Hide and reveal.** The stroll garden's own device. At every stop the
  path turns, so the next object is outside the view until the walk turns
  to it. Measured from each stop at 1440, 1280, 820 and 390 wide: the
  stones and the table are out of the view from the tree. Only a 21:9
  screen, which sees 100 degrees, sees the stones from there, and the
  rule below fades them.
- **The same canvas.** It is about 180 pixels tall on a wide screen and
  210 on a tall one, scaled up by a whole number, in the same palette.
- **The ground is cast row by row.** Each row is one distance away. The
  path, its stepping stones, moss and shadows come from one map, eight
  cells to the metre, sampled through the dither. The sand and the lake
  are worked out per pixel, because they move. Specks appear only where a
  speck is one to three pixels across.
- **The sky turns with the eye.** Far hills, the mist band and the sun's
  glow are set by compass direction. The sun stands at a fixed bearing,
  28 degrees east of north, and sinks as the walk goes on.
- **The drawings stand in the world as billboards.** These are the tree,
  the three stones, the table, nine pines, fifteen cloud-pruned shrubs,
  rocks, stones in the lake, and 170 tufts and pebbles that pass
  underfoot.
  - Each main object is drawn at the size it is seen from its own stop,
    so it is pixel for pixel when looked at, and scaled by distance from
    there.
  - Far things go into the haze.
  - Shadows are painted on the ground, so they stay put as the walk goes
    round.
- **The lens and the turn come from the screen; the garden does not.**
  On a wide screen the lens is as tall as the screen. On a tall one it is
  as wide as the screen allows, so a phone sees a narrower slice rather
  than a smaller garden. At each stop the camera turns until its object
  sits where the words leave room for it, at the same screen positions as
  the first build. It also looks down as far as the words below need.
  - On a phone it steps 3.5 back from the stones, so all three fit.
  - It steps 1.2 nearer the sand, so the raking reads.
- **At a stop the walk drifts a step along the path** while turning to
  keep its object in place. What is near stays put and what is far slides
  behind it: 1.1 m on a wide screen, 0.5 on a phone.
- **Between stops it walks the path.** It looks where it is going, lowers
  its eyes a little, then turns to the next thing and looks up.
- **The garden keeps clear of the words.** For each stop, anything that
  would stand behind its text from that stop goes into the mist as the
  walk arrives and comes back as it leaves. The stop's own object never
  does. This is worked out from the real boxes of the copy, so it holds
  at every screen size. Objects that step aside cast no shadow, or the
  shadow would give them away.
- **The energy curve is still the water.** It is still and dark through
  the calm stops. At the last one the ripples quicken, the sparkle column
  thickens and the sun sets into it.
- **Under reduced motion** nothing walks, drifts or ripples. The stops
  crossfade as still frames, as before.

### The signature move: the stones are weighed

The three stones are the live tender's award criteria, and **each stone's
area is its share of the points**: price 50, climate and environment 30,
quality 20. Under the climate stone sit four pebbles, the four answers its
30 points are scored on, named on hover, focus or tap, and lit one by one
as the second stones block holds. It is the remembered moment from answer
4: live data, told by the garden rather than by a table.

- **The figures are the tender's own**, off the live page. The four
  pebble names are the live sentence split into its four items. No pebble
  carries a share of the 30, because the tender does not give one.
- **The clock and the timeline are derived** from the two timestamps, as
  on the live page, so the page turns itself to the closed state after
  18 December 2026, 12:00.

### Copy

**Every string is the live page's English**, so nothing here waits for
approval. Four things differ from the live page, all by omission:

- **English only.** No language control.
- **The ladder's lists are not on the tiers.** Each tier keeps its name,
  price, term and credit line.
- **The tender's official Norwegian title is not shown.**
- **The bar's map labels are taken from the live page's headings and
  eyebrows**: `Written once`, `Open now`, `Send one page`, `What it
  costs`, `Where to start`.

The intake is the live page's, ported whole: the same Basin endpoint, the
same checks and the same dialog.

### Verified

- **The walk, re-run after the rebuild.** `shoot.mjs` ran at 1440 × 900,
  1280 × 720, 820 × 1180, 390 × 844 and 390 × 664, and under reduced
  motion. All five legs reach full opacity, and every line clears 4.5:1
  at its worst frame.
- **The footer failed again on the short phone, at 3.05:1.** Its top edge
  had been read off the screen while the engine was nudging it down
  mid-fade, so the sparkle ran into its first line. It is now read from
  layout, which ignores the nudge.
- Earlier, before the walk: `shoot.mjs` at 1440 × 900, 390 × 844 and
  390 × 844 under reduced motion. All five legs reached full opacity, and
  every line cleared 4.5:1 at its worst frame.
- **The phone footer first failed, at 1.52:1**: the sun's sparkle column
  ran behind it. The water under the footer is now held dark, the sparkle
  fades out above it, and the footer waits for the water. Its top edge is
  measured again when the webfont rewraps it, which is what the second
  failure, 3.25:1, came from.
- **The harness reports dead scroll at the holds**, 0 to 9 per cent and
  each stop's middle. It reads legs and copy, not the canvas. The holds
  are authored dwell, and the camera drifts through them.
- Each stop shot at the start and end of its hold at 1440 × 900,
  1280 × 720, 820 × 1180, 390 × 844 and 390 × 664: nothing clipped, no
  sideways scroll, no page errors.
- The map lands on all five stops; the pebbles press; the dialog opens
  with focus in the email field, shows both errors and closes on Escape;
  focusing a block off screen walks the garden to it.

### Waiting for the owner

- **The furniture and sand feelings**, trust and clarity, are the
  session's.
- **The upgrade.** Kie or Midjourney once he approves the structure. A
  generated frame per stop would replace the sprites. The drawing code
  stays as the floor for reduced motion and for a failed load.
- **The tree's sprite is drawn, not traced**, so a generated tree can take
  any shape; the copy only needs the space it leaves.
- **The walk changes what the upgrade is.** A generated frame per stop no
  longer fits a camera that moves between stops. The upgrade would
  generate the sprites themselves, each object on a clear ground, and
  keep the drawn ground and sky. The other way is a generated video of
  the walk, scrubbed, which is a different grammar.
- **The plan is the session's.** That covers the order of turns, which
  way each stop faces, the pines and shrubs, and the stones standing in
  the lake. Only the five stops and their order are the owner's.

