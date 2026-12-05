---
name: midjourney
description: Write, fix and critique Midjourney prompts. Above all for flat UI screens (landing pages, website heroes, app and phone screens, dashboards, software panels), and also for product shots, photography, illustration and abstract backgrounds. Use whenever someone asks for a Midjourney or MJ prompt, wants a design brief, page plan, sketch or screenshot turned into an image prompt, pastes a Midjourney prompt or result to improve, asks why Midjourney got something wrong (miscounted items, garbled text, a laptop on a desk, random colours), asks about parameters such as --ar, --sref, --raw, --hd, --chaos, --no or --stylize, or wants a mockup or moodboard made in Midjourney, even if they never say the word skill. Also use when the user wants the same structure for another image model.
---

# Midjourney prompts

A Midjourney image is **direction, not delivery**. It shows a look, a
layout and a mood. Its text, its counts and its small details come out
wrong often enough that nothing it makes should be published as a real
screen. So the job has two halves: write the prompt that gets the image
as close as Midjourney can, and say plainly what will still be wrong.

Read `references/examples.md` before writing a UI prompt for the first
time in a conversation. It holds a real prompt, what came back, and the
rewrite. Read `references/parameters.md` when you need a parameter
beyond the common six below, or when the user asks about versions.

## 1. Read the request before writing

Settle these in your head first. Ask one question only if the answer
changes the prompt and you cannot infer it.

- **What the image is for.** A desktop hero, a whole page, a phone
  screen, a close-up of one component, a product shot, or a background.
  One prompt makes one of these well; a prompt that asks for all of
  them makes none.
- **Whether the user has a format.** If they paste their own prompt,
  keep its structure and its voice and improve inside it. They chose
  that shape; a rewrite in a different shape reads as "you did it
  wrong" and loses what was working.
- **Whether a reference exists.** A screenshot or a result they liked
  becomes `--sref` (style) or an image prompt (layout). Say which.
- **The real content.** Brand name, headline, the three or four labels
  that matter, the palette. Pull them from the brief, the brand book or
  the page. Never invent a client's logo, a customer's name or a
  testimonial for the mockup.

## 2. The UI screenshot template

There are two kinds of UI prompt, and it helps to know which one is
being written:

- **Explore**: before the layout is decided. A short keyword prompt
  for the look, `--chaos 25`–`50`, no zones. Cheap, and its best result
  becomes the `--sref` for the next step.
- **Specify**: a particular screen. The template below, with zones and
  exact text, `--chaos 0`–`15`.

The template comes from a prompt that worked (see the examples). Fill
the brackets, cut what the image does not need, and keep the order.

```
Direct 2D digital UI screenshot, edge to edge canvas, flat graphic [page kind] for "[NAME]", [one line saying what it is], [ground: material and colour], [accent: material and colour], one hue family only, orthographic view, zero shadows, zero glare, square corners, sharp vector typography, [type in words], uniform flat lighting. [Zone 1]: [items]. [Zone 2]: [items]. [Zone 3]: [items]. Footer: [items]. --no [targeted negatives] --chaos [0-15] --ar [w:h] --raw
```

Why each part is there:

| Part | What it prevents |
|---|---|
| `Direct 2D digital UI screenshot, edge to edge canvas, flat graphic` | Midjourney's default for "website" is a photograph of a laptop on a desk. The first words decide the camera, so the medium goes first. |
| `orthographic view, zero shadows, zero glare, uniform flat lighting` | Perspective tilt, screen reflections, depth of field and vignettes. |
| `sharp vector typography` + type in words | Blurry, painted-looking letters. Name the type as a kind ("condensed industrial sans-serif, monospace numerals"), not a font file name, which it does not know reliably. |
| Ground and accent as material + colour | "Matte brushed graphite panel, amber glow like hot-rolled steel" gives texture and light in one phrase. |
| `one hue family only` | A second and third accent colour arriving uninvited. |
| Zones in reading order | A layout instead of a collage. Midjourney reads the prompt roughly as a picture from top to bottom. |
| Targeted `--no` | The specific things this kind of image tends to go wrong with. |

## 3. The rules, and why they hold

1. **Put what must appear early.** Later words carry less weight, and
   items at the end of a long list are the ones that disappear. A save
   button and a progress bar at the end of a long footer are the
   classic loss. If an item matters, move it up or cut something above
   it.
2. **Keep zones short.** About five or six zones, and four items or
   fewer in each. Every extra item makes the rest less likely to land.
3. **Midjourney cannot count past about four.** Ask for five faders and
   expect six or seven, sometimes with a label repeated. When a count
   matters: say "exactly five ... in one row", name each item, keep the
   count at five or fewer, and still warn the user to check. When it
   does not matter, do not give a number at all.
4. **Quote text only where it is large.** A wordmark, a headline, one
   or two buttons: put those in "double quotes", exact. Small text
   comes out as convincing nonsense, so describe it instead ("small
   monospace labels under each fader") and set the real copy later in
   code or a design tool. Four to six quoted strings is a sensible
   ceiling. Newer versions render quoted text better, but not body text.
5. **Name colours in words, and never say "random".** "Random colour"
   gives random colour: that is how a prompt meant for steel got pink.
   Hex codes are not reliably understood; colour words and material
   words are. Translate a brand palette into words ("deep forest green,
   bone paper, one amber accent"), add `one hue family only`, and put
   the rival colours in `--no`.
6. **One accent.** Name where it goes (the headline's number, the main
   button, one glowing object). An accent spent everywhere is a theme.
7. **Aim the negatives.** `--no` works best as a short list of things
   this image is likely to do: desk, room, monitor, laptop, device
   frame, hand, people, perspective, drop shadow, plus whatever the last
   result got wrong. A long wishlist dilutes it. Never put a word in
   `--no` that you also need in the picture.
8. **Cut words that do not change pixels.** "Beautiful, stunning,
   award-winning, 8k, trending" cost weight and buy nothing. Every word
   should name something visible.
9. **One line.** Write the prompt as one paragraph with no line breaks,
   so it pastes into the web app or Discord as one prompt.

## 4. The six parameters most UI prompts need

| Parameter | For UI | Why |
|---|---|---|
| `--ar` | `16:9` desktop hero, `16:10` laptop, `9:16` phone or a long scroll, `4:5` a component | The canvas is the screen. The ratio in words does little; the parameter decides. |
| `--raw` (same as `--style raw`) | almost always | Less of Midjourney's house look, more of what the prompt says. |
| `--stylize` / `--s` | `0`–`100` for UI, default is `100` | Higher values trade obedience for prettiness. |
| `--chaos` / `--c` | `0`–`15` for variants of one layout; `25`–`50` to explore | How different the four images are from each other. |
| `--no` | short and aimed | See rule 7. |
| `--sref` + URL or code | a real screenshot whose look you want | The strongest way to get a specific look. Pair with a text prompt. |

**Versions move.** As of December 2026 the default is V8.x, which
renders quoted text better and adds `--hd` (native 2048px, at a higher
cost). Omni Reference (`--oref`) is reported to work on V7 only.
`references/parameters.md` has the full list and says which entries are
verified and which to check. If a parameter errors, check
docs.midjourney.com before guessing. Don't add `--v` unless a feature
needs a particular version.

## 5. Landing pages and other multi-part designs

- **One view per prompt.** Make the hero at `16:9`, the phone screen at
  `9:16`, and a whole page top to bottom at `9:16` or taller. A whole
  page shows rhythm and section order but no readable detail. A hero
  shows detail.
- **Go fold by fold when detail matters.** One prompt per section, at
  the same palette and parameters, with `--sref` set to the first
  result you liked so the set stays one system.
- **Close-ups for the one object that carries the page.** An annotated
  document, a calculator, a console: give it its own prompt at `4:5` or
  `1:1`, where it can be drawn properly.
- **Flat, not mocked up.** Ask for the screen itself. A device frame
  adds glare, perspective and a desk, and halves the pixels spent on
  the design. Add a frame only if the user wants a presentation shot.

## 6. Iterating

- **Change one thing per run** and keep `--seed` fixed, so you can see
  what the change did.
- **Fix a zone, not the whole image.** Vary (Region) on the zone that
  failed, with a prompt describing only that zone. Vary (Subtle) for
  small drift.
- **Feed the winner back.** The best result's URL as `--sref` carries
  its look into the next prompt.
- **Don't spend runs on small text.** It will not come right; set it
  afterwards.
- **When a result comes back, diagnose before rewriting.** Name each
  thing that went wrong, find its row in the table below, and change
  only what that row says.

## 7. What goes wrong, and what to do

| Result | Cause | Fix |
|---|---|---|
| A laptop or monitor on a desk | Medium not stated first | Open with `Direct 2D digital UI screenshot, edge to edge canvas`; `--no desk, room, monitor, laptop, device frame` |
| Tilted, perspective view | No camera lock | `orthographic view, flat graphic`; `--no perspective` |
| Seven items instead of five, a label twice | Counting past four | "exactly five ... in one row", name each, lower the count, or let it go |
| Garbled small text | Text below headline size | Quote only large text; describe the rest |
| Last items missing | End of a long prompt carries little weight | Move them up, shorten the zones above |
| Pink, purple, rainbow | "Random colour", or no colour named | Colours in words, `one hue family only`, rivals in `--no` |
| Glossy 3D, floating cards, soft shadows | House style | `--raw`, low `--s`, `zero shadows, square corners`; `--no drop shadow, 3D, rounded card` |
| Dark mode when the page is light | Dark UI is a strong prior | State the ground first ("pale cool grey page"); `--no dark mode` |
| Invented logos, fake brand names, stock people | Filling empty space | Name the real wordmark in quotes; `--no logos, people`; give each zone real content |
| Too pretty, not what was asked | Stylize too high, personalization on | `--s 0`–`50`, `--raw`; switch personalization off in settings for UI work |

## 8. How to answer

1. **The prompt or prompts**, each in its own code block, ready to
   paste, one line each. Lead with the one the user most needs.
2. **What to expect wrong**: two to four lines specific to this prompt
   (which count may slip, which text will garble, what to fix with Vary
   Region).
3. **When improving a user's prompt**: the rewrite first, then each
   change with its reason, tied to what went wrong in their result.
   Keep their format.
4. Note any figure in the mockup that is a placeholder rather than a
   real number.

## 9. Honesty

- **Never present a Midjourney image as a real product screen, a
  client's delivered work, or a real place.** It is a sketch of a
  direction.
- **No real client's mark rendered as finished work**, and no copy of a
  real company's page passed off as theirs. Naming a brand for mood
  ("restraint like a Scania product page") is fine; asking for its logo
  is not.
- **No invented proof inside a mockup**: no fake testimonials, customer
  logos or statistics presented as real. A label such as "Example" or
  "Model" on a figure keeps a mockup honest when it is shown to anyone.
- **No real person's likeness** without their consent.

## 10. Images that are not UI

The same rules hold (medium first, words that name pixels, colours in
words, aimed negatives). The order changes to:

**medium and camera → subject → setting → light → palette → mood →
parameters**

- **Photography**: name the shot like a photographer would ("35mm,
  eye level, daylight from a north window, shallow depth of field").
  Use `--raw` for documentary realism; `--s 100`–`250` for editorial
  polish.
- **Product shots**: one product, one surface, one light. Name the
  material honestly ("brushed aluminium, powder-coated steel"). Do not
  render a real client's product with a mark as if it were a photograph
  of their delivered item.
- **Abstract grounds and textures**: these are where Midjourney is
  safest, because nothing is claimed. `--tile` makes a seamless
  pattern.
- **Illustration**: name the technique ("flat vector with a single line
  weight", "risograph two-colour print") rather than an artist's name.

`references/examples.md` has one worked example of each.
