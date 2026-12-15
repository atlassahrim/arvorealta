# arvorealta.com

Atlas Sahrim's site and document system. Static HTML, hosted on GitHub Pages.
Push to `main` and it is live in about ten seconds.

`CLAUDE.md` is the full spec — contrast figures, the deck and annex geometry,
the rules behind every value. This file is the map.

## What the site sells

Three offers, in the order a client meets them, since 13 December:

1. **Decision Diagrams**: a free test page in 24 hours, then one
   document, however many pages, for €600 in 48 hours. This is `/`.
2. **The Document System**: Word and PowerPoint architecture, a diagram
   language and capability packs. It has no page of its own yet.
3. **Identity System Above Market Standard**: the whole visual identity.
   `/brand/` shows the work and sells it, at €8,000 or CHF 7,325, with a
   free written audit in 48 hours, and carries the €600 and €2,400 steps
   under it. Every price starts by email. `/bid-visuals/` is legacy since
   15 December: `noindex`, linked from nowhere.

The three lines that go with them (the principle, the positioning and the
bridge) and which surface carries which are in the brand book's *Message*
section, `brand/book-arv/`, and in `CLAUDE.md` under *The offers and the
three lines*.

## Where things are

```
index.html              the home page: offer 01   → arvorealta.com
bid-visuals/index.html  the old offer page,      → arvorealta.com/bid-visuals/
                        legacy and noindex
brand/index.html        brand identity: the work  → arvorealta.com/brand/
                        and offer 03
brand/book-arv/         the brand book            → arvorealta.com/brand/book-arv/
video/index.html        video portfolio           → arvorealta.com/video/
home/index.html         redirect to the root      → arvorealta.com/home
reference/index.html    the first offer page      → arvorealta.com/reference/
deck/<slug>/index.html  a deck, 1920 × 1080       → arvorealta.com/deck/<slug>/
annex/<slug>/index.html an A4 annex               → arvorealta.com/annex/<slug>/
_lab/bid-visuals/       the home page's source    ← private, never published
assets/themes/*.css     colour + type values      ← change these
assets/system.css       layout + structure        ← rarely touched
assets/deck.css         slide geometry + print
assets/annex-2.css      the tender annexes, A4
assets/site.js          clocks, scroll reveal, reference/ only
```

Anything with a leading underscore, at any depth, is deleted from the checkout
before deploy. That is the only real lock on private material; `noindex` is a
label, not a lock. See CLAUDE.md.

## The one build step

The home page is the only page with a build step. It is written from its
source, so edit `_lab/bid-visuals/index.html`, never the root `index.html`,
then:

```sh
python3 -I _tools/lab/promote_bid_visuals.py
```

It writes the root `index.html` with a live head and compiles the page's
Tailwind classes into it, so the live page loads nothing from a third party.
Commit the source and the page together. The source is behind the
underscore, so it is never published; to preview it, run
`python3 -m http.server` from the repo root and open
`localhost:8000/_lab/bid-visuals/`.

Every other page is plain HTML and CSS with nothing to run. The Tailwind
build for the old offer page, `_build-css.sh`, is deleted.

## I want to change…

**A colour or a typeface** → `assets/themes/arvorealta.css` for the editorial
system, `assets/themes/technical.css` for decks and annexes. They are nothing
but values. Every page that loads them follows.

**Words on the home page** → `_lab/bid-visuals/index.html`, then the build
step. The English is in the markup; the Norwegian and Finnish are in the
script block headed *THREE LANGUAGES*, and a sentence changed in English
wants changing there too.

**Words on the offer page at `/bid-visuals/`** → `bid-visuals/index.html`, in
the `STR` object near the top. Three languages live side by side there, so a
sentence changed in one wants changing in all three. Nothing to run.

**The brand's lines and offers** → the brand book, `brand/book-arv/index.html`,
and `CLAUDE.md` with it.

**A video** → `video/index.html`. Copy a `.reel` block, swap the Vimeo ID,
title, heading and role line. Set `autoplay=0` past the second one.

**Spacing, grid, type scale** → `assets/system.css`. This affects every page
that loads it, decks and annexes included. Change it deliberately.

## Adding a deck or an annex

Copy `deck/_template/` (editorial) or `deck/_technical/` (technical) to
`deck/<slug>/`, or `annex/_template/` to `annex/<slug>/`, and replace the
content. Live on push. Keep the leading underscore on anything that should
not be.

## Exporting a PDF

Use the command, not the print dialog. Chrome's dialog has no 1920 × 1080
paper size and silently gives you Letter:

```sh
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$HOME/Desktop/deck.pdf" \
  "https://arvorealta.com/deck/<slug>/"
```

Annexes are A4, a size the dialog does have, so either route works for those.
`.github/workflows/deck-pdf.yml` exports every deck and annex on push and
checks the page size, so a wrong one cannot ship quietly.

## Adding a client

Copy `assets/themes/arvorealta.css` to `assets/themes/<client>.css`, change the
values, load their fonts in the page head, and link their theme instead of
Arvorealta's — always before `system.css`. Structure is untouched.

## Before changing DNS

`awe@arvorealta.com` is the Google Workspace mailbox (the site writes to
`atlas@arvorealta.com`, which must resolve to it). Keep the MX records exactly
as they are. Nameservers are still Wix — **cancelling Wix takes down DNS and
email.** Move DNS to Cloudflare first if you want to leave.
