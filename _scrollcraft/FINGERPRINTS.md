# Fingerprints

Every site you build with **scroll-craft** gets one row here, appended after it
ships. The registry exists so your next build can prove it is a different page
rather than a re-skin of one you already made.

This file is **yours**. It starts empty on purpose: the gate is about not
repeating *yourself*, so it has nothing to say until you have built something.

The rules and the gate live in the skill's
`references/uniqueness.md`. Short version:

**A new build must differ from EVERY row below on at least 4 of the 6
dimensions.** Four against each row individually, not four on average across the
table. If a planned build fails, change the plan. Never edit a row to make room
for it.

The six dimensions are: **grammar**, **nav treatment**, **hero device**,
**act-sequence shape**, **close pattern**, **signature move**.

Dimension 6 is free, because a signature move is unique by definition. So the
gate really asks for three more out of the remaining five, and a build that
changes only grammar and world will fail it.

---

## The registry

| Build | Grammar | Nav treatment | Hero device | Act-sequence shape | Close pattern | Signature move | World | Port |
|---|---|---|---|---|---|---|---|---|
| premium-home, `lab/premium/`, 12 Dec 2026 | continuous world (§2.4, worldflight) | a map of five square stops in the bar, a walker diamond on it and the stop's name beside it; tap to walk | one object in empty warm space: a pixel pine at full height, headline in the space it leaves; no motion but the drift | 5 stations, tree · stones · furniture · sand · water, weights 1.4 / 3.2 / 1.6 / 1.8 / 1.8, about 10.8 vh; the long leg is the second, the peak is calm | the horizon rises, the water fills the lower frame and the sun sets into it; one action in the sky, the footer over the dark water | the stones are weighed: each stone's area is its share of the live tender's points, with four pebbles for the answers the 30 points sit on | a pixel garden drawn in code: ground, stone, wood, raked sand, water | the offer page's English copy, tender clock and Basin intake, whole |
| premium-home, revised the same day: the walk | continuous world (§2.4, worldflight), walked in first person | the same map of stops | the same pine, now seen from where the walk starts, the next stop hidden round the turn | the same 5 stations and weights; the path turns at each stop (hide and reveal), and between stops the camera walks, looks down, then turns and looks up | the walk comes out of the pines onto the shore, stands at the water's edge and turns to the setting sun | the same weighed stones, now three objects standing in the plan with the pebbles in an arc in front | the same pixel garden, cast as a ground plan: a path with stepping stones, pines and cloud-pruned shrubs, a lake with stones in it | unchanged |

*(The first row had nothing to clear. From here, every build has to differ
from it on four of the six.)*

---

## What is taken

Add a bullet here whenever a build claims something a later build should avoid
reusing: a grammar, a nav treatment, a close pattern, a signature move, an
act-count-and-length band. The shared columns are what the next build inherits
as a constraint, so writing them down is the whole point.

- **The continuous world grammar** with weighted legs and holds that drift,
  premium-home.
- **A map of stops in the bar as the nav**, premium-home.
- **A close where the horizon rises into water under a setting sun**,
  premium-home.
- **Data drawn as the sizes of objects in the world** (stones weighed by
  points), premium-home.
- **A pixel world drawn in code on a scaled canvas**, premium-home. A
  second pixel build would be a re-skin.
- **A first-person walk through a drawn world**: ground cast row by row,
  drawings standing as billboards, a path that turns at each stop to hide
  the next. premium-home. The next build that walks a camera through a
  world collides here.

---

## Appending a row

After shipping, add one line to the table and one bullet to **What is taken** if
the build claimed something new. Fill every column. Say what the build shares
with existing rows.

Rows are append-only. A build that has been superseded stays in the table,
because the space it occupies is still occupied.

---

## Worked example

The skill's author kept a registry of twelve builds across eight page grammars.
If you want to see what a filled-in table looks like, and which shapes tend to
collide, read `EXAMPLES.md` in the scroll-craft repository. Treat it as
illustration only: those rows are somebody else's builds and they do **not**
constrain yours.
