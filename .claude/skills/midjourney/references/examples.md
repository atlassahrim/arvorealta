# Worked examples

Each example is a prompt and the reason it is shaped the way it is.
The first one is a real prompt and a real result, which is where most
of the rules in `SKILL.md` come from.

## Contents

1. A software panel: RAFMASTER, the prompt, the result and the rewrite
2. A landing page hero with one instrument on it: the tender console
3. Exploring a look before specifying a screen
4. A phone screen
5. A close-up of the object that carries the page
6. Product shot
7. Documentary photograph
8. Abstract ground
9. Technical illustration

---

## 1. RAFMASTER: the prompt, the result and the rewrite

### The prompt as the user wrote it

```
Direct 2D digital UI screenshot, edge to edge canvas, flat graphic desktop audio mastering software "RAFMASTER", matte brushed random color panel, glowing random color accents, compact vertical layout, 800:595 aspect ratio, orthographic view, zero shadows, zero glare, sharp vector typography, uniform flat lighting. Top bar: logo "RAFMASTER // REAL TIME STANDALONE AUDIO MASTERING", button "RESET DEFAULTS". Upper deck: five vertical faders - REVERB 25, WIDENER 50, MUDSCRAPER ~3.0dB, POLISH 50, SILK 25. Middle strip: four horizontal faders - LOUDNESS+ 60, ENERGY+ 20, inactive CRUSHER 50, PEAK 0.0dB. File row: "SYSTEM SOURCE FILE: Midnight_Bounce_Mix.wav", buttons "IMPORT AUDIO FILE", "LIVE PREVIEW STREAM", checkbox "Realtime Record", badge "[Take Captured]". Processor row: checked "Add 1.5s Lead Silence", "Max/Normals [Applied when saved]". Footer: dropdown "HD Studio Waveform Archive (.wav)", centered "PREVIEW MONITORING // 1:41 / 2:53", 60% filled random color progress bar, wide "SAVE MASTERED FILE" button, "Master saved: Midnight_Bounce_Mix_111626.wav" with small random color folder icon. --no desk, table, room, monitor, laptop, wall, background, knobs, rotary, dials --chaos 25 --ar 160:119 --raw --hd
```

### What it got right

- **The medium is first and firm.** No laptop, no desk: the image is the
  screen.
- **The render is locked.** Orthographic, no shadows, no glare, flat
  light. The panel reads as a flat graphic.
- **The layout is zones in reading order**, so the result is banded like
  rack hardware rather than scattered.
- **The material is named in two words** ("matte brushed"), and the
  glow comes through.
- **The negatives target this kind of image**: desk, monitor, knobs,
  dials.

### What came back wrong

- **Seven vertical faders instead of five, with SILK twice.** Midjourney
  cannot count past about four.
- **Small text garbled**, for example "FILE SIYS" for a file label.
- **The end of the prompt went missing.** The save button and the
  progress bar never appeared: they were the last items of the longest
  zone.
- **Pink and magenta.** "Random color" was taken literally.

### The rewrite, in the user's own format

```
Direct 2D digital UI screenshot, edge to edge canvas, flat graphic desktop audio mastering software "RAFMASTER", matte brushed graphite panel, glowing amber accents, one hue family only, compact vertical layout, orthographic view, zero shadows, zero glare, sharp vector typography, uniform flat lighting. Top bar: logo "RAFMASTER", button "RESET DEFAULTS". Upper deck: exactly five vertical faders in one row, labelled REVERB, WIDENER, MUDSCRAPER, POLISH, SILK, each with a small numeric readout, a glowing amber curve beneath them. Middle strip: four horizontal faders, LOUDNESS, ENERGY, CRUSHER dimmed, PEAK. File row: a file name field, buttons "IMPORT", "PREVIEW". Footer: wide button "SAVE MASTERED FILE", amber progress bar 60% full. --no desk, table, room, monitor, laptop, wall, background, knobs, rotary, dials, pink, magenta, purple, rainbow --chaos 10 --ar 160:119 --raw --hd
```

What changed, and why:

1. **Colours named.** Graphite and amber, `one hue family only`, and the
   rival colours added to `--no`.
2. **The count made explicit.** "Exactly five ... in one row", each one
   named. Still worth checking.
3. **Small text described, not quoted.** The fader values, the file
   name, the badge and the saved-file line will never render right, so
   they become "small numeric readout" and "a file name field". Set the
   real values afterwards.
4. **The save button moved to the front of the footer**, and the footer
   lost the dropdown, the timecode and the saved line, so the two items
   that matter survive.
5. **The processor row is cut.** Two checkboxes of small text add weight
   and nothing that renders.
6. **`--chaos 10` instead of 25**, because the layout is now decided and
   the four images should be variants of it. Go back up to explore.
7. **`--hd` kept.** It is a real parameter from V8.1 on (2048px) and
   helps the large text, at a higher cost. On V7 it does nothing.
8. **"800:595 aspect ratio" dropped.** `--ar 160:119` is the same ratio
   and is what Midjourney reads.

---

## 2. A landing page hero with one instrument on it

The page is pale and matte; one console on it carries the argument, so
it is the only thing that glows. The first draft of this prompt asked
for six faders and a footer of five prices. Under the rules it became
three faders and a footer of short labels.

```
Direct 2D digital UI screenshot, edge to edge canvas, flat graphic landing page hero for "ARVOREALTA", tender documents for Nordic manufacturers, pale cool grey matte page, one inset anthracite brushed steel control panel, signal orange to amber glow like hot rolled steel, one hue family only, orthographic view, zero shadows, zero glare, square corners, sharp vector typography, condensed industrial sans-serif, monospace numerals, uniform flat lighting. Top bar: wordmark "ARVOREALTA", button "GET A FREE SCORE". Left column: headline "Built to spec. On paper too.", one short line of small grey text. Right column, the panel: header "TENDER SCORE CONSOLE", exactly three vertical faders in one row labelled PRICE, QUALITY, ENVIRONMENT with millimetre scales, a molten heat curve glowing under them, a large readout "61 → 79". Footer rail: a row of small price labels, wide orange button "GET A FREE SCORE". --no pink, magenta, purple, rainbow, rounded card, drop shadow, desk, room, monitor, laptop, knobs, dials, people, serif --chaos 10 --ar 16:9 --raw --s 50
```

Expect: the readout may come back with other numbers; the button may
appear only once; the price labels will garble. The figures are
placeholders for a mockup, not a real score, and any version shown to a
client says so.

---

## 3. Exploring a look before specifying a screen

Not every prompt needs zones. Before the layout is decided, a short
keyword prompt with higher chaos explores a direction cheaply. Once a
result looks right, its URL becomes `--sref` for the zoned prompt.

```
landing page website design, desktop hero, Nordic industrial B2B, technical datasheet aesthetic, large condensed sans-serif headline, a document page with orange numbered balloon callouts and thin leader lines like an engineering drawing, monospace price strip like a machine rating plate, pale cool grey, near-black, one safety orange accent, square corners, hairline rules, strict grid, generous whitespace, flat, high-fidelity UI mockup --ar 16:9 --raw --s 50 --chaos 30 --draft --no gradient, glow, shadow, gold, serif, people, 3D, glassmorphism, dark mode, stock photo
```

`--draft` keeps exploration cheap where it is offered. Drop it and
`--chaos 30` for the final.

---

## 4. A phone screen

```
Direct 2D digital UI screenshot, edge to edge canvas, flat mobile landing page for "ARVOREALTA", no device frame, pale cool grey matte page, anthracite panel with an orange to amber glow, one hue family only, orthographic view, zero shadows, square corners, condensed industrial sans-serif, monospace numerals. Top: wordmark "ARVOREALTA". Headline "Built to spec. On paper too." Panel: three vertical faders PRICE, QUALITY, ENVIRONMENT over a glowing heat curve. Below: a short list of monospace price rows, full-width orange button "GET A FREE SCORE". --no pink, magenta, purple, rounded card, drop shadow, device frame, hand, people, serif --chaos 10 --ar 9:16 --raw --hd
```

Phones crowd fast: one headline, one object, one button. Anything more
shrinks into unreadable texture at `9:16`.

---

## 5. A close-up of the object that carries the page

```
close-up of a tender document page lying flat, photographed straight-on like a scan, crisp black text on white paper, four orange numbered circle callouts with thin black leader lines ending in small dots, like an engineering inspection drawing, findings listed beside it in small monospace type, on a pale cool grey background, clinical, precise, flat, top-down, no shadow --ar 4:5 --raw --s 30 --no hands, desk clutter, perspective, warm tones
```

Four callouts, not seven: four is about the most Midjourney places
reliably. The page's text will be nonsense, which suits a close-up whose
point is the marks, not the words.

---

## 6. Product shot

```
studio product photograph, 50mm, straight-on at waist height, a single dark green powder-coated steel waste container with a hinged lid on a pale concrete floor, soft overcast daylight from the left, faint contact shadow, cool neutral grey backdrop, crisp edges, honest industrial finish, catalogue clarity --ar 4:5 --raw --s 50 --no logo, text, people, dramatic lighting, reflections
```

A generic product, no mark. A real client's product with its mark on it
would read as a photograph of their delivered item, which it is not.

---

## 7. Documentary photograph

```
documentary photograph, 35mm, eye level, a welder in a grey work jacket inspecting a weld seam on a steel frame in a bright Nordic workshop, daylight from tall north windows, muted greys with one orange safety detail, natural skin texture, unposed --ar 3:2 --raw --s 75 --no logos, text, lens flare, sparks, looking at camera
```

A mood image, never shown as a client's staff or premises.

---

## 8. Abstract ground

```
macro photograph of a hot-rolled steel plate surface, mill scale texture, faint orange heat glow at one edge fading to cool anthracite, very shallow depth of field, no objects, quiet, even --ar 16:9 --raw --s 100 --no text, logo, sparks, people
```

The safest use of Midjourney: nothing in it is claimed, so it can sit
behind type on a live page once its contrast has been measured.

---

## 9. Technical illustration

```
flat vector illustration, single thin line weight, technical exploded view of a stackable plastic crate, three parts separated along one vertical axis with thin dashed leader lines, near-black lines on white, one orange highlight on the latch, no shading, isometric --ar 1:1 --raw --s 0 --no gradient, shadow, texture, 3D render, text
```

Name the technique, not an artist. `--s 0` keeps the lines plain.
