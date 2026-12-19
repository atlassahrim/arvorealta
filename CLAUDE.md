# arvorealta.com

Atlas Sahrim's site and document system. Static HTML, no build step, no
framework, no dependencies. Hosted on GitHub Pages; **every push to `main`
deploys in about ten seconds.**

## What this file is

Every rule below is a decision that was made once, with the reasoning and
usually the measurement kept beside it. That is what makes them useful: a
session can see *why* before it changes anything, and the cost of a bad
change is paid once rather than every time.

**None of them outrank the owner.** Atlas can change anything here, including
the prices, the credit mechanic, the two systems, the light-only decision,
the underscore rule and this paragraph. A rule written as **never** means
*never on your own initiative* — it is a standing instruction to the session,
not a limit on the person the site belongs to.

So when a change would cross something written here:

1. **Say which rule, and say the reasoning in a sentence or two.** Not to
   argue, but because the reasoning is usually the part nobody remembers, and
   it is the only thing that lets the owner decide rather than guess. Where
   there is a figure, give the figure.
2. **If the owner says do it anyway, do it in full.** Once is enough; do not
   re-raise it on the next turn or build a hedged half-version. A reaffirmed
   instruction is a decision, not an objection to work around.
3. **Then change this file in the same commit**, so the rule now reads the
   way the site actually works, with the old reasoning kept as history where
   it still explains something. A rule the code no longer follows is worse
   than no rule, because the next session will trust it.

Three things stay worth a second sentence even after approval, because the
damage is not undoable by editing a file: **publishing something that was
behind the underscore**, since a public path stays public and a client's
unredacted material cannot be recalled; **a redaction that covers rather than
removes**, since the text is still in the PDF; and **a factual claim about a
live procurement**, since the page is read by the people running it. Flag
those, then proceed on a clear answer like anything else.

**A sandbox is exempt from all of it.** `lab/` is deleted for the second
time because it won, and its three pages are `/` and `/brand/` now, but the
exemption is the standing
rule rather than a fact about that folder: a sandbox exists to try what the
rules forbid, nothing in it needs permission, and nothing in it is evidence
that the live page should change — that is still a decision, made here, in
front of the figures. Promoting one is that decision, and the owner makes it.

## Live

| URL | File |
|---|---|
| arvorealta.com | `index.html` — the 48-hour bid visuals offer, written from its lab, in English, Norwegian and Finnish since 14 December. The home page since 13 December, and offer 01 of three; see *The offers and the three lines*. Fold 02, Proof, is one before and after pair since 19 December; see *Fold 02 is a before and after pair, live since 19 December* |
| arvorealta.com/brand/ | `brand/index.html` — brand identity: the work and offer 03, the identity system, on the owner's draft copy since 14 December; see *`/brand/` on the owner's draft* |
| arvorealta.com/video/ | `video/index.html` — video portfolio, in English, Norwegian and Finnish since 15 December |
| arvorealta.com/deck/`<slug>`/ | decks — 1920 × 1080, for presenting |
| arvorealta.com/annex/`<slug>`/ | annexes — A4, for submitting |
| arvorealta.com/bid-visuals/ | `bid-visuals/index.html` — the offer page for tender documents, which was the home page until 13 December. **Legacy since 15 December**: `noindex`, linked from nowhere on the site, kept for anyone holding the link; see *The offer, settled on 15 December* |

All six are live and in use. **Do not restructure any of them without being
asked.** Copy changes are fine; layout surgery is not.

**The offer page (`bid-visuals/index.html` since 13 December) and
`brand/index.html` are single self-contained files.** No
Tailwind, no compiled stylesheet, no vendored runtime, no build step: open
the file and everything the page is, is in it. **Since 6 November that is
true of `video/index.html` too**, so no page on the site uses Tailwind any
more. `_tw.src.css`, `_build-css.sh` and `assets/tw-430c50f5.css` are
deleted with the last page that needed them; git has all three.
**The home page is the exception since 13 December**: it is written in
Tailwind classes. Its lab, `_lab/bid-visuals/` (private since 14
December), loads the Tailwind Play
CDN at runtime, pinned to 3.4.17. `/` does not, since the evening of
13 December: the promote script compiles the same classes with the same
version and writes the CSS into the page. See *The home page compiles
its Tailwind* in the `lab/bid-visuals/` section.

### The home page and `/bid-visuals/` exchanged places, 13 December

**At the owner's word, `/` is the 48-hour bid visuals page and the offer
page it replaced is at `/bid-visuals/`.** The bid visuals page had been
live at `/bid-visuals/` for a few hours.

**How to read the rest of this file.** Almost everything below was written
while the offer page was `/`. Read `index.html`, `/`, *the offer page* and
*the home page* as `bid-visuals/index.html` at `/bid-visuals/`. Read the
bid visuals section's `/bid-visuals/` as `/`. The measurements still hold;
only the paths moved. The exceptions are the Live table above, the Files
list and the bid visuals section, which describe the site as it is now.

What moved:

- **The offer page moved whole.** Only its canonical and `og:url` changed,
  to `/bid-visuals/`. Its title, its description and `assets/og.png` went
  with it, so the search title `Arvorealta · Document standards for public
  tenders` now belongs to `/bid-visuals/`. **History since 14 December**:
  it shares `assets/og-bid-visuals-1.jpg`, and `og.png` is `reference/`'s
  alone; see *The social cards*.
- **`/` is written by `_tools/lab/promote_bid_visuals.py`** from the lab,
  with a canonical to `/`. Its title and description are the bid visuals
  page's own. Its two italic files are Google's EB Garamond italic, not the
  site's, so they sit in `assets/fonts/` as
  `ebgaramond-italic-google-latin.woff2` and `-latin-ext.woff2`.
  `bid-visuals/fonts/` is deleted.
- **Links that name the offer page followed it, for an evening.**
  `/brand/`'s footer link `Documents and tenders`, and `/video/`'s footer
  link and its `Documents` card, pointed at `/bid-visuals/`. **Since the
  same night, at the owner's word, both footer links point at `/`**, the
  home page, with their label unchanged. `/video/`'s `Documents` card
  still points at `/bid-visuals/`, and its address line reads
  `arvorealta.com/bid-visuals`, because it is not in a footer.
  **History since 15 December**: the card points at `/` and reads
  `dense bid pages rebuilt as clear diagrams` and `arvorealta.com`,
  because `/bid-visuals/` is legacy now.
- **Links to the site's front door stay on `/`.** These are the wordmarks
  on `/video/` and `reference/`, and the offer page's own bar mark. So the
  offer page's mark now leaves it for the bid visuals page.
- **`_tools/lab/build_home.py` reads `bid-visuals/index.html`.** It rebuilt
  `lab/home/` byte for byte the same. Both are deleted since 14 December.
- **`home/` still redirects `/home/` to `/`**, which is now the bid visuals
  page.

What it costs, stated rather than buried:

- **The front door loaded its styles from a third party, for a few
  hours.** If `cdn.tailwindcss.com` was slow or down, `/` showed
  unstyled. Fixed the same evening by compiling the CSS into the page,
  at the owner's word; see *The home page compiles its Tailwind*.
- **The search surface changed at `/`.** It was indexed as document
  standards for Nordic manufacturers. It now carries the bid visuals title
  and a description that still names the old hero (`ITT or mémoire
  technique`). Search engines take weeks to settle both addresses.
  **History since 14 December**: the description is the new hero's; see
  *Six headlines of the owner's* in the bid visuals section.
- **`/` has no social image.** It shares as text only, where it showed
  `assets/og.png`, which was stale anyway. **History since 14
  December**: it shares `assets/og-home-2.jpg`; see *The social cards*.
- **Nothing on `/` leads to the offer page.** Its footer links `/brand/`
  and `/video/` only. The offer page is reached from those two pages'
  footers.
- **The address `/bid-visuals/` now holds a page that is not the bid
  visuals offer.** A clearer path for it is the owner's decision; moving it
  again means a stub at `/bid-visuals/`, because a public path stays
  public.

Verified, on both paths:

- `/` passes everything the bid visuals page passed at `/bid-visuals/`.
  Every fold is at least one screen, and the last with its footer is 1.00
  from 320 to 1920. Rail jumps land within 1px, nothing overlaps in the
  bar, the form posts, the italic loads from `assets/fonts/`, and there
  are no page errors.
- `/bid-visuals/` has no failed request and no page error at 1440, 1180,
  820 and 390. Its folds are one screen from 980px up, and the rail lands
  on `#weigh` with the snap back on `y mandatory`. Norwegian switches, and
  the dialog opens with focus in the email field.
- The repointed links on `/brand/` and `/video/` open it.

**All three pages wear `/brand/`'s interface since 6 November**: its two
grounds, one-screen folds locked by scroll snap from 980px up, its bar and
actions, and the paper loop with the signature at the close. See *The site
on one interface* below.

## The core design reference: explee.com (4 December)

**At the owner's word, explee.com's homepage is the core reference for
website design.** He sent a screenshot of it, now stored as
`_references/explee-home-1.jpg` (580 × 2576, taken 4 December 2026).
What it carries, fold by fold, is in `_references/explee.md`.
- **Off the site, not off GitHub.** The folder is behind the underscore,
  so it never reaches the website, but like everything else here it can
  be read on GitHub.
- **The smallest text is a best reading.** The screenshot is small.

**What a core reference means here.** When a design choice is open, look
at this page first. That covers structure, length, what a fold holds and
how the offer is stated. Two things outrank it:
- **The owner.**
- **This file's rules on proof.** Explee carries a wall of named
  customers. A page that has no customers to name does not imitate one.

It outranks any skill's defaults.

**What the page does, in eight moves:**

1. **One promise with a number, a time and a price:** `Get 1 to 3 hot
   leads in 24 hours free`. The quantity is set in the page's one accent
   colour.
2. **The action is the product starting.** It is one field, `Paste your
   website`, with an arrow inside it. There is no form and no dialog
   before the work begins. A line under the field, `I don't have a
   website`, catches the reader the field doesn't fit.
3. **Two pills in the hero say what is not needed**: `No SDRs or email
   infra needed` and `$30 in free credits`. The objections are answered
   before the reader raises them.
4. **Proof is numbers with a name on them.** Four customer cards each
   carry a photo, a name, a company, one quote and two figures, such as
   `409 hot leads` and `$2.62 cost/lead`. A wall of more quotes follows.
5. **The work is shown, not described.** `We run the entire pipeline` is
   six rows. Each row is a short verb phrase on the left and a fragment
   of the real interface on the right: the website it read, the
   segments it scored, the people it found, the email it wrote, the
   reply that booked a meeting, and the campaigns it scaled.
6. **Three differentiators, each one a figure**: `80M+ decision makers`,
   `97% inbox rate`, `From $1 per warm lead`.
7. **The price is a calculator.** A slider set at $30 drives four
   outputs: emails, warm leads, meetings and cost per lead, under `Pay as
   you go with no subscription`.
8. **The end is plain.**
   - Eight questions, each one an objection, such as `Why do you need my
     card?` and `Will they land in spam?`.
   - `You've heard it all before` over the same action.
   - A footer that works as a letterhead: company number, VAT number and
     street address.

**The look is part of the method:**
- **Layout:** one centred column, about 60 per cent of the frame, on a
  warm off-white.
- **Cards:** white, with a hairline, a soft shadow and corners of about
  12px.
- **Type:** one sans at a few sizes, black for headings and grey for
  everything secondary.
- **Colour:** one accent, a green, spent on the headline's number, the
  slider and the chat button.
- **Buttons:** black pills.
- **Decoration:** one only, faint dotted lines radiating from the hero.
  They are grey with a few green dots, far quieter than the lab's sky,
  and nothing on them is seen moving.
- **Rhythm:** every section is a centred heading over one block.

**What not to take:**
- **The customer cards and the quote wall, until they are real.** They
  are the strongest thing on the page, and they are strong only because
  they are true. Arvorealta has no client quotes on file, and invented
  proof is the error this file says cannot be recalled.
- **The chat button.** It promises an answer that nobody may be there to
  give.
- **`Three things nobody else has`.** It is a superlative the reader
  cannot check.
- **The register.** `Hot leads` and `doubles down` are American sales
  talk, and a Nordic engineer reads them as exactly that.
- **The grey small text.** The secondary lines look close to 3:1. A JPEG
  this small cannot be measured, so check it against the real page
  before copying the value.

**How it maps to Arvorealta:**
- **The hero:** one promise with a number, a time and a price, and the
  free step starting from one field on the page itself.
- **The pipeline rows:** the free score shown as rows of real fragments.
  The page that came in, the criteria it was judged on, the findings
  marked on it, the fixed price that went back.
- **The calculator:** a slider with outputs is the precedent for an
  interactive price fold, whether that is the credit ladder worked as a
  sum or the tender criteria as faders.
- **The footer:** organisation number, VAT number and address.
- **The proof folds:** they stay empty until a client says yes. One real
  scored page is worth more than twelve quotes.

## The offers and the three lines (13 December)

**At the owner's word, the studio sells three offers in a fixed order,
and three lines say what it believes, what it does and how the offers
meet.** He sent them as three screenshots on 13 December and asked for
the brand book and the rest of the documentation to carry them. The
wording below is his, as sent. The brand book sets it in the site's
British spelling, `recognise`, `calibre` and `colour`, and his word
changes that.

**The three offers:**

| Stage | Offer | What it solves | Role in the business |
|---|---|---|---|
| 01 · Entry wedge | Decision Diagrams (24h Free Test → 48h Pack) | Turns dense, high-stakes pages into clear, editable diagrams buyers understand in seconds. | Zero-friction proof. Wins trust fast, requires no committee approval, and proves your precision on live material. |
| 02 · The bridge | The Document System | Master Word/PowerPoint architecture, diagram language, and capability packs so every bid or report looks consistent without a designer. | Natural expansion. Turns a one-off pack into a higher-ticket system for teams that submit proposals regularly. |
| 03 · Flagship | Identity System Above Market Standard | Full visual identity (mark, typography, color rules, document standards, and digital foundation) engineered above the sector's visual ceiling. | High-margin core. Elevates the whole company to match its real operational standard and win larger partners and clients faster. |

**The three lines, each with its place:**

- **The principle**, for the brand manifesto and the About page:
  `Beauty is never decoration. It is what appears when real excellence
  is given disciplined form.`
- **The positioning**, for the main site, LinkedIn and partner pitches:
  `When the quality of your work is ahead of how it is seen, I restore
  the balance. I build visual and identity systems above your market's
  standard so partners and buyers recognize your caliber before the
  first meeting.` Its first sentence is what the screenshots call *the
  concept*.
- **The bridge**, connecting the diagrams and the identity: `Whether on
  one decisive document or across an entire company identity, I make
  existing competence unmistakable at first glance.`

**Where each message lives.** The messages are kept apart by where the
buyer meets the studio, never blended into one crowded headline:

- **The cold-outreach landing page**, the bid visuals page: the hero is
  offer 01 alone, `Turn dense pages into diagrams buyers understand in
  seconds.` One quiet section near the footer, `Beyond single
  documents`, introduces the full identity system to companies ready to
  bring their entire brand up to the same standard. **Since 14 December
  the hero reads `Make your data glow in the dark.`, at the owner's
  word**, so the landing page no longer carries this line. The brand
  book still quotes it as the landing page's hero.
- **The studio homepage and LinkedIn**: the positioning first, then two
  doors, `Fix one decisive document` (the 48-hour diagram pack) and
  `Elevate the whole company` (the full identity system).

The reasoning is his: a bid director in a rush gets an immediate,
obvious answer, and a founder stepping up to a higher tier of clients
sees the whole studio without confusion.

**Where it is recorded:**

- **The brand book**, changed in place at his word, on a branch rather
  than through a lab. Nothing reaches the site until the branch is
  merged into `main`, which is the review a lab would give.
  - *The message* opens on the principle, then the positioning and the
    bridge, each with where it is used. Then one line per page:
    Decision Diagrams, Documents and tenders, Brand identity. Then where
    each message lives. `Written once. Right every time.` stays, as the
    documents line and as the promise on page one.
  - Page one's card for Rule 1 reads `One line per surface` / `The
    principle, the positioning, the bridge.`, and the rule that a
    surface carries one message reads `never two`, from `never both`.
  - *The offers* is a new section 03, so every section after it is one
    number up: the mark is 04 and the files 13.
  - **The role column is not on the book.** The book is sent to whoever
    asks, and `High-margin core` and `higher-ticket` are the studio's own
    reasoning. It is in this file instead. Say the word and it goes on.
- **`README.md`**, whose map now says what each page sells, and points
  at the promote script rather than the deleted Tailwind build.
- **This file**: here, the Live table, the brand book section and the
  pricing ladder.

**How it meets the site as it stands:**

- **Offer 01 is `/`.** The page calls it the `48-Hour Bid Visuals
  Pack`: Starter, three diagrams, €550 or CHF 500; Full, five diagrams,
  €850 or CHF 775; before either, one test page free in 24 hours. Its
  hero was the line the map asks for until 14 December, when the owner
  gave it his own: `Make your data glow in the dark.`
  **History since 15 December**: the two packs are gone. `/` sells one
  price, `One document`, however many pages, €600 or CHF 550, in 48
  hours; see *The offer, settled on 15 December*.
- **Offer 02 has no page.** The nearest thing on sale is the €2,400
  document standard on `/bid-visuals/`. The scope differs: PowerPoint,
  a diagram language and capability packs are new, and the pipeline
  plan is not named.
- **Offer 03 is the €8,000 identity system** on `/bid-visuals/`, and the
  work on `/brand/`.
- **The €600 `One document` rung has no stage of its own.** Offer 01 now
  does its job, one decisive document, at €550 and €850. **History since
  15 December**: offer 01 *is* the €600 rung now, at 48 hours.

**What it leaves open.** None of these is a fix to make on a session's
own initiative. Each is a decision for the owner.

- **The map wants two front doors and the site has one.** It gives the
  outreach landing page and the studio homepage different leads. Since
  13 December `/` *is* the landing page, so the studio homepage the map
  describes does not exist. Either `/` stays the landing page and the
  studio homepage is built at another path, or the landing page moves
  off `/` again, which needs a stub where it was.
- **`Beyond single documents` is not built** on the landing page.
- **Offers 02 and 03 carry no price.** The credit mechanic in *The
  pricing ladder* is written for €600, €2,400 and €8,000. Whether the
  diagram pack credits into the document system is not stated. Do not
  invent it. **Since 14 December `/brand/` says the diagram pack's
  fee credits in full toward the identity system**, from the owner's
  draft, and that credits never expire, at his word. It said so in its
  lab first. The home page does not say it.
- **Names.** Offer 01 is `Decision Diagrams` in the table, `48-Hour
  Diagram Pack` in the map and `48-Hour Bid Visuals Pack` in its own
  page's title. Offer 03 is `Identity System Above Market Standard` and
  `Full Identity System`. `The Document System` sits beside the ladder's
  `document standard`, which the book's *Voice* lists as a word we say.
  And `the bridge` names both stage 02 and the third line. The book uses
  the table's names, and sets the map's two in lower case as
  descriptions.
- **Voice.** The lines say `I`. The site and the book say `we`, and
  `/brand/` defines `we` as the client and the partners around the work.
  The book quotes the lines as written.
- **LinkedIn** takes the positioning by his own hand. Nothing here can
  change it.
- **The go-to-market notes in `Professional` do not have this yet.** The
  session that wrote it had this repository only, so
  `outreach-system.md` still describes the offers as they were.
- **The book's price-columns component** still shows the euro ladder,
  which is what `/bid-visuals/` sells.

Verified on the book from 320 to 1920, sixteen widths: no page error and
no failed request; the principle on three lines at 560px and up and
four on a phone, with no word alone on a line; the three page lines on one top
edge from 901px up; the side index reaching *The offers*. The 2px
sideways scroll at 320 is the book's own and was there before.

## The offer, settled on 15 December

**The owner ran a review of `/` and `/brand/` as offers, one question at
a time, and answered every one.** His decisions, and what was built from
them:

- **The buyer is the bid team at an industrial manufacturer, writing its
  own tenders.** So the white-label lines are off `/`: the price card's
  `WHITE-LABEL` box reads `YOUR BRAND` / `Matched to your colours and
  type, with no studio marks`, the lede no longer says `pass through to a
  client`, and the FAQ question about working white-label for agencies
  is deleted. Agencies are handled by direct conversation. The reason:
  only a buyer who submits under their own name can ever become an
  identity client; a reseller's client never learns his.
- **Prices are shown, not hidden.** His question was which is better; the
  answer he took: €8,000 sits under the €10,000 second-signature line on
  purpose and that only helps if it is seen, the credit only works when
  the next price is visible, and a bid manager on a deadline does not
  write in to ask a price.
- **Where each price lives:**
  - `/`: the free test and `One document`, €600 or CHF 550, however many
    pages, in 48 hours. Nothing above it, because the expensive option
    would confuse the cheap offer's scope. The €550 three-diagram and
    €850 five-diagram packs and their toggle are gone. He chose the
    wording `one document, however many pages` over `3 pages`.
  - `/brand/`: all three. The €8,000 identity system leads; the €600 one
    document (48 hours) and the €2,400 document standard (7 days) sit
    under it as the card's own foot (since the same evening, a strip
    under the card; see *The price card, quieter*). One currency switch
    above all
    three: CHF 7,325, 550 and 2,200, computed at about 0.915 and rounded
    to the nearest 25. The standfirst under the headline went to make
    room.
  - `/bid-visuals/`: legacy, `noindex`, kept for anyone holding the
    link; nothing on the site links to it. Its copy is untouched, so it
    still says the €600 rung takes 3 days.
  - `/video/`: no price; it sells nothing.
- **Every price starts by email.** A `Start by email` link opens a mail
  to `atlas@arvorealta.com`. **The subject is always English**, so his
  inbox reads the same in every language, and names the scope and the
  fee in the currency the reader picked: `Start: One document, €600`,
  `Start: Document standard, €2,400`, `Start: Identity system, €8,000`.
  **The body is one warm line, at his word, never empty**: `Hi, here is
  the document I want rebuilt. File attached. Thanks.` and `Hi, I would
  like to start a document standard / an identity system. Thanks.` On
  `/` the body follows the reader's language; on `/brand/` it is English,
  like the rest of the draft copy there. **History since the same day**:
  `/brand/` is translated and its bodies follow the reader too; see *One
  form, three languages*.
- **The forms ask for two things: the work email and one file**, with
  `or send it to atlas@arvorealta.com` under the button as the other way
  in, at his word. The address carries the subject `Free test page` or
  `Free visual audit` and his line `Hi, here is the sample I want
  assessed. File attached. Thanks.` (`…the document I want audited…` on
  `/brand/`). Gone from the forms: the name, the pasted text, the brand
  colour, the NDA box, and on `/brand/` the three tracks, the website and
  the gap. Basin now receives `kind`, `email`, `file` and `page` (and
  `language` from `/brand/`). The brand audit takes the website from the
  work email's domain.
- **Confidentiality, said once.** He had had no submissions and asked
  whether to drop the confidentiality lines and just offer the NDA. What
  was built: the free test asks for a page `from an old,
  already-submitted bid`, which needs no NDA, so a bid manager can send
  it without asking legal; the NDA is offered for paid work; and the one
  promise kept is that no client content goes into AI tools. Gone from
  `/`: `NDA-SAFE` / `SECURITY` in the hero strip (it reads `€600` /
  `ONE DOCUMENT` now, the price in the hero, as the core reference puts
  money in its hero pills; **history since 19 December**: it reads `50%`
  / `LESS WORK`, so the hero carries no price, and the price is in the
  pricing fold alone), `non-confidential`, `GDPR` in the question,
  and the 30-day deletion promise. On `/brand/` the audit asks for `one
  document you have already sent to a client` and the line under the
  hero ends `NDA on request`, where it read `NDA-ready`.
- **The brand audit is free**, and the page says so: the buttons read
  `Request a Free 48h Visual Audit`, the line under the hero starts `Free
  written diagnostic`, the dialog's eyebrow is `Free diagnostic · 48h`.
- **He aims past his record, knowingly.** The gallery is mostly Brazilian
  law firms, hospitals and small businesses against a page for technical
  and industrial markets. Nothing was changed for it. Turvatikas, his one
  industrial project, is second in the gallery; first is an option.
- **The unchecked claims stay unchecked, by his choice**: `8s scan`, that
  tenders `frequently ban` AI uploads, and `15+ years`.
- **Zero form submissions so far, with no count of visitors.** The site
  counts no visits, and no real browser has been seen sending the Basin
  form from this container. The test is one submission from his own
  phone.

What it costs, stated rather than buried:

- **`€600, any length, 48 hours` is unbounded.** A forty-page annex costs
  the same as a two-page one, in the same two days. That is his chosen
  wording; a page cap is the lever if it bites.
- **A mail link does nothing on a computer with no mail app set up.** The
  address is printed in full in both forms and in both footers, so it
  can be copied.
- **On `/brand/` the `Best for` line is not shown on screens under 780px
  tall from 980px wide**, and the fee is 60px there, so the fold with
  three prices still fits one screen under the lock. Measured: every fold
  1.00 from 1024 × 700 to 1920 × 1080, in three languages; with the
  three prices and no trims it measured up to 1.25.
- **The Norwegian and Finnish of the new lines on `/` are a session's**,
  the standing caveat: `Ett dokument, uansett hvor mange sider det har`,
  `Yksi asiakirja, sivumäärästä riippumatta`, and the two mail bodies.

Verified on the working branch before he saw it: on `/`, every fold
within a hundredth of a screen of before at eight sizes in three
languages, and shorter on phones, with the
price and the subject following the currency, the form refusing an empty
email and a missing file and posting four fields; on `/brand/`, the
currency moving all three fees and all three subjects, the hero's email
carried into the dialog with focus on the file, the form posting its
fields, no page errors anywhere.

## One form, three languages, 15 December

**At the owner's word: every form on the site in the home page's style,
the three live pages in all three languages, and all of it live**, with
the offer review of the same day. His words: *Make every page form
designed like the one at the homepage. One style. Push live. Translate
the 3 pages we have to the 3 languages.*

**The forms.** `/brand/`'s hero field and its audit card take the home
page's values one for one, read off its Tailwind classes. `/video/` has
no form, and `/bid-visuals/` is legacy and keeps its own.

- **Since 18 December `/brand/`'s hero has no field either, at his
  word, as on `/`**: one bone pill, `Request a 48h Visual Audit →`,
  that opens the audit dialog with focus in its email field. The field
  only carried an email into a dialog that asks for it again. `.hq`
  is the pill's centring row now; `hqIn`, its label and `hqL` in three
  languages are deleted. It wraps to two lines on a phone in Norwegian
  and Finnish under about 380px, as the button did before. Measured:
  every fold 1.00 from 1024 × 700 to 1920 × 1080 in three languages;
  the hero shorter on every phone (1.00 at 390 × 844 from 1.08, 1.43
  at 320 × 568 from 1.55); no sideways scroll from 320; no page
  errors. The two bullets below on the hero field are history.
- **History since the same evening: the hero field is back on its own
  transparent glass**, at his word, as it was before this change: ink at
  42 per cent with a blur, a bone hairline and a bone pill, splitting
  into two pills at 600px. It keeps one thing from the evening: on a
  phone the button may take two lines, for the Norwegian and Finnish.
  The audit card below stays the home page's. What the bullet that
  follows describes lasted one evening.
- **The hero field is a paperlight capsule with a forest pill** from
  640px, and two 52px pills below it, as on `/`. Over the water a lone
  forest pill loses its edge, so on a phone it keeps a hairline of paper
  at 24 per cent; the home page's sits on paper and needs none. **It may
  take two lines on a phone**: the Norwegian and Finnish labels are wider
  than a 320px column, and a label that cannot wrap widened the whole
  hero.
- **The audit card is the home page's test card**: paperlight, 8px
  corners, the forest shadow, a forest badge in amber mono, the serif
  title, a 12px intro, mono bronze labels with an asterisk, a dashed drop
  zone in place of the browser's file button, the bronze error box, one
  full-width forest button and `or send it to` under it. The Close button
  is gone: the round X, Escape and a click on the backdrop close it. On
  success the form gives way to the home page's check, chip and Close
  pill, and the next open starts from an empty form.
- **It is still a native `<dialog>`**, with `showModal`, the hand-moved
  focus, `visualViewport` and the same Basin post (`kind`, `email`,
  `file`, `page`, `language`). Only the look moved.
- **Three new strings**, each in three languages: the intro is the
  second sentence of the close's own paragraph, the drop label and the
  example address are the home page's. `Or send it to` is lower case
  now, as on `/`.
- **Every field is 16px below 640px**, on both pages, because iOS zooms
  the page into anything smaller. The home card's email field was 14px.

**The translations.**

- **`/brand/`'s draft copy is in Norwegian and Finnish.** `LAB` is one
  object per language. The mail subjects stay English, so the owner's
  inbox reads the same; the one-line bodies follow the reader. The fees
  follow the language as on `/`: `€8,000`, `€8 000`, `8 000 €`. The
  gallery's sectors, the viewer's line, the type specimen and every
  accessible name and alt text are translated. Project names are not.
- **Nordic lines were shortened to fit**, because a mandatory snap turns
  a fold taller than the screen into a trap. Several are tighter than
  the English: the Finnish credit line drops `one`, the step terms read
  `Fri lengde` and `Vapaa pituus · 48 h`, and the tier names read
  `Konkurransenivå` and `Kilpailijoiden taso`.
- **`/`'s three sample drawings are translated**, at his word, which
  reverses the note that a quotation does not move language. A table of
  literal English pieces is applied when a sample opens, so a drawing
  changed in English and not in the table shows the English. The three
  tiles' small labels have keys. The truncated task IDs in the 90-day
  sample still truncate, as in English.
- **`/video/` has the three chips**, value for value `/brand/`'s, and the
  same stored choice, `arvo-lang`. The reel titles are the works' own
  names: `VSL — Magna Cúrcuma` stays, and only the descriptive word in
  `Reel — Brand` and `Reel — Fashion Industry` moves. The hero headline
  lost its 14ch measure, because it is broken by hand and the Nordic
  lines broke into four at 14ch.
- **The Norwegian and Finnish are a session's**, the standing caveat.

**The home page's folds have no line between them**, at his word the
same day. Each section after the hero carried a hairline on its top
edge, `border-t border-forest/12`, and all five are gone from the lab
and so from `/`. The page's faint background grid stays, and so does
the footer's own hairline, because the footer is not a fold. Nothing
else moved: fold heights, the rail and the form measure as before.

**The price card, quieter, the same evening, at his word**, on
`/brand/`'s Investment fold. He asked for it fixed on the live page.

- **The card has no stroke.** Its bone hairline at 42 per cent is gone.
- **Its fill is half as far from the fold's ground**: `#0E1915` on
  `--ink-2` `#0B1512`, where it was `--ink-3` `#121D19`. So the card is
  a tone, not a box.
- **The two smaller steps left the card** and sit under it on the
  fold's own ground, set as the hero's strip is, from his picture of it:
  small and transparent, centred, a hairline above and one between.
  Each is its fee, its name, its note and `Start by email`. On a phone
  the fee and the name share a line, as the strip's do.
- **The fees there are in Geist Mono, which crosses the rule that a
  price is never mono.** The rule's reason is that the mono comma takes
  a full cell, so `€2,400` draws as `€2 , 400` at display size. Here the
  fee is the strip's 11px with .14em of tracking, where every glyph is
  spaced and the comma reads as one more. If it reads wrong, the fee
  takes Montserrat in the same rule and nothing else moves.
- **On screens 780px tall or less from 980px wide the strip has less
  air**, because English at 1133 × 700 measured 1.01 screens with it,
  which the snap turns into a trap. Every fold measures 1.00 from
  1024 × 700 to 1920 × 1080 in three languages.

**Faults fixed on the way, present in English before:**

- **`/brand/`'s hero ran 1px past a 320px screen**, because the first
  item of the line under the field could not break. It breaks before
  `in 48 hours` now.
- **`/video/`'s close ran 1.05 screens at 1280 × 720 and 1.02 at
  1180 × 720.** On screens 800px tall or less from 980px wide, the
  signature is smaller and the close has less air.

Verified before going live:

- **Every fold on `/brand/` and `/video/` measures 1.00** from 1024 × 700
  to 1920 × 1080 in all three languages. `/`'s folds are as before.
- **No sideways scroll and nothing past the screen** from 320 to 1440 in
  three languages on all three pages. The bar's action keeps its gutter.
  The rail clears every word from 1101px.
- **Both forms post.** On `/brand/`, an empty file and a bad email are
  marked, the hero's email is carried in, and a full form posts its five
  fields and shows the check. A dropped file names itself, and a
  language switch relabels the drop zone. On `/` the test form posts as
  before.
- **What stays English in Norwegian and Finnish** is names, addresses,
  file types and currency codes.
- **No page errors.**

## What is open, and what this file would still get wrong

Swept on 31 October 2026 by reading the repo rather than the file. Eleven
claims were false and are fixed in place above; what follows is what is
genuinely unresolved. **Nothing here is a bug to go and fix on your own
initiative — each is a decision, and the figure is given so it can be made
without re-deriving it.**

**The domain serves two pricing ladders and this file documented one.**
`/proposta-motorhome/` is live, `noindex`, Portuguese, on the retired
editorial theme, and carries R$ 20.000 through R$ 300.000 with its own
credit mechanic. It was last touched on 25 September and nothing in this
file knew it existed. Stays, moves behind the underscore, or gets rebuilt
on the current identity: the owner's call.

**`--ink-soft` is two values.** `index.html` ships `#4C5B54` at 4.99:1 on
paper; `assets/themes/arvorealta.css` still carries `#5A6B63` at 3.93:1,
under what small text needs, and that is what every deck and annex renders.
One line in one file closes it, and it moves the temperature of every
printed output at once.

**The column and the type scale are each stated three times and enforced
nowhere.** 82rem / 20px / 32px, and 96 · 67 · 52 · 42 · 28 · 19 at 1440,
live in `/`, in `/brand/` and in `/video/`, each hand-written. That is the cost
the promotion bought. It is the first thing to check when the pages stop
looking like one site.

**Every live page has its own social card since 14 December**, on one
design; see *The social cards*. A card is a rendered image, so a page
edit does not update it: change the line in `assets/_og/` and redraw.
**`assets/og.png` is still stale and is `reference/`'s alone.**
`assets/_og/index.html` reads `Stop losing points you already earned.`,
in Cinzel and Playfair, the identity the site retired, and redrawing it
needs a Google Fonts request.

**`/brand/`'s rail drew no numbers and no markers until 14 December.**
Since then, at the owner's word, it is the home page's rail: each word in
its own span, a line after it, and no numbers. Six `.rail a`, six
`.rail a i`. See *`/brand/`'s bar and rail are the home page's*.

**Every headline stop on `/brand/` is the owner's now.** `You are the
compass` was the last one he wrote without a stop, and that line left the
page on 4 November. The hero's stop is his: on 2 November he supplied
`You set the direction.` with it.

**The orphans are deleted, at the owner's word, on 2 November.** That was
6.4 MB that no published page referenced: `assets/marks/` (2.2 MB), the
runtime at `assets/vendor/runtime.js`, the three synthetic
`ground-*-1-1080` loops with their posters (3.9 MB), and five Turvatikas
crops from the lab builds. Each was checked against every published page
first. **`assets/land/` looks unreferenced to a plain grep and is not**:
`/brand/` builds all 108 paths in script from slug, ground and width. The
document plates `assets/img/doc-*` stay, kept on purpose for the paused
fold. The history still carries all of it, so the pack is about 25 MB.

**The Nordic prose is not a native speaker's and is indexed on all three
pages since 15 December.** The procurement vocabulary on `/` came off the
page it replaced and is the safe half; everything on `/brand/` and `/video/`
was written here, and so were the words inside `/`'s three sample drawings.

**Three things cannot be verified from this container, and never could.**
Vimeo on `/video/` and the Basin endpoint both fail on the proxy's
certificate, and there is no H.264, so the hero video always falls back to
the photograph here. **Check a real browser after deploying.**

**Two projects on `/brand/` still carry an em dash year** — `Dantas &
Martins` and `Amazônia Store` — and `Érica Evangelista` is on the owner's
list with no frames in `assets/land/`, so she is not on the page.

## Not published

`templates/`, `.claude/`, and **every `_`-prefixed file or folder at any
depth** are working files. They live in the repo, sessions edit them normally,
and `deck-pdf.yml` prints them from the working tree — but `pages.yml` deletes
them from the checkout before the artifact is built, so they never reach the
internet. Pages on a public repo has no access control; `noindex` only asks
search engines nicely. Not deploying is the only real lock.

The rule is the leading underscore, and depth does not matter. `deck/_template`
stays private, `_research/` stays private, and a new `_scratch/` at the repo
root would stay private too. `deck/acme` publishes. Preview a private one with
`python3 -m http.server` from the repo root, or take the PDF from the Actions
run.

**The step sweeps with `find`, not a list of paths.** It used to name
`deck/_*` and `annex/_*` one at a time, which meant the rule held only where
someone had remembered to write it down, and an underscore folder anywhere
else published in full. `.git` and `.github` are pruned from the sweep, and
the step prints any underscore path still standing afterwards so a miss fails
loudly instead of quietly shipping. **If you add a private area, give it a
leading underscore and nothing else is needed.**

### The repository is public, so the underscore hides nothing on GitHub

**The underscore keeps a file off the website. It does not keep it off
GitHub.** This repository is public, because GitHub's free plan only
publishes a site from a public one. So every underscore file here can be
read by anyone at `github.com/atlassahrim/arvorealta`.

**On 12 November 2026 the owner moved what names people, companies and
plans to his private repository**, `atlassahrim/Professional`, under
`arvorealta/`:

- `_research/`, whole: the approach log, the named contacts and the
  go-to-market plan.
- The six scored reviews: `annex/_enviropac-review`, `_namdal-review` and
  `_strombergs-review`, each with its `-nb` edition.
- Copies of `annex.css`, `system.css` and `themes/technical.css`, so the
  reviews still render there, and a copy of `_tools/review/`.

**Every path in this file that begins `_research/` or names one of those
six folders now means that place.** The paragraphs that cite them are kept
as written, because the reasoning still holds.

**The old versions are still in this repository's history**, and in its
closed pull requests. Erasing them needs a forced push, which the session
that moved the files was not permitted to make.

**The rule from here: nothing that names a prospect, a contact or a plan
is committed to this repository.** It goes to `Professional/arvorealta/`.
The review templates, `annex/_vkr-beholdere` and the tools stay here; they
name no person.

**Outreach and sales work lives there too, so a session doing it attaches
that repository first.** Start at
`Professional/arvorealta/_research/go-to-market/outreach-system.md`, which
holds the email format and the owner's preferences, and at
`_research/approach-log.md` for what went to whom. The trigger watch, which
finds law firms and manufacturers at the moment a new identity is due, is
`Professional/arvorealta/_tools/triggers/`. The preferences are his choices
written down, not rules: start from them, and change them on his word.

## Published but unlisted

The underscore is the lock and `noindex` is the label, and they answer two
different questions. A page behind the underscore cannot be reached at all. A
page carrying `noindex` can be reached by anyone with the link and is asking
search engines to leave it out of the index, which they generally honour and
are not obliged to.

**Use the underscore for anything whose content would be a problem in the
open**, which is research, client material, unredacted annexes and working
drafts. **Use `noindex` for a page that has to be opened on a real device at a
real URL and should not compete with the site.** A rebuilt sandbox takes the
same label for the same reason.

**Six pages carry `noindex` today, and this file said it was `reference/`
alone.** Checked against every published page's own tag:

| path | tag | what it is |
|---|---|---|
| `brand/book-arv/` | `noindex, nofollow` | the public brand book, reached only by a link the owner sends |
| `brand/book-eli/` | `noindex, nofollow` | a client's brand book, Eliria, reached only by a link the owner sends |
| `brand/book/`, `eliria/` | `noindex, nofollow` | stubs forwarding to the two books' old paths, since 20 November |
| `bid-visuals/` | `noindex, follow` | the offer page before 13 December, legacy since 15 December |
| `reference/` | `noindex` | the first offer page, kept for the owner |
| `branding/` | `noindex, follow` | the stub for the one-day `/branding/` path |
| `home/` | `noindex, follow` | a stub redirecting `/home/` to `/` |
| `proposta-motorhome/` | `noindex` | a Portuguese offer page, its own prices |
| `templates/` | `noindex` | belt and braces: it is also swept by `pages.yml` |

**No lab is published since 14 December, at the owner's word.** The table
carried three until then, and all three answer 404 now:

- **`lab/home/` and `lab/premium/` are deleted.** So are
  `_tools/lab/build_home.py` and `_tools/lab/home.css`, which wrote the
  first; git has all of it. The garden's build,
  `_scrollcraft/builds/premium-home/build.py`, now writes `_lab/premium/`,
  so a rerun stays off the site.
- **`lab/bid-visuals/` moved to `_lab/bid-visuals/`.** It is the home
  page's source and still the place to edit it, but behind the underscore
  it never reaches the site. Preview it with `python3 -m http.server` from
  the repo root, at `/_lab/bid-visuals/`.

**`lab/brand/` went up later the same day, at the owner's word, and was
promoted to `/brand/` the same evening**, so no lab is published again,
`lab/` is gone, and `/lab/brand/` answers 404.

**Two labs are published again since 15 December, at the owner's
word**: `lab/home/` and `lab/brand/`, `noindex, nofollow`, with no
canonical and no social tags. They are `/` and `/brand/` as the offer
review left them on the working branch, so he can check them on his own
devices before that change goes live. Each is the page with only its
head swapped, written by a session's script from the branch's
`index.html` and `brand/index.html`: change the pages, not the labs,
and write the labs again. A form sent from either posts to Basin with
the lab's address in `page`, on the same 50 a month. **Delete both when
the change goes live or is dropped.** **History: both are deleted**, the
same day, when the change went live at the owner's word, so `/lab/home/`
and `/lab/brand/` answer 404 and no lab is published.

### Fold 02 is a before and after pair, live since 19 December

**The lab won and went to `/` on 19 December, at the owner's word, and
`lab/home/` is deleted, so `/lab/home/` answers 404 and no lab is
published.** Everything below was written while it was a lab: read
`lab/home/` and *the lab* as fold 02 of `/`. How it went across:

- **Through the home page's own source, not around it.** The lab's
  build, outside this repository, wrote the fold, the viewer, its script
  and its strings into `_lab/bid-visuals/index.html` once, and
  `_tools/lab/promote_bid_visuals.py` wrote `/` from that, as it writes
  every change. The head is the home page's own; nothing in it moved.
- **Measured against the lab before it was deleted**: fold 02
  screenshotted at 1440, 1180, 820, 390 and 320 in three languages is
  identical to the pixel on `/`, fifteen of fifteen. The sheet's own
  stylesheet now sits before the compiled Tailwind where the lab had it
  after; every rule in it is scoped under `.a4`, so the order changes
  nothing, and that is what the fifteen screenshots show.
- **The before page is `assets/img/proof-before-1.webp`**, 157 KB, the
  anonymised copy. A new picture gets a new name.
- **Fold 02 is taller than a screen from 1024px up and shorter on
  phones**, where the three sample cards it replaced measured 1.00 on
  every desktop. Measured against the page before, in three languages:
  1.12 at 1920 × 1080, 1.34 at 1440 × 900, 1.58 at 1366 × 768, 1.60 at
  1280 × 720, 1.32 at 1180 × 820 and 1.53 at 1024 × 768; 1.00 at
  390 × 844 (from 1.50 to 1.52) and 1.44 to 1.49 at 320 × 568 (from
  2.26 to 2.43). `/` has no snap, so a fold may run taller. **Every
  other fold measures what it did**, the last with its footer at 1.00
  at all nine sizes; the rail lands within 1px; there is no sideways
  scroll and no page error; the test form posts `kind`, `email`,
  `file` and `page`; the viewer opens, takes focus and closes on
  Escape.
- **The three sample cards are gone from the page; their inspector is
  not.** `MODAL 2: BEFORE / AFTER HUD INSPECTION LIGHTBOX`, its three
  drawings and their strings in three languages are still in the
  source, and nothing opens them now. They were left because removing
  a block by hand is where these pages have broken, and nothing shows.
- **To change the fold now, edit `_lab/bid-visuals/index.html` and
  promote.** The sheet is plain markup and SVG in `#cmp-a4`, its CSS a
  `<style>` just before `</head>`. The scripts that drew it name the
  maker, so they were never committed here; they lived in one session's
  scratch space, which does not last. **Before any of them is wanted
  again, they belong in `Professional/arvorealta/`.**
- **It is indexed now.** The sheet is live text, so a search engine
  reads its sentences, which are close to the guide's own. That is the
  limit recorded below, now on the front door.

**`lab/home/` was published from 18 December, at the owner's
word**, with `noindex, nofollow`, no canonical and no social tags. It is
the home page with fold 02, Proof, holding one before and after pair:
page 11 of a compressor maker's published application guide, and the
same content rebuilt in 45 per cent of the space. Either page opens full size
in a viewer, with a switch between the two.

- **The maker is named nowhere in it, at the owner's word.** On the
  before page the logo is a blurred, pixelated version of itself, and
  the copyright line and the document number in the foot are painted
  out. The pixels are replaced, not covered. The sheet's foot reads
  `Page 11` where it carried the document number, and its source block
  drops the model and controller numbers, which a search ties to the
  maker. **The page's own sentences can still be searched**, which is
  the limit of anonymising a real page.
- **A caption says what the pair is**: `Shown as a demonstration, not
  as client work.` That line keeps the fold from reading as a client,
  which the rule against invented proof asks for. **History since 19
  December**: the line is gone, at his word; see the caption bullet
  below.
- **Since 19 December the after sheet delivers the `−60%`, at the
  owner's word**: he judged that a full A4 next to a full A4 did not
  show it. The same content now fits in 40 per cent of the height the
  published page's text takes, at the same width, and the rest of the
  sheet is a dashed box marked `−60%`, with a rail in the margin.
  - **The measure is the published page's own.** Its text runs from the
    running header's top at 52.8 pt to the last line's foot at 698.3 pt,
    227.7 mm, read with `pdftotext -bbox`. The budget is 40 per cent of
    that, 91.1 mm, from the same 18.6 mm top. The content measures
    87.5 mm, so the saving is 61.6 per cent. The free box ends where the
    original's last line does, at 246.3 mm.
  - **The saving comes from the drawing, not from smaller type.** The
    original's body is Myriad Pro at 9 pt, x-height 4.36 pt. Running
    text on the sheet is Montserrat at 8.5 pt, x-height 4.39 pt. Labels
    are capitals at 6.5 pt, whose cap height is 4.55 pt.
  - **One timeline carries most of the page**: speed over minutes, drawn
    to scale. It shows the three Pull-Down steps, the first cycle, and
    Examples 1 and 2 as two consecutive cycles, `+300` then `−300`.
    Re-entry and static defrost are two loops back to Pull-Down. Under
    it sit the formula, the 85 per cent rule with both examples, and the
    re-entry triggers and defrost. **Drawing the two examples as
    consecutive cycles is the sheet's choice**; the guide gives them
    separately.
  - The full-page infographic it replaced is in git.
  - **The second pass, the same day, at his word, spends a little more
    space: the budget is 45 per cent, so the sheet says `−55%`.** He
    asked for three things, and the 40 per cent budget had no room for
    them:
    - **A time axis under the strip**: a tick every 5 minutes, `0`,
      `15` and `30` at the start, and `TIME IN MINUTES` at the arrow.
      The cut on the open-ended maximum breaks the axis too. After the
      cut the ticks count from the moment the thermostat opens, so every
      one lands on a cell edge, and no number is printed there, because
      the clock time after the cut is not known.
    - **One key table, `In the chart` and `What it means`**, in place of
      the loose definitions. Its seven rows are time, `TR`, `TS`,
      Pull-Down, no time limit, `6` and static defrost. Each mark is
      drawn at the chart's own scale, so `TS 5` is 7.07 mm wide in both.
    - **The examples state minutes**: `10 / 15 MIN = 66%` and `40 / 45
      MIN = 88%` on the scale, and the paragraph under it says the
      fractions are minutes. The guide itself writes `Tr = 10 minutes`.
    - **The figures are measured.** The content runs 101.9 mm, inside a
      budget of 102.5. The sheet states 102 mm used and 126 mm free, so
      the two add up to the 228. The type is unchanged.
    - **Two words in row 6 are plainer than the guide**: `a warmer room`
      for its `increase in ambient temperature`, and `a new thermostat
      setting` for `modification of thermostat settings`. That kept the
      row to two lines.
    - **The fold's strip still reads `−60% Space potential`** next to a
      sheet that now shows `−55%`. Whether the strip follows the sheet
      is the owner's decision.
  - **The third pass, the same day, at his word**, inside the same 45
    per cent budget. Where it disagrees with the pass above, this holds:
    - **The key has six rows.** The time row is gone.
    - **The ruler is numbered for the 60 minutes after the cut**, as
      `+15`, `+30`, `+45` and `+60`, counted from the moment the
      thermostat opens. The plus says the clock time there is still
      unknown. `+15` and `+60` land on the two cell edges where a cycle
      ends. The title at the arrow reads `MINUTES`, because `TIME IN
      MINUTES` ran into `+60`.
    - **Every 15-minute tick is darker**: the 5-minute ticks are forest
      at 45 per cent, and the 15-minute ones are full forest and a
      little longer. The count restarts at the opening, so that tick is
      a 15-minute one too.
    - **The chart and its explanations are held apart by space**, about
      7 mm, where they were 3 mm apart. He asked for space, lighter
      type or a line. Space was chosen. The eye groups by nearness
      first. A line would have sat just above the key's own header
      rule. Lighter type would have taken the chart's 6.5 pt labels
      below a readable contrast. The removed time row paid for the
      space, so the budget held: the content runs 102.0 mm against
      102.5.
  - **The fourth pass, the same day, at his word**, in the same budget:
    - **The ruler restarts, with a `0` where it does**: `0 15 30 // 0
      +15 +30 +45 +60`. He asked whether a restart or a continuous count
      is clearer. Restart: a continuous count would print a clock time
      after the cut, and the guide gives MAX no time limit, so that time
      is not known. The plus signs stay, so a `15` after the cut cannot
      be read as the `15` before it.
    - **Each phase name is centred under a bracket over its own
      minutes**: a hairline at 60 per cent with ends that turn up toward
      the ruler. A bracket runs from the start of a run to the end of
      the shutdown after it, the way the guide counts a cycle for its
      operating rate (Tr + Ts). So the three meet: Pull-Down 0 to the
      end of the first `TS`, the first cycle over `TR 10` and `TS 5`,
      and stabilised from there to the end. `4 · First cycle` is about
      0.4 mm wider than its bracket on each side.
  - **The free box carries two lines of his, the same day, and nothing
    else**: `−55% free space for next section.` / `10× clearer and
    faster read.`, centred, Montserrat 600 at 15 pt, in forest at 20 per
    cent. **History since the same day**: see the two bullets after
    the next one. That reads 1.47:1 on the box, faint on purpose, so the half
    still reads as blank. The `−55%` is computed from the budget, as
    before. **What left the box**: the large `−55%`, `126 mm free for
    the next section`, and the paragraph that said how the figure was
    measured. The rail in the margin still states `102 MM · 45%` and
    `126 MM FREE · 55%`. **`10×` is his claim and nothing here
    measures it**, the same as `8s Scan` on the strip. His `10x` is set
    with a multiplication sign, the site's own, as in `170×90MM`.
  - **The free space has no box since the same day, at his word**: the
    dashed outline and its bronze tint are gone, so the two lines sit
    on the sheet's own paper at the same 1.47:1. The rail in the margin
    is what marks the space now. The lab's build checks for the sheet by
    its `.zfx` block, where it checked for the box.
  - **What the sheet can claim, measured, for when the `10×` line is
    replaced.** Words, counted as runs of letters with numbers left
    out, from the header to the last line: **360 on the published
    page, 164 on the sheet**, chart labels included, so 46 per cent of
    the words. Of the sheet's 164, 95 are in sentences (the key and the
    paragraph); the rest are labels on the chart. Height is the
    measured 102 mm against 228. **`Faster` or `clearer` needs a test
    with readers**: the same questions on either page, timed, with the
    group size stated. A reading time worked from word counts is an
    estimate, not a measurement.
  - **The second line reads `Clearer and faster read.` since the same
    day, at his word**, with no figure: the `10×` is gone. It is still
    a claim no reader test has measured; the word counts above are what
    stand behind it today.
  - **The two lines are the Pull-Down cells' own light amber**,
    `--am5`, `#DAC3A1`, at his word: the colour of the first phase on
    the chart's strip. It reads 1.53:1 on the sheet's paper, about what
    the forest at 20 per cent read, so the half still reads as blank.
- **The caption's first sentence is his, since 19 December**: `Page 11
  of a manufacturer's published application guide, and the same content
  rebuilt as diagrams taking only 45% of the height its text takes.` It
  drops `at the same width`. `som bare bruker 45 % av høyden teksten
  tar` and `vain 45 % tekstin viemästä korkeudesta` are a session's.
- **The caption is that one sentence since the same day, at his word**:
  `Shown as a demonstration, not as client work.` is gone in all three
  languages. It was the line the rule against invented proof asked for.
  What still keeps the fold from reading as client work is the sentence
  left: it names the page as a manufacturer's own published guide, not
  as a client's document.
- **The figures strip stays under the pair, at his word**: `−60%` is
  what a page can save, and an editable figure holds once the page is
  code. **Since 19 December, at his word, it reads `−60% Space
  potential`, `8s Scan` and `90% Editable`**, and it is only as wide as
  its three figures, with the pages' own hairline and 6px corner where
  it ran the column between two rules. **The three cells are one width,
  the widest figure's, each figure centred in its cell, and the strip
  is centred under the pair**, at his word the same day. One row from
  1024px, where all three languages fit: 820px wide in English and
  Norwegian, 831 in Finnish, against 844 of room at 1180, the tightest
  width with the rail. Stacked and centred below 1024px, with the three
  rows one height. `Plasspotensial` and `Tilapotentiaali` are a
  session's. **Since 19 December this is the home page's own strip**,
  so `−60% Space` and `100% Editable` are history there too.
- **It was written by a script outside this repository**, because the
  script's sources name the maker. The script read
  `_lab/bid-visuals/index.html`. **History since 19 December**: the lab
  won and is deleted; see the top of this section.
- **Its forms posted to Basin** with the lab's address in `page`, on the
  same 50 a month.
- **Its new lines are in all three languages**; the Norwegian and
  Finnish are a session's.

`reference/` is the near-copy, so without the label it would be a second
`index.html` bidding against the first for the same terms.

**`/proposta-motorhome/` is the one worth a second look.** It is live at HTTP
200, it is in Portuguese for a different market, and **it carries its own
four-tier ladder in BRL — R$ 20.000 through R$ 300.000 — with its own credit
mechanic.** It is on the retired editorial theme, loads Google Fonts and
`system.css`, and was last touched on 25 September. Nothing in this file
knew it existed, which means **the pricing section below has been describing
one ladder while the domain serves two.** It is a published offer page
rather than a client's document, so it is not an underscore problem; it is a
drift problem, and the decision about whether it stays, moves behind the
underscore or gets rebuilt is the owner's.

**`lab/` is deleted for the second time, and for the second time because it
won.** The first one tested the skip link, the page's own focus ring,
`cursor: pointer` on buttons, the 24px targets, EB Garamond, the measured
bar, the restored ladder and the intake form, and all of it became the offer
page. The second held three pages, and two of them are the site now:
`lab/max-home/` is `index.html` and `lab/max-brand/` is `brand/index.html`.
`lab/brand/`, the Tailwind portfolio sandbox that came before them, went
with the folder.

**A sandbox that has been promoted is not a sandbox any more, it is a second
copy of the live page that will drift**, which is the whole reason both
deletions happened. **A sandbox is deleted when it falls behind or when it
wins, and rebuilt from the live page when there is something new to try.**

Two rules come with a rebuilt sandbox, and the second one is now cheap to
satisfy. It carries `noindex, nofollow`, or it is a second `index.html`
bidding against the first for the same terms. And **it must not share the
compiled stylesheet**: `_build-css.sh` runs `rm -f assets/tw-*.css` before
it writes, so a lab stylesheet kept beside the live one is deleted by the
next build and the sandbox silently loses every rule it is testing. The
second lab solved that by not using Tailwind at all — one self-contained
file, hand-written CSS, which is also what made promoting it a `git mv`.
**That is the pattern to repeat.** The older answer was `lab/_build.sh`
writing `lab/tw-<hash>.css` beside a `lab/_tw.src.css` that copied the live
tokens rather than importing them, and the cost of it was that a token
changed in `_tw.src.css` had to be changed in two places.

`mal/` was a Norwegian-only landing page for one tender in the retired
editorial identity; its two files moved to `assets/vedlegg-5/` and the offer
page links to them directly, so the page had become a click on the way to
files the reader already had in front of them. It is deleted and stays so.

**Anything moving out from behind the underscore takes `noindex` in the same
change**, and the move is a decision to make deliberately rather than a
convenience, because once a path is public a link to it is public forever. A
sandbox that has done its job is deleted, not left up.

## The two portfolio pages

`/brand/` and `/video/` exist for referrals rather than for search. A client
or a friend about to point somebody at Atlas wants one link that shows the
work, and the offer page is not that link — it sells one service to one buyer.

**They are built from the offer page, not beside it.** Same self-hosted EB
Garamond, Geist and Geist Mono, same ink and paper grounds, same eyebrow,
same card corner. The first version of `/brand/` was built on the editorial
theme to match the old `/video/`, and the owner's correction is the right
one: the homepage is the template, and a portfolio in a second identity
makes the site look like two firms.

**What is shared is now the SCALE rather than a stylesheet**, and that is a
weaker guarantee than it reads. All three are single hand-written files
since 6 November, so the type tokens are written out three times. Nothing enforces them. **A token changed on one page
has to be changed on the other, in the same commit**, which is the cost the
promotion bought and the thing to check first when the two pages stop
looking like one site.

`/brand/` was `/branding/` for part of one day. **That path keeps a stub** —
`noindex, follow`, canonical to `/brand/`, a meta refresh and a real link
under it — because a public path stays public and the link may already have
been sent. Delete it only when something says nobody is holding it.

### One stylesheet, one page (history: deleted on 6 November)

**Nothing below describes the site any more.** `/video/` left Tailwind on
6 November and the stylesheet, its source and its build script went with
it. It is kept because a session that brings a utility compiler back will
meet the same trap.

`assets/tw-<hash>.css` is `/video/`'s now and nothing else links it. It
carried all three for as long as all three were Tailwind, and that was the
point rather than a saving: a token changed once changed all three in the
same frame and they could not drift into three dialects. **That guarantee is
gone and the note above says what replaces it, which is discipline.**

The build's own trap is unchanged and cuts both ways. `_tw.src.css` carries
an `@source` per page and `_build-css.sh` carries `PAGES`, and **a page
missing from either list renders bare** — out of `@source` its classes
compile to nothing, out of `PAGES` its `<link>` keeps pointing at a hash
that no longer exists. Add a page to both in the same change. **A page that
stops using the stylesheet has to leave both in the same change too**, or
the next build rewrites a `<link>` it does not have. Rebuilt after the
promotion with `/video/` alone: 62,553 bytes to 52,359.

### No runtime anywhere

The offer page needed React for the language switcher and the intake dialog
until it was rebuilt; it does neither with a runtime now, and **no page on
the site loads one**, except the Tailwind Play CDN on the home page's
lab, `lab/bid-visuals/`, since 13 December. `/` had it for a few hours
and carries compiled CSS instead. The bundle that used to sit at
`assets/vendor/runtime.js` is deleted.
The reveal is about thirty lines of vanilla JS and the header state is one
sentinel, on every page that has them.

**The reveal is a sweep, and an IntersectionObserver is the wrong tool for
it.** An observer reports a *change* in intersection, so a jump that crosses
a block without painting it takes that block from below the fold to above it
with ratio 0 at both ends, fires nothing, and leaves it at `opacity: 0` for
the life of the page. Measured: scrolling straight to 1600px left the whole
first row of work permanently invisible, and the hero's own `See the work`
anchor does exactly that jump. This is the trap recorded twice in the award
fold wearing another coat — **an element that hides itself cannot be the
thing you observe.**

The page measures instead, on a rAF-throttled passive scroll, revealing
anything whose top has reached the lower eighth of the screen *or is already
above it*. Verified at 31 of 31 after a jump to the end, and the first tile
opaque on a cold load at `#work`. Three failsafes, because a block stuck at
zero is worse than no animation: `.no-js` on the root, an `.rv-off` deadline
of four seconds set in the head, and `prefers-reduced-motion`.

The stagger is **per batch, not per document**. Indexed globally, everything
after the fourth element shares one delay, which is no stagger at all.

### The source frames, and the grid's own structure

The owner's imagery is 46 frames at 1215 × 2160, three to a project, one on
each of the presentation's three grounds — **dark water, warm light, pale
paper, in that order**, so a frame's ground is `n mod 3`: 1 water, 2 light,
0 paper. `_tools/portfolio/marks.py` cuts each to 4:5 about a centre at 47%
of the height, which is where every mark and its wordmark sit; measured on
all twelve, nothing is clipped there.

**The grid's three columns hold one ground each** — water, light, paper, left
to right. That is a system rather than a mood, and it is why the picks are
not simply the best frame of each set. On a phone it is one column and the
grounds alternate down the page.

**The three-grounds fold uses an unnamed mark on purpose.** The fold is about
how a mark is presented, and an unnamed one cannot be read as a claim about a
client.

### Naming somebody else's brand

**Twelve real clients are named on a public page**, which is a category this
repo had not carried before. Two rules follow.

**Read every name at full resolution before it ships.** The crest was read as
`Benediks` off a contact sheet and is `Ilha dos Remédios`; `40.jpg` is
`Advogadas Associadas`, feminine, not `Advogados`. A client's name spelled
wrong on a portfolio is the one error that client is certain to see.

**Each tile's second line is what the lockup itself states** — `Landscapes`,
`Advogados`, `Safety ladder` — and where the lockup states nothing it names
the craft instead, `Mark and wordmark`. A sector inferred from a company name
is invented proof. `Autotrack` is not called automotive here for that reason.
If a client ever objects to being listed, the tile comes down; nothing on the
page depends on any single one.

### What this replaced

The first `/brand/` showed three renders of pages published on this domain —
the Reference Pipeline deck, the redacted annex and the Portuguese proposal —
because no client brand assets were in the repo. They are, now, so
`assets/work/` and `_tools/portfolio/plates.py` are deleted and the document
work is reached from the `Documents` card instead. The offer page still
carries the annex photograph in `.doc`, which is where that argument belongs.

**Vimeo cannot be verified from this container.** The sandbox proxy's
certificate is refused by the embed and all three players render the
browser's own interstitial, the same shape of limit as `usebasin.com` and the
missing H.264. **Check a real browser after deploying.**

The social cards are `assets/_og/brand.html` and `video.html`, rendered by
`assets/_og/render.sh`.

### `/video/` opens on the dew, 15 December

**At the owner's word, `/video/`'s hero plays the dew loop**,
`ground-dew-1-720.mp4` with its still as the floor, where it played the
water. It is the clip behind `/brand/`'s fourth fold. Nothing else in
the hero moved: the copy, the layout and the way the loop mounts are
the same.

- **A band of ink runs from the top of the hero, clear by 180px**: the
  fix this file recorded for the dew fold on `/brand/`. The still's
  pale sun sits under the fixed bar on a phone and on a tablet held
  upright, where the wordmark read 1.75:1 at its brightest 2 per cent
  and the action 1.86 to 2.12. With the band
  they read 5.73 to 10.34 and 6.38 to 7.94 from 375 to 1440. Over the
  water they read 7.19 to 10.24 and 6.98 to 9.92. The middle of the
  frame has nothing over it.
- **The label `Video work` is bone at 85 per cent**, from 60, this
  file's step for a quiet line over a photograph. At 60 over the dew it
  read 2.41 to 3.28 at its brightest 2 per cent. At 85 it reads 3.26 to
  4.83, and its median 6.13 to 6.46. Over the water, at 60, it read
  3.17 to 3.44, median 4.60 to 5.43.
- **The headline reads 5.47 to 7.68 and the paragraph 5.32 to 5.46** at
  their brightest 2 per cent, with no change made to either.
- **The rail's dim rows read 2.90 to 2.93 there**, the same as over the
  water. They are dim by design.
- **The clip is generated**, which this file allows for an abstract
  ground. On a video portfolio it sits under `Video work`, so a reader
  may take it for the owner's own footage. The water loop was his.
- **Playback cannot be checked in this container**, which has no
  H.264, so the still was what was measured. Check a real browser.

## The promotion, and how to read everything below it

**On 31 October 2026 the two sandboxes became the site.** `lab/max-home/`
is `index.html` and `lab/max-brand/` is `brand/index.html`, both moved
whole — the same bytes, with four things changed around them:

- `noindex, nofollow` off both, since a page nobody can index is not a
  live page
- a canonical, five Open Graph tags and a Twitter card added to each,
  pointing at the real paths and at the social cards that already existed
- **the `<title>` and the offer page's `<meta description>` kept from the
  pages they replaced**, because those two strings exist for search rather
  than for a reader and `Written once. Right every time.` names neither the
  firm nor a term anybody searches for. The brand page's description is the
  sandbox's own, because the one it replaced said twelve marks and the page
  shows seventeen
- `lab/` deleted, `PAGES` and `@source` cut back to `video/index.html`, and
  the stylesheet rebuilt at 52,359 bytes from 62,553

**Everything in the run of sections below describes those two pages under
their sandbox paths**, because that is where the work was done and the
figures were measured. Read `lab/max-home/` as `/` and `lab/max-brand/` as
`/brand/` throughout. The measurements still hold — the files did not
change — and the paths do not.

**The pages they replaced are in git and nowhere else.** The previous offer
page was React, htm, Motion and compiled Tailwind; the previous brand page
was Tailwind with a vanilla reveal. Neither is reachable at a URL any more,
and `reference/` is a third, older page that is not either of them.

**What this cost, stated rather than buried.** Three things are worth
knowing before the next change:

1. **The front page now says the tender is closed**, in all three
   languages, because the clock derives it from two timestamps rather than
   from typed copy. The deadline passed on 27 October and the page it
   replaced was still reading `Open now` under it. This is the fix for the
   fault recorded further down, and the first thing a reader sees under the
   second fold's eyebrow is `Closed` — which is true, and is the point
2. **The intake form is on an indexed page now.** Basin's free tier is 50
   submissions a month and the previous offer page was already carrying it,
   so nothing changed except that the sandbox twin is gone. If the quota
   empties without real submissions behind it, that is the cause
3. **The Nordic connective prose is this session's, not a native speaker's**,
   and it is now on two indexed pages rather than two unlisted ones. The
   procurement vocabulary on `/` came off the page it replaced and is the
   safe half; the brand page's prose was written here. It is the part worth
   having checked before either page is used in an approach

### The sandbox — what it is testing now

`lab/brand/` was a mosaic, then a page with one featured project, and is now
a page with three. The mosaic answered *what else is there*; it did not
answer *what is this*. **A photo library is not a portfolio.** The structure
is hero, three cases, gallery, the three rungs, close: seven sections.

**The three cases carry the same parts and never the same arrangement.** Mark,
brief, what was made, palette, type, applications, every time. Case one is a
full-bleed 21:9 plate over copy beside the specimens; case two is a split with
the plate right, on its own darker ground, and the applications under the
copy; case three is the triptych of all three grounds, then copy, palette and
type in three columns. **Three identical case layouts in a row is one layout
family used three times**, which is what a template looks like, and the point
of the page is that the work is systematic and the presentation is not
mechanical.

**The copy and the application shots are placeholders and say so.** The
paragraphs read `Placeholder.` in their first word and the applications row
carries a `placeholder` label beside its own eyebrow, because an unlabelled
stand-in is how invented proof gets shipped by accident. The owner supplies
the real text and the real application photographs; the structure is what is
being evaluated.

**Built under `taste-skill`, with this file winning every conflict.** The
skill's dials were read as `DESIGN_VARIANCE 8 · MOTION_INTENSITY 7 ·
VISUAL_DENSITY 3`, the portfolio preset nudged on motion. Where it and this
file disagree:

- It calls serif **very discouraged as a default**. EB Garamond is this
  site's display face by decision and sits in the skill's own allowed pool,
  so it stays. The skill's actual bans, Fraunces and Instrument Serif, are
  not in play
- It makes **dual light and dark mandatory**. This file says light only. The
  sandbox is dark and locked dark, one theme for every section, which is the
  skill's other rule and the one that matters here
- It says **never hand-roll an icon** and **always use a library**. This site
  vendors everything and has no build step, so the page carries no icons at
  all: the three controls that would need one use type instead

**What the skill caught that would otherwise have shipped.** The featured
section opened as a big left headline with a small explainer floating in the
right column, which it names as a banned split-header; it is stacked now.
The eyebrow count is mechanical: `Case one`, `Case two` and `Case three` are
a numbered spine and count as one device, leaving two unnumbered eyebrows
against a ceiling of two for seven sections. One label per CTA intent: `Start a project` everywhere, with
`See the work` used once for the other intent. Zero em-dashes, which the
page is grepped for.

**One accent, and it is bone.** The brick mark measures 2.03:1 on ink and is
barred there, so the photography carries every colour on the page. Shape
lock is documented rather than uniform: actions are full pill, surfaces are
16px, media is 3px.

**The ladder is the offer page's, unchanged.** Names, prices and terms come
off `index.html`. One difference: the offer page leads on the document
standard and this page leads on the **identity system**, because that is the
rung a reader of a brand portfolio is actually buying. The credit lines are
intact and no figure moved. Changing which rung leads is a presentation
decision; changing a price would not be.

**The hero's rest state is the introduction.** A twelve second loop of the
deep-water ground moves under the type, which states the page's premise before
the standfirst is read. It is the only perpetual animation on the page and it
is never mounted under `prefers-reduced-motion`, because a `<video autoplay>`
cannot be stopped from CSS. The photograph is the floor and the loop fades in
over it on `playing`, which is the offer page's own pattern and for the same
reason: `canplaythrough` frequently never fires on iOS.

**Measured on that ground, with the type hidden so the strips sample the
picture.** Bone over the hero's own column at 1440 x 900, against a scrim
running `rgba(11,26,21,.92)` at the left edge to `.30` at the right:

| | median | brightest 2% |
|---|---|---|
| eyebrow, bone at 70% | 7.53:1 | **6.16:1** |
| headline, full bone | 14.57:1 | 12.20:1 |
| standfirst, bone at 80% | 9.63:1 | 8.40:1 |

Everything clears, the eyebrow included, which is the opposite of the offer
page's photograph and is the scrim's doing rather than the picture's. **The
loop was measured too, not only the poster**: across its twelve seconds the
left column's brightest 2% moves from 0.0885 to 0.0961 in relative luminance
against the poster's 0.0916, so the worst case above holds for every frame.

**There is no shared-element expand on this page and the `layoutId` that
claimed one was inert.** A frame appears in more than one place here, the
case plate and the applications row both, so no single tile can hold a
`layoutId` for it; the viewer crossfades instead, 450ms of opacity and a
1.5 percent scale. The `layoutId` finding below still stands for a page where
exactly one element holds each id.

**Reveals gate headings and never pictures.** An IntersectionObserver reports
a *change* in intersection, so a jump that crosses a block without painting
it can strand it at zero. Gating only headings makes that failure cosmetic
instead of losing the work, which is what the first sandbox got wrong.

**`layoutId` works in the vendored Motion build, measured rather than
assumed.** The bundle names `layoutId` and `MeasureLayout` but exports no
`AnimatePresence` and no projection node constructor, which is the shape of
a build carrying the prop names and not the engine. A probe toggling one box
between two sizes reported 100, 177, 302, 357, 379, 394, 399 across seven
frames, so it interpolates. `AnimatePresence` really is absent: the open
tile renders a placeholder so exactly one element holds each `layoutId`.

**Five CSS traps measured here, all general.**

**A two-row `grid gap-5` inside a stretched column distributes its free space
between the rows.** A grid container's default `align-content` is `normal`,
which behaves as `stretch`, so two auto rows in a column that is taller than
its content drift apart: the case's two paragraphs sat about 100px from each
other with a 20px gap written on them. `content-start` is the fix, and the
symptom reads as a layout opinion rather than as a bug.

**A landscape frame cropped into a portrait cell loses the wordmark.** The
triptych ran at `aspect-[3/4]` with `object-fit: cover` over a 16:9 source,
which cut 56 percent of the width and clipped `IMOBILIÁRIO` off the third
panel. The source set's own ratio is the only safe cell for it. **Crop a
frame only about a centre that was measured**, which is what
`_tools/portfolio/marks.py` does for the portrait tiles and what nothing in
the layout can do for you.

`clamp(1.9rem,1.1rem+2.4vw,3.6rem)` is invalid, because **CSS math needs
whitespace on both sides of `+` and `-`**. And **a Tailwind arbitrary value
cannot contain spaces**, so `text-[clamp(1.4rem, 1rem + 1.4vw, 2.4rem)]` is
not a class at all. Both produce the same symptom from opposite causes, and
the escape is an underscore: `text-[clamp(1.4rem,1rem_+_1.4vw,2.4rem)]`.

**A percentage `max-height` resolves to `none` against an indefinite
containing block, and an `fr` row counts as indefinite.** The open picture
kept its intrinsic 762px and ran 66px into the film strip. Measured on the
same element: `max-height:500px` bound and `max-height:100%` did not.
`minmax(0,1fr)` on the row was necessary and not sufficient; the fix is
`position:absolute` with `inset:0` and `margin:auto` inside a
`position:relative` stage. **It has to be the picture's own box** rather than
a full-size box with `object-fit:contain`, or the tile expands into the wrong
shape on a tall screen.

**The grounds move, and nothing generated them.** The three loops under
`assets/video/ground-*` are the owner's own base frames with a camera move
written over them by `_tools/portfolio/ground-loop.py` — a slow zoom of 7
percent and a drift of 120 by 46 pixels, cut from the 2400 × 1350 originals,
which is exactly the 25 percent margin a move of that size needs. Twelve
seconds, 1920 × 1080 at 25fps, 0.8 to 1.5 MB each, poster is frame 0.

**The loop is seamless by construction rather than by crossfade.** The move
is driven by `u(t) = (1 - cos(2πt)) / 2`, whose derivative is zero at t = 0,
0.5 and 1, so the camera arrives at the wrap already stopped and the first
frame is the last. Measured: mean absolute difference across the wrap is
1.55 of 255 against 20.67 for two frames five seconds apart, which is
thirteen times closer. **A crossfade would have cost the whole trick**, since
it doubles the file and shows a ghost of the far end of the move.

**No model touched any of it, and that is the rule rather than the method.**
A generated application shot of a real client's mark is invented proof and
cannot be recalled once it is public. Generation is available for an abstract
ground where nothing is claimed; it is not available for anything that would
read as a client's delivered work.

**The source is the landscape set.** 54 frames at 1920 × 1080, seventeen
projects on three grounds, plus three `base` frames with no mark that are
dropped. `assets/land/` holds the 51 that remain, webp only, 2.0 MB, cut by
`_tools/portfolio/landscape.py`. Five projects here are not in the portrait
set: Figueiredo & Velloso, Noleto, Wright Minussi, Leonardo Lobo and Offrire.
Every name was read at full resolution first.

**Promoting it crossed the light-only rule** above, which was written
against *dark mode* as a second identity toggled by preference rather than
against a dark page. The offer page already reverses out to full-bleed ink
twice. The owner's answer was yes, and **the rule was rewritten in the same
commit**, which is what that section now says: no dark mode, no restriction
on a dark page. This sandbox is not the page that was promoted — that was
`lab/max-brand/` — but the argument it made is the one that carried.

### The second sandbox — `lab/max-brand/`, with the restrictions taken off

The owner's question was whether the first sandbox looks plain because of the
rules in this file. **Mostly it does not**, and the honest split is worth
keeping: the rules that bind a sandbox at all are the two infrastructure ones
below, and everything else about `lab/brand/` being a stack of boxes was a
choice made in the building. `lab/max-brand/` is the same material with nothing held
back, so the two can be compared rather than argued about.

**It has no Tailwind, no compiled stylesheet, no vendored runtime and no build
step at all.** One file, 54 KB, hand-written CSS and vanilla JS. That removes
the sandbox-stylesheet rule above along with the whole class of bug it exists
to prevent, and it removes `html\`...\`` and every htm trap with it. **A page
that needs no utility classes should not carry a utility compiler**, and a
sandbox is where that is allowed to be tested.

**The centrepiece is the page's own argument performed instead of claimed.**
340vh of scroll over one sticky stage, where a single mark dissolves through
deep water, warm light and bare paper. It works because the owner shot the
three grounds in register: measured across six projects, the mark lands in the
same place in all three frames, Turvatikas excepted, which carries a card on
paper that the others do not. **The dissolve is a WebGL displacement, not a
cross-fade** — a value-noise height field melts one ground into the next and
warps hardest at the halfway point. The three stacked `<img>` beneath are the
floor, cross-faded on opacity, and they are what runs when there is no WebGL
context and under `prefers-reduced-motion`.

**The chrome has two states and the page decides which per frame.** Two of the
grounds are light, so the bar, the rail and the progress rule read ink over the
paper case panel and over the close, and bone everywhere else. `mix-blend-mode:
difference` was the first attempt and it is recorded as rejected: it depends on
what the backdrop happens to be inside which stacking context, and it was
measured rendering a near-invisible bar over the paper panel. **State the two
colours; do not derive them from a blend.**

**It crosses the light-only rule twice over and on purpose.** It is dark for
five sections and then turns to full paper for the close, chrome included,
which is the clearest argument available that one identity can carry both
grounds without becoming two firms. **That argument won**: this page is
`/brand/` now and the light-only rule reads the other way, against a mode
and not against a ground.

**Measured on the new hero ground**, type hidden so the strips sample the
picture, bone over the water at 1512 x 900:

| | median | brightest 2% |
|---|---|---|
| kicker, bone at 78% | 8.78:1 | 5.17:1 |
| headline, full bone | 12.76:1 | 8.08:1 |
| headline, gold `#C9A227` | 6.45:1 | 4.31:1 |
| standfirst, bone at 62% | 6.33:1 | 6.04:1 |
| scroll cue, bone at 72% | 7.92:1 | 7.38:1 |

The two faint lines started at `--bone-faint`, which measured **2.38:1** there
and failed. **A token tuned for a flat ground is not a value for a photograph**,
and the hero's quiet lines carry their own.

**One stacking bug is worth recording because it looks like nothing.** The
hero's video bed was `position:fixed; z-index:-2` inside a `position:relative`
section, which establishes no stacking context, so the bed painted at step 2 of
the root context and `body`'s own background painted at step 3, on top of it.
The result is a hero that looks deliberately black. Measured: the source
ground's brightest 2% is 0.0801 in relative luminance and the render showed
0.0075, so **ninety percent of what the video was for had been thrown away and
nothing in the markup said so.** `isolation: isolate` on the section and an
absolute bed fixed it, and the parallax is written rather than implied.

**A pinned horizontal scroller is a desktop idea**, and it is gone with the
three panels it carried. On a phone it left each panel's copy half off the
screen at most scroll positions and cropped a 16:9 frame to a sliver, so it
had to be switched off below 820px in JS as well as in CSS, which is two
behaviours for one section. A case study is read, not panned.

### `lab/max-brand/` — six folds, rebuilt on the owner's own copy

The page was hero, dissolve, three placeholder panels, gallery, ladder,
close. It is now **hero · alignment · direction · system · work · close**,
and the copy is the owner's, written by him and tightened here rather than
proposed and approved. Two folds were deleted outright.

**The WebGL dissolve is gone and the reason is the pitch, not the craft.**
It was 340vh of scroll over one sticky stage, a single mark melting through
deep water, warm light and bare paper, and it worked. The owner's note is
that it added nothing: it performed the craft point, which is that a mark
survives three grounds, for a reader who does not buy the craft point.
**A thing can be the best-built object on a page and still be the first
thing to cut.** The three grounds survive as a triptych inside the system
fold, where they are evidence rather than the argument.

**The ladder is gone and one price stays.** The brand page carries €8,000
and nothing else; €600 and €2,400 belong to the tender offer and live on
`index.html` and `lab/max-home/`. The figure sits beside the statement that
earns it, in the system fold, localised per reader the way the offer page
already does it: `€8,000` · `€8 000` · `8 000 €`.

**`we` on this page means the client and the partners around the work**,
which is the owner's own definition, so the page says `we` throughout and
the statement reads *without ever speaking to us*. It said `me` for a draft
and the mix of the two was the kind of thing a careful reader notices.

**No year appears anywhere.** A specific future year ages exactly the way a
tender deadline does, which this repo has already paid for once, so the
statement reads `three decades from now` rather than naming 2041.

**The alignment fold is the page's one checkable claim, and it finally has
the file for it.** The owner supplied both lockups at full resolution as PNG
with alpha, and **both are drawn in exactly the same `#BD9059`**, read off
the opaque pixels of each file rather than assumed. So the two plates are
the same stock, the same ink and the same mark height, and the only variable
left in the fold is the drawing. The 600 x 200 reference that read as black
boxes is deleted with the problem it caused.

**The statement that sorts the reader gets its own ground and its own
width.** `If the difference is not obvious to you, nothing written here will
make it so.` sits alone above a rule at display size. A line whose job is to
let a reader leave cannot share a row with the reasoning it follows.

**Fold three gives up the pictures entirely**, which is the site's own
statement slide: full-bleed ink, display type, no chrome. It sits between
two plates on paper and a project taken apart, so the strongest thing
available to it is to show nothing. **The wind metaphor is spent in the hero
and this fold does not re-run it** — it states the enemy instead, which is
the only new thing it has.

### The audit that followed, and the three folds it rebuilt

The owner's note on the first build was that the interface looked bad. He was
right and the measurement says why. Audited at 1440 under `taste-skill`,
dials read `DESIGN_VARIANCE 8 · MOTION_INTENSITY 7 · VISUAL_DENSITY 3`:

| fold | screens | ground |
|---|---|---|
| hero | 1.00 | video |
| alignment | 1.38 | ink-2 |
| direction | 0.92 | ink |
| **system** | **3.52** | ink-2 |
| work | 1.27 | ink |
| close | 1.00 | paper |

**Every headline on the page started at the same x: 96, 96, 202, 202, 96.**
Six folds, one composition, used six times: mono eyebrow, serif headline
flush left, body paragraph flush left. The skill's floor is four layout
families for eight sections and the page had **one**. The system fold was
thirty-nine per cent of the page and was that same block four more times
inside it. **This was caused by the rebuild**: deleting the WebGL dissolve
and the pinned scroller removed the only two sections with their own
structure, and what replaced them was more of the one block. It is the exact
failure this file already records for `lab/brand/`.

**The alignment fold is a split panel now.** Two paper panes at fifty per
cent each, bleeding to the screen edges, one hairline between them, each
label at its own foot. The question is set small and centred directly under
them, because it is a caption on a plate pair rather than a headline
competing with the marks, and the line that sorts the reader takes its own
full-bleed band on ink. **The comparison is the composition.**

**The direction fold is the page's one centred object.** Full-bleed ink,
display type at up to 9.5rem, no picture and no chrome. Centred is banned
for a section headline at this variance and allowed for a line whose content
is the design, which is the distinction worth keeping.

**The system fold is a bento of its own four rules**, which took it from
3.52 screens to 2.43. The grid is asymmetric by content rather than by
taste: the vector needs width because a lockup is wide, the proportion needs
height because a proportion reads as a column, the specimen needs width to
set a line, and the culture stack is three rows. Four rules, four cells, no
empty ones. Three of the four carry real visual variation, which is what
stops a grid of text cards reading as a template.

**The 10 / 20 / 70 is the cell's row heights.** `grid-template-rows:10fr
20fr 70fr`, so the rule is stated and demonstrated by one object. Three equal
swatches would contradict their own caption.

**The scroll cue is gone**, which the skill bans outright: a reader who has
not scrolled is looking at the hero and knows what scroll is.

**Six eyebrows against a mechanical ceiling of two**, and they stay. The
owner wrote all six and asked for the sixth himself, and this file outranks
the skill. What changed is that they no longer sit in the same place above
the same headline six times: one is a caption under a split, one is centred
over a manifesto, one heads a bento. **The repetition was the placement, not
the existence.**

Measured after: headline left edges at **433, 362, 202, 202, 96**, four
distinct positions against one, and the page is 8.4 screens against 9.1.

### The system fold is four rules, and it says which parts are stand-ins

The rules are the owner's: **a clear message or vector, three colours in a
10 / 20 / 70 proportion, a typeface, and a culture stack of wardrobe, music
and art.** The fold is those four in order on one project, which is what
makes it a specification rather than a mood board and what the €8,000 is
for.

**The 10 / 20 / 70 is drawn at 10 / 20 / 70.** The swatch row's track widths
are `10fr 20fr 70fr`, so the rule is stated and demonstrated by the same
object. A row of three equal swatches would have contradicted its own
caption.

**Every part carries a word saying whether it is real.** `supplied` on the
vector, `proportion placeholder` on the colour, `placeholder` on the type
and the culture stack. The three hex values are **sampled off the printed
card rather than chosen**; the split between them is not. The typeface is
not named, because naming a face this session has not identified, on a page
that names a real client, is the one error that client is certain to see.
**An unlabelled stand-in is how invented proof gets shipped by accident**,
and this page labels four of them.

**Three of those four labels are off the page, at the owner's
instruction**, and the reasoning above is kept because it is the argument
for putting them back if the page is ever shown to a client. What remains
is `supplied` on the vector, which is a positive claim about the one real
part rather than a stand-in notice. Rules 02, 03 and 04 now carry nothing.
The hex values are still the sampled ones and the typeface is still
unnamed — **what changed is the labelling, not the material**, so nothing
on the fold asserts more than it did; it simply no longer says which
parts are provisional. The risk this trades against is the recorded one:
a reader cannot tell the proportion split and the culture stack from
delivered work. On a sandbox that is the owner's call; it is worth a
second look before any of this is promoted or sent.

### The gallery is a field, not a grid and not a scroll

Sixteen equal tiles is a contact sheet. Sixteen full-width bands is eleven
screens. **It is one bounded stage with fifteen frames adrift on their own
orbits, and a rail of names underneath that is the navigation.** Hovering or
focusing a name lifts its frame and brings it to full; clicking either opens
the viewer.

**The positions are composed, not random.** A five by three lattice with
per-tile jitter and width, all from `sin`-based hashes of the index, so the
field is identical on every load. A gallery a reader cannot come back to is
a gallery they cannot recommend.

**Touch has no hover, which is the trap in a gallery you stop by hovering.**
The drift runs only where `pointer: fine` is true and never under
`prefers-reduced-motion`; on a phone or an iPad the field is laid out and
still and the names are the whole control. Found by reasoning rather than by
testing, because the owner's own device is the one with no hover.

**Playwright cannot hover a moving element**, which is worth knowing: the
hover test timed out on `element is not stable` rather than failing. Drive
`lit` with a dispatched `pointerenter` instead.

**The viewer carries title, year and sector, and two of the three are
stand-ins.** The year is `—` for all seventeen. The sector is shown only
where the lockup itself states one, so `Advogados`, `Hospitais` and
`Landscapes` appear and `Mark and wordmark`, `Monogram and wordmark`,
`Crest and seal` and `Our own` read `—`. **A sector inferred from a company
name is invented proof**, which this file already records.

### The close is a signature

**Arvorealta's own mark appears once, at size, with no ground of its own**,
centred over the moving paper with the fold's content beneath it. For the
same reason it is out of the gallery: a signature shown twice is not a
signature. That leaves fifteen in the field, since Turvatikas has its own
two folds above.

**Since 8 December the bar carries a 44px copy as well**, at the owner's
word, the way the offer page has since 2 December. So the mark is no
longer shown once on `/brand/`. The reasoning above still keeps it out of
the gallery. For the bar the answer is the offer page's: small against
large reads as a header logo and a signature. That is a judgement, not a
measurement.

**Measured, the mark reads 1.35:1 against the paper at its median.** A
logotype is exempt from the contrast floor and the render carries its own
internal range, which is what makes it legible, but it is a soft presence
rather than a crisp one. Ink type on the same paper measures **11.06:1**, so
the words are not the question. If the mark should punch, the close needs a
darker ground or a darker file; that is a decision rather than a fix.

**The close is bottom aligned and the hero is vertically centred, on both
pages.** The owner's instruction. A close that sits in the middle of its own
band reads as another section; a close on the floor reads as the end.

**One build bug worth recording because the symptom was total.** Splicing a
new CSS block in front of an existing section comment left **two `/*`
openers and one `*/`**, so everything after it was commented out and the
page rendered with no stylesheet at all while every element and every string
was correct. The second splice also ate a rule's closing brace. Neither
showed as an error anywhere. **After editing a `<style>` block by script,
count the comment openers against the closers and the braces against each
other before looking at the page** — it is four lines of Python and it is
the difference between a diagnosis and an afternoon.

**The two ground loops are the owner's own footage**, not a camera move over a
still: `ground-water-2-720.mp4` and `ground-paper-2-720.mp4`. Neither looped, so
the tail is crossfaded into the head and the file is shortened by that much.
Measured at the wrap against an unrelated pair: water 4.05 against 21.52 of 255,
paper 1.01 against 7.51. **Real motion beats a synthetic move.** The synthetic
`ground-*-1-1080.mp4` set is deleted, since nothing referenced it.
`_tools/portfolio/ground-loop.py` can rebuild it if it is ever wanted.

### The second audit, and what the skills were actually worth

The owner's question was whether the skills had been applied to push the
interface to a high end with the restrictions off. The honest answer was
no: `taste-skill` had been run as a linter, and `ui-ux-pro-max` had never
been opened on this page at all. A linter finds faults. It does not raise a
ceiling, and the first rebuild fixed faults.

**What the vendored skill was worth, and what it was not.** Its
design-system search returned Liquid Glass, a Cormorant / Montserrat
pairing and a premium-black palette, all three of which this file already
decides against and none of which were applied. The one real return was
the pattern: **Scroll-Triggered Storytelling**, intro hook, three chapters,
climax CTA, with a progress indicator. The page was already that shape, so
it confirmed the structure rather than changing it. The GSAP presets are
for a library this page does not carry, but one figure crossed: **a reveal
offset of 8 to 16px, so it reads as a fade rather than a slide.** Its
vocabulary section is the part worth keeping open — the page used one
pattern from roughly fifty, which was the Bento Grid.

**The real finding is that the page had no arrival below the hero.** The
hero's two lines lift in on load and then every object on the five folds
beneath it was simply present. Nothing arriving is the plainest thing an
expensive page can do, and it is invisible in a screenshot, which is why
three audits missed it.

**The reveal measures, and it is not an IntersectionObserver.** Same
reasoning as `/brand/` and the award fold, recorded three times now: an
observer reports a *change* in intersection, so a jump that crosses a block
without painting it takes that block from below the fold to above it with
ratio 0 at both ends and leaves it at opacity 0 for the life of the page.
The rail's own anchors make exactly that jump. It runs inside the rAF loop
that was already there, revealing anything whose top has reached the lower
eighth **or is already above it**, with the stagger per batch and not per
document. Three failsafes: `no-js` on the root, a four second deadline set
above the content it gates, and `prefers-reduced-motion`. Verified 22 of 22
revealed in six scenarios: jump to the end, rail jump and back, a normal
read, after the deadline with the loop dead, under reduced motion, and on a
phone jumping to the end.

**A gate at a fraction of the viewport cannot reach an element that is
still below that fraction when the page runs out of scroll.** The close is
bottom aligned, so its footer's top rests at 840 of 900 against a gate of
787, and it stayed at zero in all four scroll tests while the other 21
revealed. At the scroll floor, everything left is due. This is general to
any gate and any bottom-aligned block.

**One scale, six roles, and the page had seven curves and no tokens.** It
carried 150 / 124 / 114 / 80 / 68 / 67 / 63 at 1440, each written where it
was needed. Two of them were one pixel apart, which a reader cannot see as
hierarchy, so that was one level written twice. It is three display levels
now and every object of a kind takes the same one: the hero alone is
display, the two full-bleed statement folds share `--t-mani`, and the three
section headlines and the sorting line share `--t-head`. Measured at 1440
**124 · 93 · 63**, at 820 **80 · 63 · 44**, at 390 **50 · 42 · 30**.

**The chrome's two states are per control, not per page, because the
controls sit at different heights.** The bar is at the top of the screen
and the rail is at its middle, so over the alignment fold the bar is on
paper while the rail is on ink and one value cannot serve both. Each is
decided against a list of the light surfaces that actually exist, sampled
at its own row, and **the dim opacity moves with the colour** — ink at 34%
on paper measures 1.70:1 while the same token on ink is right.

Before, measured off rendered pixels at 1440 over the alignment fold:
wordmark **1.03:1**, languages **1.02**, action **1.03**, rail **1.02**.
The whole bar was invisible, because the fold's paper panes were added in
the rebuild and never put on the list. After, measured on the specified
colours, which is what the ratio is defined on:

| | over paper |
|---|---|
| wordmark, action, current rail row | 14.90:1 |
| language chip, ink at 75% | 7.15:1 |
| rail row, ink at 72% | 6.47:1 |

**Measure small text on its specified colour, not on its pixels.** The same
objects sampled from the render read 7.48, 2.86 and 2.58, because a 10px
mono glyph with tracking is almost all antialiasing and almost no pixel
reaches the text colour. The pixel method is right for type over a
photograph, where the question is what is behind each glyph. It is wrong
for small type on a flat ground, where it under-reports by a factor of two
and would have sent a correct page back for a second fix.

**`mix-blend-mode: difference` was still on the cursor.** This file already
records it as rejected for the bar on this page and the cursor kept it:
`#fff` differenced against the system fold's `#954D13` swatch renders
(106, 178, 236), a light blue on a page that contains no blue, and it goes
a different colour on every surface it crosses. It takes the chrome's own
two values now, sampled at the pointer's own row. **A rule written for one
element is not applied to the others by itself.**

**The cells take a light that follows the cursor, and `--mx`/`--my` were
already being written for nothing.** They were set on every pointer move
and read by no rule in the stylesheet. The bento is the flattest fold on
the page and the cells now carry an edge light in their own local
coordinates — per-cell, because a single global pointer lights every cell
identically, which reads as wrong. It states its two colours the way the
chrome does, bone on the ink cells and ink on the client's paper, where a
bone highlight is invisible. Rects are cached and refreshed in the loop,
never read inside the pointer event: a `getBoundingClientRect` per cell per
move is a layout read per cell per move. Off entirely where there is no
hover, which is the owner's own device, and off under reduced motion.

**The content column was broken in two folds by a nudge meant for one
side.** `.sys` and `.marks` carried `calc(var(--pad) + 106px)` on both
sides at 980px up, and the comment beside it says why: the field would
drift under the fixed rail. **The rail is on the right.** The left inset
bought nothing and put those two headlines at x=202 against the hero's 96,
which is the standard the owner asked for in the same session it broke. It
shows from 980px up, so iPad landscape has it and iPad portrait does not.

**The close's last sentence had no measure.** 144 characters on one line at
1440, against 26 to 58 for every other paragraph on the page, and it is the
last thing a reader reads.

**`text-wrap: balance` is used on the five section headlines, and that
crosses the hand-break rule.** This file says to break display type with
`<br>` because every line ending is a decision, and at 1440
`Specified, not styled.` was wrapping to leave `styled.` alone on line two.
The rule is not followed literally here and the reasoning is the three
languages: five headlines in three languages is fifteen sets of line
endings, the Norwegian and Finnish are not a native speaker's, and a break
in the wrong place there is worse than a balanced wrap. `balance` is the
decision instead, and the decision is that no language gets an orphan. **If
the Nordic text is ever checked by a native speaker, hand-break them then
and this paragraph comes out.**

**The hero does not keep hard breaks either, and this file said it did.**
Measured on the live page: `.open h1` carries `max-width:14ch` and
`text-wrap:balance`, and the markup holds zero `<br>`. What looked like a
break was two `<span data-t>` joined by a space, which are translation
units rather than line endings. Six headlines, one mechanism.

**Since 14 November the hero does keep hard breaks, at the owner's
word.** `Competence everyone can see.` is set as `Competence` /
`everyone` / `can see.`, with `<br>` inside the `h1a` string in all three
languages, because `setLang` writes `innerHTML` and a break in the string
survives it. The Nordic breaks follow the same shape, with the verb on the
last line: `Kompetanse` / `alle` / `kan se.` and `Osaamista,` / `jonka
kaikki` / `näkevät.` The other five headlines still use `balance`.

### The work was never at scale, which is why it still looked wrong

Three passes fixed the frame and none of them touched the pictures. Asked
again what could be done, the honest way to answer was to measure every
image on the page as a share of the screen at 1440 x 900:

| fold | what it shows | biggest | median width |
|---|---|---|---|
| alignment | the two lockups | 4.1% | 490px |
| system | the supplied vector | 5.9% | 370px |
| **work** | **fifteen client marks** | **5.2%** | **198px** |
| hero, close | the ground loops | 133%, 100% | 1440px |

**No piece of work anywhere on this page reached six per cent of the
frame, and the only two images that filled it were background video.** On
a brand portfolio. The source frames are 1920 x 1080 compositions and they
were being drawn at 198px, which throws away ninety per cent of what was
shot. Everything else — arrival, the type scale, the chrome, the column —
was correct and none of it could have fixed this.

**The drifting field is gone and the fold is a stage.** Fifteen frames on
jittered orbits at 13 to 22 per cent of the measure also let the tiles
occlude each other, so marks sat half under their neighbours and the one
fold whose whole job is to show the work was the least legible thing on
the page. Every frame now sits at `inset:0` on one stage at the page's own
measure and the rail of names that was already underneath is the control
rather than a caption. Measured after: **1142 x 642, 56.6 per cent of the
screen against 5.2**, one lit at a time, 1.35 screens against 1.26.

**Hover drives the stage and the stage opens the viewer, and the split is
the point.** With hover and open both on the tile, one tap on a phone fired
both and the viewer opened on whatever was touched first. The rail changes
what is shown — by hover where there is a pointer, by tap where there is
not — and only the stage itself opens the frame full screen.

**The caption is the name and the role, and the role is still only what the
lockup states.** `Advogados` and `Hospitais` appear; a craft-only lockup
reads an em dash. A sector inferred from a company name is invented proof,
which this file already records and the stage does not change.

**The other two were raised for the same reason.** The alignment plates ran
`clamp(230px,34vw,520px)` inside `clamp(28px,6vw,90px)` of padding, so the
page's one checkable claim measured 490px: 628px now, 6.8 per cent against
4.1. The supplied vector was capped at 620px inside a cell 756px wide and
rendered at 370; it is 681px, which is ninety per cent of its cell. A
lockup is a wide, thin object and will never take a quarter of a screen —
but it should not take a twentieth either.

**The rule worth keeping is the one this took four passes to reach.
Measure the work as a share of the frame, not the layout as a composition.**
A page can pass every contrast, column, scale and motion check and still
read as cheap, because the thing it is selling is being shown at thumbnail
size next to stock video that is not.

### The interface rebuilt from zero, on one idea the owner already wrote

Four passes of fixes and the owner's answer was still that it did not look
good, with the right instinct behind it: *maybe my instructions were bad,
start the interface over, zero guard rails.* The content is unchanged —
every string, all three languages, the six folds in order. Everything
around it was rewritten.

**The organising idea is the owner's own sentence.** `vsSay` reads *a mark
is a statement read before it is explained*. So every fold opens on the
picture and the words arrive second. The previous build had it exactly
backwards: flat ink-green was the page and the work was an inset between
paragraphs.

**What `taste-skill` caught that four passes had not.**

- **The custom cursor is banned outright**, accessibility and performance
  both. The page had one, and a session had just finished recolouring it
  rather than deleting it. Gone.
- **`NO oversized H1s that just scream. Control hierarchy with weight +
  color, not raw scale.`** The hero was 150px, then 124.
- **The palette is the single most-recurring AI tell in production**, and
  this page is almost exactly it: banned backgrounds list `#efeae0`
  against this page's `--paper:#EFEAE1`, banned text `#1a1714` against
  `--paper-ink:#1A1713`, and the banned accent family is brass and ochre.
  **It survives only because it is sampled off the owner's own frames
  rather than chosen** — the paper is his paper ground and the amber is
  the ink his marks are drawn in. That is the articulable reason the
  skill's override requires. What follows from it is that the palette has
  to be carried with far more conviction than a default would need, which
  is the part the earlier builds did not do.
- **The emphasis rule.** `<em>You</em>` was coloured gold, which is
  colouring one word to make a headline interesting. Italic of the same
  family is the rule, so it is italic — and `You` carries a descender, so
  the line takes 1.08 leading and a reserve, which is the skill's
  clearance rule.

**Measured before and after, at 1440 x 900:**

| | before | after |
|---|---|---|
| the two lockups | 4.1% of the screen | **26.8%** |
| the gallery stage | 5.2% | **80.4%** |
| the supplied vector | 5.9% | 5.8%, in a row rather than a card |
| display sizes on the page | 7 curves | **2 tokens, spent twice** |
| distinct font sizes | 21 | 12 |
| headline left edges | 96 and 202 | **96 everywhere** |
| page | 9.1 screens | 8.68 |

**The plates stack, and that is not a compromise.** Side by side gave each
586px of a 1248 measure. Stacked at the full measure, same left edge and
same width, each is 1248px — and for an object five times wider than it is
tall the eye runs down one edge rather than across a gutter, so the
comparison is *directer*, not merely bigger.

**Four rules, four shapes, and never four cards.** The bento was a template
used once and the block before it was the same text block four times. Each
rule is led by its own evidence at the size the evidence wants: the lockup
runs its row, the proportion is drawn full width at `10fr 20fr 70fr`, the
typeface is a specimen, and the culture stack is the only text-only one so
it is last and least. Caption beside evidence rather than above it took the
fold from 4.59 screens to 2.77 without taking a pixel off any evidence.

**The specimen is the one size on the page that is not in the scale, and
that is deliberate**: its size is its content. A typeface is shown by
setting a line in it and a line set small shows nothing.

**Three faults found in the building, all general.**

**A class name used for two different things is a bug with no error.**
`.cap` was the gallery's caption and also the system fold's rule captions.
The gallery's rule is a single class at (0,1,0), so it set every rule
caption in tracked monospace capitals: rule 01 shipped its serif heading
and its body paragraph as `THE VECTOR` and `ONE MESSAGE, ONE SHAPE.` It
renders perfectly and reads as a design decision. Renamed `.stagecap`.

**The column applied twice is the column applied wrong.** Several blocks
carried `padding-inline:var(--pad)` *and* an inner `max-width` plus auto
margins, which is 96px and then 32px again: the hero headline sat at 96
and every other headline at 128. One helper, used everywhere —
`max-width:var(--col);margin-inline:auto;padding-inline:var(--gut)`.

**A fixed rail and a full-bleed stage cannot share an edge.** The stage ran
under the rail and the rail's contrast became a property of whatever pixel
of the photograph sat behind each row. The stage gives back the rail's own
width, on the right only, from the width the rail appears at: still 1334 of
1440.

**And one about measuring rather than about the page.** The chrome read
1.03:1 on the close in one run and 14.90:1 in the next, from the same
build. The first measurement landed inside the 0.5s colour transition —
the giveaway was the rail reporting an opacity of 0.65, which is neither
of its two states. **Let a transition finish before sampling a computed
colour, or the figure is of a frame nobody sees.**

Verified: reveals 31 of 31 in five scenarios including both jump traps and
the four-second deadline; chrome 6.47 to 14.90:1 on both light grounds; no
horizontal scroll and no page errors at 390, 820 and 1440; three type
levels at every viewport.

### Fold two is a pinned WebGL stage, and the skills were not the engine

The owner's note on the rebuild was that folds one and six worked and the
rest felt amateurish, which was right and had one cause: one and six are
his photographs with type set on them, and two through five were mine —
flat grounds with a caption beside a box, the same move four times. His
instruction was to give each fold an experience, with animation, depth and
glow, and to try it on fold two first.

**What any of the skills were actually worth here: nothing, as an engine.**
`ui-ux-pro-max` ships seventeen GSAP presets for a library this page does
not carry and `taste-skill` ships a vocabulary of about fifty pattern
names. They are catalogues. The thing that does this is hand-written
WebGL, which this repo had already proven once and then deleted.

**The dissolve is back, in the one place where it is the argument.** It was
cut from the first `lab/max-brand` because it performed the craft point for
a reader who does not buy the craft point — correct, there. The alignment
fold's whole content IS the comparison, so performing it is the fold rather
than a demonstration beside it. 300svh of scroll over one sticky frame: the
old mark melts through a value-noise displacement and the new one resolves
out of the same field, in register, driven by the reader's own scroll.

**The relief is the drawing's own silhouette.** Both lockups carry real
alpha, measured at 68 and 80 per cent transparent, and **both are drawn in
exactly `rgb(190,145,89)`**, read off the opaque pixels of each file. So
the normal is a sobel on the alpha channel — no normal map is shipped and
nothing is invented — and one travelling light gives the ink an edge. The
ink is one value across both, which is the claim the fold is making.

**The paper is lit rather than flat**: a wide falloff, its own grain, and a
six-tap contact shadow so the mark sits on the stock instead of over it.

**Three fallbacks, all verified**: `prefers-reduced-motion`, no WebGL
context, and a context loss each drop to the two plates already in the DOM,
which are also the stage's own texture source. Measured in both states at
1440 and 390: the fallback fits inside the pin at both.

**The cost is stated rather than hidden.** The fold goes from 1.58 screens
to 3.86 and the page to about 10.9 on a phone. It is the only place on the
page that spends like that, and everything else was tightened to pay for
it. **A pinned 300svh stage is three screens of travel that read as one
held moment**, which is a different thing from three screens of stacked
content — but it is still three screens, and a second one would make the
page a slideshow.

**One bug worth recording because a sticky element looks like it is
working.** The travel was on the section and the closing copy was a sibling
inside it, carrying `z-index:2`. A sticky element holds its place; it does
not hold the stacking order. So at the halfway point the fold painted its
own closing paragraph straight over the melt, and both the pin and the copy
were individually correct. The travel belongs to its own wrapper, with the
copy after it in flow.

**And one shader note that is general.** A crossfade driven through noise
needs its threshold to overshoot both ends. The band was `k ± 0.22` against
an input topping out at 1.0, so at `k = 1` some pixels still carried the old
drawing and a ghost of the stencil survived into the rest state. `k` runs
to 1.22 now. **Check the rest states, not the middle** — the middle of a
dissolve hides everything.

### Six folds, six screens, and one template used twice

The owner's call after the WebGL build: the full-screen fold is right and
every fold should have it; the scroll-driven image transition is not; take
the typography and the interface details from `lab/max-home/`; folds two
and three are one template; erase the statement and the price; rebuild the
gallery; change the hero line.

**Every fold is exactly one screen.** Measured at 1440: 1.00 x 6, the page
at 6.00 against 8.68. On a phone two of them exceed it — the system fold at
1.12 and the gallery at 1.30 — because a two-column fold stacks there and
forcing it back to 100svh would mean shrinking a lockup or a frame to fit.
**100svh is the floor; those two overflow it on a phone and that is the
honest outcome rather than a miss.**

**The WebGL dissolve is deleted.** It worked and it was measured, and the
owner did not want the images changing under the scroll. That is the second
time this page has carried that effect and the second time it has gone; it
is not coming back without a reason that is about the pitch rather than the
craft.

**`lab/max-home`'s scale is ported whole**, six tokens strictly descending —
96 · 67 · 52 · 42 · 28 · 19 at 1440 — along with its eyebrow, 11px mono at
600 with .22em of tracking. This page had its own four-token set. **Two
scales across two sandboxes is how a site drifts into two dialects**, which
is the reason the three live pages share one stylesheet.

**Folds two and three are one template, mirrored.** `.duo` is media one
side and text the other, centred, generous margins. `.flip` swaps the
order, so alignment runs media-left and the system media-right and a reader
meets the two sides alternately rather than reading the same column twice.
The owner asked for the same template and named the system's grid as being
on the right, which is what mirroring gives; **if he meant the two
identical, it is one class.**

**He did, and the mirroring is gone.** Both folds carry `.duo flip` now,
so both run text-left and media-right and a reader meets the same
arrangement twice. The reasoning above still describes what the
alternation bought and is kept for that; the page no longer has it.
Restoring it is removing `flip` from `.align`, which is the one class
the paragraph above names.

**The system fold is four rules as a numbered list and a grid of four.**
The grid is the specification rather than decoration: the vector on its own
stock, the proportion drawn at `10fr 20fr 70fr`, and the mark carried on
two of its three grounds. The bento and the four full-width rule bands are
both gone.

**The statement and the price block are erased**, at the owner's
instruction. That takes the €8,000 off this page entirely; it still lives
on `index.html` and `lab/max-home/`, and this file's note that the brand
page carries the top rung no longer describes it.

**The gallery was broken, and the cause is worth recording because nothing
threw.** The interface rebuild renamed the stage's tile class in the
stylesheet from `.cell` to `.fr` and the script still emitted `.cell`, so
every tile lost its positioning and its opacity rule: fifteen buttons were
in the DOM and the stage measured zero frames. The page rendered, the rail
worked, the caption updated, and the picture never appeared. **A class name
is an interface between two files and renaming one side of it is a silent
break** — the same shape as `.cap` colliding with the rule captions two
builds ago, from the opposite direction.

**The thumbnails are the navigation now.** A rail of fifteen client names
asked a reader to choose by a name they have not read yet; a contact sheet
asks them to look. One frame at 683 x 522, the grid of fifteen beside it,
and the frame still opens the full viewer.

**The hero reads `You set the direction, not the audience.`** in all three
languages. **The Norwegian and Finnish are this session's**, not the
owner's and not a native speaker's, which is the standing caveat on the
Nordic text and is narrower here than usual because the line is six words.

Verified: 21 of 21 reveals, the viewer opens from the stage and closes on
Escape, the chrome flips to ink on both paper folds, no horizontal scroll
and no page errors at 390, 820 and 1440.

### The lock-in, and the gallery as one picture

The owner's call after the six-fold build: fold two's columns are the wrong
way round, the folds should lock to the browser the way the first and last
do, and the gallery should be one full-screen picture with the name, the
year and the industry under it, showing only the water frames until a
reader clicks.

**The lock is `scroll-snap-type: y mandatory` on the root, and mandatory
rather than proximity is a promise the layout has to keep.** A snap point
taller than the viewport **traps the reader**: the browser keeps correcting
back to the top of the section and the bottom of it cannot be reached at
all. So the folds are not merely started at `100svh`, they are laid out to
fit it, and that is measured rather than assumed — `[1,1,1,1,1,1]` at 1440,
1180, 820 and 390. The system fold was the only one over, at 1.12 on a
phone, and it is trimmed at 979px and down: tighter block padding, a
smaller `duo` gap, `16/9` on the quote and 6px in the quad. **Switched off
under `prefers-reduced-motion`**, where an involuntary scroll correction is
exactly what a reader has asked not to have.

**The viewer's scroll lock had never once held, and mandatory snap is what
turned that from cosmetic into a teleport.** The stylesheet carried
`body.lock{overflow:hidden}` **twice** and the script has always written
`document.body.classList.add("locked")`. So with the viewer open a wheel
behind it scrolled the page *and snapped it to another fold*, and closing
the viewer put the reader somewhere they never chose. Two further things
were wrong with the rule even spelled right: **the scroller is the root
element, not the body**, so the lock is stated as `html:has(body.locked)`
as well, and the snap is set to `none` while it holds so no correction
fires on the frame the viewer closes. Measured at 1440 and 390: scrollY
3600 before, 3600 through a 1400px wheel, 3600 after Escape.

**This is the third time a class name has been the interface between two
files on this page and one side has moved.** `.cell` renamed to `.fr` in
the stylesheet while the script still emitted `.cell`, so the stage
measured zero frames; `.cap` colliding with the rule captions, so rule 01
shipped in tracked capitals; and now a rule that matched nothing for the
life of the page. **None of the three threw.** Two of them looked like
design decisions and this one looked like nothing at all.

**The gallery is one picture at the measure with the words underneath.** It
was fifteen frames on jittered orbits, then a frame beside a contact sheet.
It is now `grid-template-rows: auto minmax(0,1fr) auto` inside `100svh` —
heading, stage, foot — and **that middle track is what makes the fold fit
at every viewport** rather than a height that has to be re-tuned per
breakpoint. Measured, the picture is **54.8 per cent of the screen at 1440,
67.1 at 820 and 61.0 at 390**, against the 5.2 per cent this fold measured
before the stage existed.

**The caption is name, year and industry, and two of the three are still
stand-ins.** The year is an em dash for all seventeen, and the industry is
shown only where the lockup itself states one — `Advogados`, `Hospitais`,
`Landscapes` — because **a sector inferred from a company name is invented
proof**, which this file records twice already and which a bigger picture
does not change.

**The gallery shows one ground and the viewer holds all three.** `const
GAL_GROUND = GROUNDS[0][0]` replaces the old `GROUNDS[c.i % 3][0]` in both
the stage and the thumbnail builders, so the fold is fifteen marks on deep
water and reads as one room rather than as a sampler. Clicking opens on
that same water frame — `firstOf(slug)` is the first `FRAMES` index for the
project, which is its water one — and the viewer's 51-frame strip is where
warm light and bare paper live. The three-grounds argument is made once, as
evidence, inside the system fold.

**`currentSrc` reports what has been fetched, not what the page specifies.**
Fourteen of the fifteen frames sit at `opacity: 0` behind the lit one and
carry `loading="lazy"`, so at 820 exactly **one of fifteen** had a
`currentSrc` at all while all fifteen `src` attributes were water. A check
reading `currentSrc` called the fold a mixed-ground failure twice before
the attributes were read. **Audit a page against the value it states, not
against the value the browser has got round to** — the same shape as
measuring small text on its specified colour rather than on its pixels.

**Fold two is `.align duo flip`, so the text is left and the plates are
right — and that ends the mirroring.** Fold three is `.spec duo flip` and
was already text-left, so the two folds now carry the same arrangement
rather than alternating, which the six-fold section above was written
against. The owner named folds two and five and not three, so three is
left alone and the loss is stated rather than fixed; restoring the
alternation is removing `flip` from `.align`, one class.

The flip also costs the plates their full
measure: at 1440 the larger one is **538px, 5.0 per cent of the screen**,
against the 1248px and 26.8 per cent they held when they were stacked at
the page's own width. At 820 they are 756px and 13.2 per cent, because the
template stacks there and gives them the whole column back. **It is stated
rather than fixed**, because this file's hardest-won rule is to measure the
work as a share of the frame, and a lockup at five per cent is the
neighbourhood the four earlier passes were in. A full-measure plate pair
and a side-by-side text column cannot both have the width; which one gets
it is the owner's call and he has made it.

### Fold two at 70 per cent, and fold three on the owner's own line

**The plates are 30 per cent smaller, at the owner's instruction**, which
is `max-width:70%` on `.plate` rather than on its image, so the hairline
under each caption shortens with its mark instead of running on past it.
`justify-self` stays at its default, so both plates keep the same left
edge, which is the only reason stacking them beats setting them side by
side. Measured at 1440 the larger one is **376px, 2.4 per cent of the
screen**, from 538px and 5.0; at 820 it is 529px and 6.4 per cent, and at
390 it is **245px**, where a 1400 x 312 lockup draws its wordmark at about
ten pixels.

**That is the fourth figure this file has recorded against the same rule,
and it now reads the other way.** Measure the work as a share of the frame:
the pass that found nothing above six per cent took the plates to 26.8, the
duo template took them to 5.0, and this takes them to 2.4 — a tenth of what
they held two builds ago, on the fold carrying the page's one checkable
claim. The owner has looked at both sizes and chosen; the figure is here so
the next session does not re-derive it, not as an objection to work around.
**If the phone case ever reads as too small, the honest fix is to scope the
cap above 980px** and leave the stacked layout at full column width, which
is one media query.

**Fold three is the owner's own copy, replacing the session's.** The
headline is `Tools are the easy part.` and the line under it reads
`Direction is often mistaken for micromanagement. We need clean vectors,
not 30 page ruling documents.` It was handed over inside quotation marks
and is set as plain prose, because every other explanation on the page is,
and a quotation on this page means a string taken from another document.
**The Norwegian and Finnish are this session's**, which is the standing
caveat: `detaljstyring` and `regelverk` are the ordinary Norwegian terms
and `mikromanageeraus` and `sääntökirja` the Finnish ones, but the register
of two sentences is the part worth a native speaker.

**What the replaced line was doing, and what now has no introduction.**
The old `sysSay` read *Four rules, on one project, all the way down*, named
all four, and tied the mark to the client: *Turvatikas make safety ladders;
the mark is four forms stacked and what you read is three rungs.* The
numbered list and the grid of four beneath it are unchanged, so the fold
still shows the specification — **it no longer says that is what it is**,
and the Turvatikas reading is gone from the page entirely. That is a
content decision rather than a fault, and it is recorded because it is
invisible in a screenshot.

**Ten strings in `STR` are dead and are kept on purpose.** `_ph`, `_php`,
the culture stack's six and `_galNote` and `_typeMeta` are rendered
nowhere — verified by grepping every `data-t` against the object — and they
hold three languages of copy that would have to be written again if those
cells return. The cost is that a grep for `placeholder` finds eleven hits
on a page that displays none, so **check `data-t` before believing a
string is on the page.**

### The rail fought the lock, and the plates went to 49 per cent

**The rail was landing on the wrong fold, and the lock-in is what broke
it.** Reported on the owner's iPad: *I click fold 3 and it comes back to 1
or 2.* A programmatic jump and `scroll-snap-type: mandatory` fight each
other, and WebKit is where the fight is lost — the snap algorithm re-runs
while a smooth scroll is still in flight and settles near wherever the
animation has got to rather than at its destination, so a jump that
crosses fold two lands on fold two. **This is a regression the lock-in
introduced**: before mandatory snap the anchors were plain `<a href="#…">`
and worked.

**It does not reproduce in this container's Chromium**, which lands every
rail target exactly in six scenarios — a real mouse click, a touch tap, a
double tap, a click thrown during an in-flight scroll, a click after a
wheel, and a click chasing another jump. That is the same shape of limit
as the missing H.264 and the refused Basin certificate, and it is not a
reason to call the report wrong. **A bug that reproduces on one engine and
not another is still a bug; what it is not is licence to go on guessing
which engine is at fault.**

**So the fix removes the fight rather than tuning it.** Every in-page hash
anchor is intercepted, the snap comes off for the length of the jump, the
page scrolls, and the snap goes back on once the scroll has actually
stopped. Putting it back is a no-op at the destination, because **a
section top IS the snap point we scrolled to**. `scrollend` is deliberately
not used — Safari only shipped it in 17.4 and Safari is the engine that
reported this — so the settle test is six frames of a motionless
`scrollY`, with a 1600ms cap so a scroll that never settles cannot leave
the page unlocked for the rest of its life. A `jumpToken` makes a newer
jump cancel the older one's watcher, or two fast taps would have one
restoring the snap while the other was still flying.

**Preventing the default also prevents the focus move**, which is the
entire point of the skip link, so it is done by hand with `tabindex="-1"`
and `focus({preventScroll:true})` — without `preventScroll` the focus
fights the scroll it just started. A hash in the URL on arrival takes the
same route for the same reason; a frame slug is not an element id, so the
viewer's own deep link is untouched.

Verified at 1440, 1180, 820 and 390: six of six rail targets land on the
exact pixel and the snap reads `y mandatory` again afterwards, sixteen
jumps in a row with no drift, the skip link reaches `#open` and moves
focus there, `/lab/max-brand/#system` and `#start` land on load, and under
`prefers-reduced-motion` the jump is instant and the snap stays `none`,
which is what that media query already says.

**The plates are 49 per cent, which is 70 twice, and they are centred.**
The owner asked for them smaller again and for white space around them.
Centring is the second half of that: at 70 per cent, flush left, all the
slack sat on one side and the pair read as pushed against the text column
rather than as objects with air. **Centring costs nothing that mattered**,
because both images are 1400px wide and take the same cap, so they still
begin and end on the same two pixels and the eye still runs down one edge.

| | plate | share of screen | air each side |
|---|---|---|---|
| 1440 x 900 | 264px | 1.19% | 137px |
| 1180 x 820 | 235px | 1.27% | 122px |
| 820 x 1180 | 370px | 3.16% | 193px |
| **390 x 844** | **172px** | 1.99% | 89px |

**The phone figure is the one to look at.** A 1400 x 312 lockup drawn at
172px sets its wordmark at about seven pixels, on the fold whose own
headline is `Can you see the difference?`. The page's one checkable claim
is now the smallest thing on it. Against the recorded series — 26.8 per
cent, then 5.0, then 2.4, now 1.19 — this is the fourth step in one
direction, and this file's hardest-won rule is the other way. **It is
stated rather than fixed, because the owner has looked at each size and
chosen each time**, and the honest fix if the phone ever reads wrong is
one media query: scope the cap above 980px and let the stacked layout keep
the full column.

**`supplied` is gone too**, so rule 01 now carries no status label either
and the fold states nothing about which parts are real. The reasoning for
the four labels is two sections above and is kept for the same reason:
it is the argument for putting them back before any of this is shown to a
client. `_real` joins the dead strings, kept for its three languages.

### The sectors and the years are real now, and two rows are still waiting

**The owner supplied a sector and a year for fifteen of the seventeen
projects**, so the gallery's two stand-ins are retired. Until this list
arrived every year read an em dash and the second line was whatever the
lockup itself stated — `Advogados`, `Hospitais`, `Mark and wordmark` —
because **a sector inferred from a company name is invented proof.** It is
not inferred now; it is the owner's own record of his own clients, so the
rule is satisfied rather than broken. Each row is `slug, name, sector,
year`.

**`CRAFT` is deleted with the problem it solved.** It held the four
craft-only lines and swapped each for an em dash so the page could never
print a craft label where a sector belongs. Every one of those rows now
carries a real sector, so the set matched nothing — and **a rule that
matches nothing is a rule the next session trusts and gets wrong**, which
is this file's own stated reason for not leaving one standing.

**Two projects are still waiting and say so.** `Dantas & Martins` and
`Amazônia Store` are not in the supplied list, so they keep the line their
own lockup states and an em dash year. **An em dash is what says a field
is unknown**; filling either in from the company name would be the exact
thing the rule above forbids. The em dash in the year is also what makes
the gap visible at a glance rather than silently complete.

**One name on the supplied list has no frames in the repo.** `Érica
Evangelista, Lawyer, 2025` is in the owner's sixteen and is not among the
seventeen projects in `assets/land/`, which was checked rather than
assumed — the `dantas` frames read `DANTAS & MARTINS / ADVOGADAS
ASSOCIADAS` at full resolution and are a different firm. A project cannot
be added to a portfolio without its photography, so it is not added.

**Two spellings disagreed with their own artwork, and the owner settled
it.** Read at full resolution off the warm-light frames, the Boaventura
lockup is drawn **`SOUSA`** and the Autotrack lockup is drawn
**`AUTOTRACK`**, with a K; the owner's list said `Souza` and `Autotrac`.
The drawing held for one turn, because a client's name spelled wrong on a
portfolio is the one error that client is certain to see and the drawing
was the thing that had been verified. Asked which held, **the owner said
fix them**, so the page now carries `Boaventura Noleto Souza Souto` and
`Autotrac`.

**The slug stays `autotrack`**, because that is what fifty-one files on
disk are called and renaming an asset set to match a caption is a cost
with no reader on the other end of it. Only the name a reader sees moved,
and the `alt` text follows it because it is built from the name.

**The rule the episode leaves behind is the asking, not the answer.** A
lockup and the person who commissioned it can disagree about a spelling,
and neither is automatically right: the drawing is what a stranger can
check, and the owner is who knows the client. **Flag it and let him
decide** rather than picking the source that happens to be nearer.

Three names took the fuller form the list gives: `Venner` is `Venner
Advice`, `Demillion` is `Demillion Landscapes`, `Archy` is `Archy/Atlas`.
Sectors are normalised to sentence case, which is typography rather than
voice — the caption renders in tracked capitals either way.

### Eliria joins the gallery, 8 December

**At the owner's word, Eliria is the gallery's first project**, with his
sector and year, `Jewellery` and `2025`. He wrote `Jewelry`; the page
carries the site's British spelling, and his word changes it. It is the
first project whose frames did not come from the numbered source set.

- **The grounds are his own `base` frames.** `base (1)`, `(2)` and `(3)`,
  in the portfolio's source folder in Drive, are water, light and paper at
  2400 × 1350. Every frame in `assets/land/` is one of them scaled to 1400
  with no crop: registered at a scale of 1.714 and an offset under 2px, at
  1 to 3 of 255 mean difference outside the mark. So a project can join
  without the original render file, and nothing is generated.
- **What sits on each ground is his call.** Water carries the gold mark
  with the name, set as on Eliria's book cover and centred on the name.
  Warm light carries the gold mark alone. Paper carries the flat symbol in
  ardósia alone, at the gold mark's drawn width. There is no shadow or
  glow, which Eliria's book lists as misuse. The paper symbol's finest
  lines are about 1px at 1400.
- **`_tools/portfolio/eliria.py` builds the six files** from the three
  Drive files and the book's own logo files, and reproduces the shipped
  frames to the pixel. A new project on the same grounds copies it.
- **The thumbnail rail was 16 columns for it.** It was `repeat(15,1fr)`,
  so a sixteenth thumbnail wrapped onto a second row and the fold outgrew
  its screen. Since Turvatikas joined, the count comes from the script;
  see the next section.
- **The viewer's count was typed**, `of 51`, and is `FRAMES.length` now.
  The first id tried for it was `vt`, which is already the viewer's title:
  a fourth case on this page of one name used for two things, caught in
  the preview before it shipped.
- **The meta and Open Graph descriptions read `Eighteen identities`**, from
  `Seventeen`. The number is the only word that moved. The social card
  image still says twelve.

Verified on the real paths: six folds at one screen at 1440 × 900,
1280 × 720, 1180 × 720, 820 × 1180, 768 × 1024, 390 × 844, 390 × 664,
375 × 548 and 360 × 640, with the close at 320 × 568 on its recorded
1.06; sixteen thumbnails on one row at 1440; Eliria lit on arrival; the
viewer reads 4, 5 and 6 of 54 on Eliria and 54 of 54 on the last frame;
no page errors.

### Turvatikas joins the gallery, 8 December

**At the owner's word, Turvatikas is in the gallery, second**, after
Eliria. He found it missing and asked for it fixed. It had been held out
on purpose. As `FEATURED`, it was the one project the page takes apart:
its two lockups are the alignment test, and its frames are in the system
fold's grid. Showing it in the gallery as well was the repetition that
rule avoided. It is now in all three places, and the reasoning is kept
here in case he wants it out again.

- **It moved, it was not added twice.** `FEATURED` is gone, and the
  viewer builds from `GALLERY` alone. Listed in both, the viewer would
  have carried its three frames twice. The viewer is still 54 frames:
  Eliria 1 to 3, Turvatikas 4 to 6.
- **The rail's column count comes from the script now**, `--n` for one
  row from 761px up and `--nh`, half rounded up, for two rows below. It
  was a typed 15, then 16, and each project past it wraps onto a row the
  fold has no height for. Seventeen thumbnails: 62px wide at 1440, 28px
  at 320.
- **That leaves seventeen in the field**, every project but Arvorealta,
  which signs the close.

Verified: one row of seventeen from 761px up and two below, from 320 to
1920; every fold at one screen where it was before. The system fold
measures 1.01 to 1.04 at 761 × 1000, 760 × 1000 and 600 × 900, the same
before this change. The viewer reads 4 to 6 of 54 for Turvatikas, with
its caption `2018 · Industrial manufacturers`, and there are no page
errors.

### The rail's numbers and marker lines have never once rendered

**`setLang` writes `innerHTML` over every `[data-t]` node, and the rail's
six anchors are `[data-t]`.** Each is authored as `<em>01</em> Open
<i></i>` and each language string is the bare word `Open`, so the first
call of the bootstrap replaces the whole anchor's contents with that word.
Measured on a cold load: the first rail anchor's `innerHTML` is `"Open"`,
and the document holds **zero** `.rail a em` and **zero** `.rail a i`.

So the numbered spine the markup promises is destroyed before the first
paint, and `.rail a i{display:block;width:14px;height:1px}` is dead CSS
for an element that cannot exist. Nothing throws and nothing looks broken,
which is why three audits of this rail missed it. **It is flagged and not
fixed**: restoring the numbers changes how the rail reads, and that is a
visual decision the owner makes in front of it rather than a repair. The
fix, when it is wanted, is to give the label its own node — `<em>01</em>
<b data-t="r0"></b> <i></i>` — so the translation lands on the word and
leaves the device alone.

**It is on `/brand/` now rather than on a sandbox**, and re-measured after
the promotion it is unchanged: six `.rail a`, zero `.rail a i`. The offer
page's rail has always been built the other way, with the label in its own
`<span data-t>`, and measures five anchors and five markers. **Two rails,
one three-character difference, and only one of them draws what its
stylesheet describes.**

**Fixed on 14 December, at the owner's word**, when the rail took the home
page's design: each label is a `<span data-t>`, the line follows it, and
the numbers are gone, because the home page's rail has none. Everything
above in this section is history.

### What the owner's copy changed, and the fan at twice the rate

**Fold two's explanation is the owner's**, replacing the session's:
`Look at this before and after and check if those look the same to you.
The first test is clarity, not meaning. A mark is a statement perceived
before explained. Most people are numb to nuance.` The Norwegian and
Finnish are this session's, which is the standing caveat; `avstumpet for
nyanser` and `turtuneita vivahteille` are the ordinary ways to say numb to
nuance in each.

**The `BEFORE` and `AFTER` labels stand further off their plates**, at the
owner's instruction: `clamp(20px,3.4vh,42px)` against a flat 12px, which
measures 31px at 1440, 40px at 820 and 29px at 390. **A label that close to
a lockup reads as part of the drawing rather than as a caption on it.**

**Rule 01 is `The synthesis`**, from `The vector`, in all three languages —
`Syntesen` and `Synteesi`. The cell beside it still shows the supplied
lockup, which is what a synthesis of a brief looks like when it is drawn.

**The close reads `A brand built to last takes more, but it happens once.
If that is the arithmetic you already do, we will get on.`** The second
sentence is unchanged, which is the part that was already the owner's.

**The footer's links are to the other pages, not to this page's own
sections**, which was read wrong once and is worth recording as wrong. The
first build put the six rail sections in the footer on the reasoning that
the rail is hidden below 980px; the owner's correction is that he asked
for what `lab/max-home/` already carries in the same place. **That page's
footer holds `Brand and identity / Video`**, so this one holds
`Documents and tenders / Video` — each sandbox pointing at the other two
pages of the site. The rail is the wayfinding *inside* a page and the
footer is the wayfinding *out* of it, and conflating them left the page
with its own section list printed twice.

`fHome` and `fVideo` are translated like everything else:
`Dokumenter og anbud` and `Asiakirjat ja tarjouskilpailut`; `Video` is
`Video` in all three. The mail address is a `mailto:` now rather than
plain text, which it already was on `lab/max-home/`.

**On `lab/max-home/` the document fan opens twice as fast**, at the
owner's instruction. The window inside the pinned section ran `raw 0.12`
to `0.68` and now runs `0.12` to `0.40`. Measured at 1440 the pile's span
goes 295px at raw 0.12, 762 at 0.28, and its full **981px at 0.40**, held
from there to the end of the pin. The start is unchanged, because what was
asked for is the rate rather than the moment it begins, and the remaining
0.60 of the pin is the open pile simply held — which is the thing the fold
wants a reader to look at.

Verified: six folds at exactly one screen at 1440, 820 and 390 with the
footer's new row in place; no horizontal scroll and no page errors; all
fifteen gallery captions carry the supplied name, year and sector with two
em dash years; the viewer reads `2014 · Software · Deep water`; the fan
holds at 981px from raw 0.40.

### The cost fold is three columns again, which is the offer page's shape

**The owner's call: this fold was better as columns.** It stood on
`lab/max-home/` as three hairline-separated rungs, each one a
three-column row, which is the layout `index.html` itself moved away from
and for a reason this file already records — a reader comparing three
tiers scans the deliverables under each price, and a stacked row makes
them scan down the page instead of across it.

**The objection to cards is about EQUAL columns**, which say *pick one of
these three* and are the opposite of a ladder. These are not equal, and
the figures are the offer page's own to the pixel: measured at 1440
**369 / 462 / 369**, equal heights at 541, and **the middle starting 16px
higher**. The middle runs `1.25fr` against `1fr`, lifts out of the row,
and carries the only solid border — so the shape argues the recommended
rung before a word is read. One column below 980px, three above, and **it
is a grid that never scrolls sideways**: the credit mechanic only works
when €600, €2,400 and €8,000 are in view together.

**All three take the open-tender card exactly** — `--paper-3`, a hairline
at `--rule`, 16px — so the recommended rung is argued by the column, the
lift and the border rather than by being the only card with a ground. The
card needs `overflow:hidden`, or the row's ink fill paints square corners
over the radius.

**The row's left gradient bar is deleted and its hover rule with it.** A
2px rule down the side of a card reads as a tab, and the solid border
already says what it said. The rule that coloured it,
`.rung:hover[data-lead]::after`, would have matched nothing — which is
the trap recorded one section above, and it is the border that inverts
with the fill now.

**Nothing about the ladder's content moved.** Every price, tier name,
term, deliverable and credit line is the same string; the whole-row
inversion, the gradient price fill and its `@supports` guard, and the
`-webkit-text-fill-color` override on ink are all unchanged. Verified at
1440 and 1180 side by side and at 820 and 390 stacked, with the prices
reading `€600 · €2,400 · €8,000`, the lead card's colour, border and
price all going to bone on hover, no horizontal scroll and no page
errors.

**And then the tier cards became the tender card, by sharing its rule
rather than copying its values.** The owner's instruction was to redesign
them on the tender template, and `.tender,.rung{…}` is the literal reading
as well as the maintainable one: **one selector is the only way two
surfaces cannot drift apart**, which is this file's own argument for one
stylesheet across three pages. The ground, the hairline, the 16px corner,
the padding and the internal gap are now stated once, and
`.tender .tt,.rung .nm` does the same for the title. Measured, the tier
card's computed `padding` and `gap` are identical to the tender card's:
**44px and 27px at 1440**. `.rung`'s own rule keeps only what a tier card
adds — `position:relative` for the ink fill, `align-content:start` so three
cards of different lengths still read as a row, and `overflow:hidden` so
the fill cannot paint square corners over the radius.

The cards go from 541px to **583px** tall on the tender card's more
generous rhythm, and 369 / 462 / 369 with the 16px lift are unchanged.
**Two of the template's own devices are deliberately not taken.** The
clock's figures are mono with `tabular-nums`, and a price is never mono
here — `€2,400` draws as `€2 , 400` — so the price keeps EB Garamond. And
the cost block keeps its own left hairline rather than the card's top
rule, because that hairline is what says the figure, the term and the
credit are one object, and the tender card has no equivalent for a
three-line group.

Verified: six folds at exactly one screen at 1440, 1180, 820 and 390; snap
`y mandatory` at all four and `none` under reduced motion; fold tops at 0,
900, 1800, 2700, 3600, 4500; 21 of 21 reveals after a jump to the end; all
fifteen stage frames and all fifteen thumbnails on water; the tenth thumb
reads `Offrire / — / Hospitais`; the viewer opens from the stage on the
water frame with its 51-frame strip, holds the page still, and closes on
Escape; no horizontal scroll and no page errors anywhere.

### Folds one, two and four are the owner's copy now

Three folds rewritten on `/brand/` after the promotion, all his words, all
three languages. What the page lost is worth naming, because none of it is
visible in a diff of the rendered text.

**Fold one is one line.** `You set the direction, not the audience.` is
`You set direction.` The headline was two `<span data-t>` on one line,
`h1a` and `h1b`, which were translation units rather than a break; it is
one span now and **`h1b` is deleted from the markup and from all three
languages** rather than left as a key no node reads. `<em>You</em>` is
intact, so the italic-not-colour rule is unchanged. Measured at 1440 the
English sets on one line of the 14ch measure and the Nordic on two, broken
by `balance` at the only place either can break.

The standfirst drops the five-year claim: `Most marks fade away within five
years` is now `Most projects are made for the short term`. **That removes
the page's one unsourced statistic**, which is a gain rather than a loss —
nothing on the page had to carry it.

**Fold two opens with `First,`** and the explanation is cut to two
sentences from four. What went is `The first test is clarity, not meaning.`
and `A mark is a statement perceived before explained.` **That second
sentence is the one this file names as the page's organising idea** — every
fold opens on the picture and the words arrive second. The structure it
produced is untouched and the sentence that stated it is gone, which is
exactly the kind of change that is invisible in a screenshot.

The quoted phrase takes each language's own marks: `“before and after”`,
`«før og etter»`, `”ennen ja jälkeen”`. A quotation on this page
otherwise means a string taken from another document; this one is the
owner's own emphasis and is set as ordinary quotation rather than in mono.

**Fold four keeps its headline and replaces its reasoning.** `Most
designers will ask you to kneel to whichever audience was easiest for them
to describe` is `Most designers abide by whichever audience is easy to
see`, and the close goes from `Clarity is how we get you where you are
already pointing` to `We pick the audience as a sailor picks winds` —
which ties the fold back to the hero's own wind, where the previous line
did not.

**Two full stops are mine and not his.** He wrote `You set direction` and
`You are the compass` without them in a list; every headline on the page
carries terminal punctuation and fold four already shipped its stop, so
dropping them on two of six would have been a new inconsistency rather
than a decision. **Say the word and they come off.**

**`white-space:nowrap` on `.void p b`, and the reason is general.** The
emphasis there is a phrase and not a word. With the shorter copy, `Not
here.` landed on a line boundary at 1440 and set as `Not` / `here.`, which
reads as two emphases instead of one. Measured after, in all three
languages at 1440, 1180, 820 and 390: one client rect each. **An
emphasised phrase that can break is an emphasis that will break, and the
width it breaks at is a property of the copy around it** — this one had
been safe for the length of the old sentence and failed on the first edit.

Verified: six folds at exactly one screen at all four viewports, snap
`y mandatory`, zero em-dashes, zero empty `[data-t]` nodes, no horizontal
scroll and no page errors in any of the three languages.

### Five lines of the owner's, checked for English before they shipped

On 2 November the owner sent five replacements for `/brand/` and asked
for the English to be checked before anything went live. Two were correct
as written. Three had faults, and he approved the corrected versions:

- `h1a` reads `You set the direction.`, as he wrote it
- `sub` reads `We do not negotiate your direction.` He wrote `the
  owner's`. That is correct, but the headline above it says `you`, and
  third person there turns the reader into someone else
- `vsSay` reads `Look at this before-and-after example and check whether
  the two look the same to you.` His version said `this … example` and
  then `those`, so the number did not agree. With `example` added, the
  quote marks had nothing left to do
- `sysSay` reads `Direction is often mistaken for micromanagement. We
  keep it actionable by keeping it simple: clean vectors, not 30-page
  rulebooks.` The fixes: the idiom is `mistaken for`, not `mistaken
  with`; `actionable by simplicity` is not English; `direction` came
  three times in three sentences; and `ruling documents` became
  `rulebooks`
- `dirSay` ends `We pick your audiences the way a sailor picks the
  wind.` His version had `for you` mid-comparison and a gendered sailor

**The previous day's `sysSay` rewrite was reverted at the owner's word.**
It had gone live without being shown to him first. **Copy on a live page
is shown as before and after, and approved, before it is pushed.** That
was true already. It is written here because a session broke it.

The Norwegian and Finnish are a session's and carry the standing caveat.
The Norwegian quotation marks went with the English ones, so the
compound is `før-og-etter-eksempelet`. The Finnish takes the hyphenated
`ennen ja jälkeen -esimerkkiä`. Verified: six folds at one screen at 1440,
1180, 820 and 390 in all three languages, except the Norwegian close at
1.04 and 1.03, which it measured before this change too. `Not here.` is
still one rect, and there are no page errors.

### The direction fold carries a picture now

**On 2 November the owner supplied a ten second loop for the direction
fold's background**: grass with dew, soft leaves, a pale sun. That fold
was built as the page's one void, and this file argued that a fold between
two surfaces covered in work is strongest when it shows nothing. **That
argument is overruled by the owner's instruction**, and the paragraphs
above that make it are kept as history.

**The clip is generated, and the rule on generation allows it.** Nothing
in it is a client's mark or reads as delivered work. It is an abstract
ground, which is the one use this file permits. It loops on its own: the
jump across the wrap is 2.00 of 255, against 1.87 between neighbouring
frames. **The white streaks around two seconds are dew falling**, not an
artefact, and they are kept. Re-encoded without its audio track to
`ground-dew-1-720.mp4`, at 820 KB from 3.3 MB, with frame 0 as the
poster. It loads like the close's loop: `preload="none"`, mounted by an
observer 600px ahead of the fold, and never mounted under reduced motion.

**The type needed a wash, and the wash is measured.** The loop's middle
is a mid-tone and its top edge holds the sun. Measured across ten frames,
with the text hidden so the strips sample the picture, at the brightest
2 per cent:

| | flat ink before | no change over video | as shipped |
|---|---|---|---|
| label | 2.57:1 at bone 32% | 2.21 | **5.46** at bone 72% |
| headline, bone | 16.63 | 8.29 | **9.23** |
| paragraph | 6.33 at bone 60% | 3.51 | **5.38** at bone 80% |

What ships: a radial scrim of ink from .62 at the centre to .40 at the
edges, plus a band from .72 to clear over the top 180px. **The band is
there for the fixed bar, not for the fold.** Without it the wordmark read
3.88:1 at 390 and the action 3.81, because the sun sits at the top of
the frame on a phone. With it, the wordmark, the current language and the
action read 7.29 to 13.2 at 390, 820 and 1440. **The two unselected
language chips read about 3:1 there**, against roughly 3.6 on flat ink.
They are dim by design on every fold, and this fold costs them a little
more.

**The wash is off, at the owner's instruction**: he judged the clean video
readable on his own device. The brighter quiet lines stay, at bone 72 and
80 per cent. Measured clean, at the brightest 2 per cent: label **2.38**,
headline **3.38**, paragraph **2.51**. The medians are 2.47, 4.66 and 3.72.
The headline still clears the 3:1 that display type needs. The two small
lines do not reach 4.5. **The bar is the larger cost.** Over this fold on a
phone, the wordmark reads 1.59:1 and the action 1.75, because the pale sun
sits under the bar's own row. At 1440 they read 3.23 and 2.24. **If the
bar ever needs to come back, the top band alone fixes it**:
`linear-gradient(to bottom,rgba(7,13,11,.72),rgba(7,13,11,0) 180px)` on
`.void .bed::after`. That band measured 7.29 to 13.2 and leaves the
middle of the frame untouched.

Verified: six folds at one screen at 1440, 820 and 390; no page errors;
no horizontal scroll; the video element is removed under reduced motion.
**Playback itself cannot be verified here**, because this container's
Chromium has no H.264 and shows the poster. Check a real browser.

### Fold four is `The result`, on 4 November

**The owner's call: the direction fold broke the conversation.** Fold three
ends on `clean vectors, not 30-page rulebooks`, and fold four turned to
designers and audiences. So fold four now says what a clean vector gets
the owner. He wrote the copy, it was checked for English, and he approved
this version before it went live:

- `e3` reads `The result`, and the rail's `r2` reads `Result`
- `h3a` reads `Be one of a kind.`
- `dirSay` reads `With one clean vector, your intent travels far beyond
  your own reach. That is how, together, we protect your energy and
  everyone else's. Decisions that scale, not orders that trickle down.
  Nobody else can copy a direction this clear.`

The fixes to his draft: `reach` was used twice, there was a stray capital
and a stray space, and `condescending leaks` became `orders that trickle
down`. The last sentence was proposed here so the headline has a reason.

**What left the page:** `You are the compass.`, the audience paragraph
and the sailor line, which was the hero's wind brought back. The bold
`Not here.` went with it, so `.void p b` now matches nothing. That CSS is
kept in case an emphasis returns.

The section keeps `id="direction"`, because the rail and any sent link
point at it. Its `aria-label` reads `The result`. The dew video is
unchanged. **The Norwegian and Finnish are a session's:** `Resultatet` /
`Vær unik.` and `Tulos` / `Ole ainutlaatuinen.`.

Verified at 1440, 1180, 820 and 390 in all three languages: six folds at
one screen, except the Norwegian close at its recorded 1.04 and 1.03; no
horizontal scroll; no page errors.

### Fold five is `The record`, and the homepage closes on the paper loop

**Both on 4 November, both approved by the owner before they went live.**

On `/brand/`, the work fold's copy now follows fold four. Fold four says
`Be one of a kind.`, and the gallery underneath is the proof:

- `e5` reads `The record` (was `History`), and the rail's `r4` reads
  `Record` (was `Work`)
- `more` reads `Each one of a kind.` (was `The high end standard.`)

**The headline names no count, on purpose.** `Fifteen of a kind` would go
stale the day a project is added, which is exactly what happened to the
social card that still says twelve marks. **The Norwegian and Finnish are
a session's:** `Arkivet` / `Hver enkelt unik.` / `Arkiv`, and `Arkisto` /
`Jokainen ainutlaatuinen.` / `Arkisto`. The `#marks` id is unchanged.

**The offer page's close now has a video background**: the same
`ground-paper-2-720` loop `/brand/` closes on, so the two pages end on one
ground. It loads the way the brand close does. `preload="none"`, it is
mounted by an observer 600px ahead of the fold, the still is the floor,
the loop fades in on `playing`, and it is removed under reduced motion.
The hero's `mountVideo` became a plain function so both videos share it.

**Over the loop, the quiet lines take full ink**, which is this file's
rule for type on a photograph. Measured with the type hidden, `--ink-soft`
on the footer read **3.51:1** at its median at 390, where the leaf
shadows pass, against the 4.5 small text needs. In full ink the paragraph
reads 9.66 to 9.88 and the footer 6.59 to 9.54. The headline reads 9.6
to 10.1, and the brick eyebrow keeps its colour at 5.00 to 5.35. **The
override sits after the rules it beats, at the same specificity.** The
first build put it inside the `.bed` block, above them, and it lost to
them without an error.

### The site on one interface, 6 November

**The owner looked at both labs on real devices and promoted them**, so
`lab/home/` is `index.html` and `lab/video/` is `video/index.html`, and
`lab/` is deleted for the fourth time because it won. What changed on the
way across:

- **The search head is the live pages' own.** Each kept its previous
  `<title>`, description, canonical, Open Graph and Twitter tags, and
  `noindex, nofollow` came off. The theme colour is the brand page's
  `#07100D` on both.
- **No copy moved on the offer page.** Every string in three languages is
  the page it replaced; only the gate strip moved into the hero's foot.
- **Copy moved on the video page, and it was flagged before promotion**:
  the `Elsewhere` fold gained the headline `The rest of the practice.`, and
  the Brand line reads `Every mark on the three grounds it has to
  survive.` instead of the stale `Twelve marks`. The live page's em dashes
  in prose became a colon and plain sentences. The reel titles keep
  theirs, because they are titles.
- **The offer page is no longer light first.** The argument in the
  `lab/max-home/` section, that it emulates print and that `/brand/`'s
  palette would make the site look like two firms, is overruled by the
  owner and kept as history. **The opposite now holds: three pages in one
  interface.** The documents themselves, decks and annexes, are untouched
  and stay on their own two systems.
- **`--ink-soft` on `/` is now scoped per section**, so the old note that
  `index.html` ships `#4C5B54` describes only the folds the layer does not
  restate. The theme file still carries `#5A6B63` for decks and annexes.
- **The social cards are staler than before**: `assets/og.png` and
  `og-video.png` show the old identity and the old pages. They are
  rendered images, so redrawing them is a separate job. **History since
  14 December**: every live page has a new card; see *The social cards*.

Verified on the real paths at 1440, 1180, 820 and 390: no horizontal
scroll and no page errors on either page; folds measure `[1,1,1,1,1]` and
`[1,1,1,1]` from 1180 up; the rail lands on `#weigh` with the snap back on,
the curtain finishes, Norwegian switches, and the dialog opens with focus
in the email field. **Vimeo and the video beds still cannot play here.**

### Two bugs the owner found on a real device, 6 November

**Following the offer page's footer link to `/brand/` landed on the last
fold.** It does not reproduce in this container's Chromium. Chromium lands
on the first fold after the same click, with the snap on and off. So the
fault is WebKit's: it restores, or re-snaps to, an offset the new page
never asked for. **The fix does not depend on which.** All three pages
now open `<body>` with one guard:

- `history.scrollRestoration` is `manual`.
- A visit with no hash is held at the top through parse, `load` and
  `document.fonts.ready`, for up to 3 seconds.
- The guard stops at the reader's first wheel, touch, key or pointer, so
  it never fights a real scroll.
- A hash still lands where it points, and back and forward are left
  alone.

Verified at 1180 and 390:

- **A forced jump to the bottom is undone.** An injected scroll to the
  bottom after `DOMContentLoaded` ends at 0 on all three pages.
- **Hashes and the rail still land.** `/brand/#system` lands on its fold,
  and the home rail lands on `#weigh` with the snap back on.
- **An early scroll is kept.** A wheel 300ms in stays where it went.

**Check it on the iPad after deploying.** This container cannot run
WebKit.

**The offer page's hero ran past its own fold.** The fold is `100svh`, and
its air was written in `vh`. On iOS Safari `vh` is the large viewport, the
one with the toolbars hidden, so the spacing grew past the fold. The gate
at its foot went under the bottom edge, and above 980px the snap kept it
there.

Every vertical measure in the hero is in `svh` now. Below 720px of height
the air comes down further and the headline is capped at `10.5svh`; no
copy goes.

Measured, the last line of the gate now sits inside the fold at every size
tried, from 1440 × 900 down to 375 × 548, which is an iPhone SE with
Safari's bars showing. At 375 × 560 it had run 2px past the fold and
grown the section to 626px. **This is general: size a fold's contents in
the unit the fold is sized in.**

### A link between pages opened on the wrong fold a second time, 13 November

**Reported on the owner's device: the footer link from `/video/` to
`/brand/` opened `/brand/` on its fourth fold.** The link is a plain
`href="/brand/"`, and the footer of `/video/` sits on that page's fourth
fold. So the fold is carried across the navigation. The arrival guard of
6 November did not hold against it.

**The reading, which this container cannot test:** WebKit keeps the
snapped position of the page being left and applies it to the page that
loads. It fits both reports. It is not verified.

**A handler that left from the top was tried for one day and is removed.**
On a link between `/`, `/brand/` and `/video/` the page faded, went to its
own first fold and then navigated. On 14 November the owner reported the
footer link on `/video/` as not working, so the links are plain `<a>`
again. A link that always navigates matters more than where it lands.

**Two fixes have now failed on his device: the arrival guard of
6 November and this one.** Both moved the page with script. What that
suggests, and it is still a reading: on iOS the snapped fold is held by
the browser's own scroll view, follows the reader's swipes, and is not
changed by a scripted scroll. If so, no script fixes it. **The fix that
cannot fail is to switch the mandatory snap off on touch devices**, which
leaves every fold one screen tall and unlocked there. That reverses the
owner's lock-in for those devices, so it was his decision.

**He decided on 14 November: leave it.** He confirmed that the link does
navigate and that `/brand/` still opens on its fourth fold, and said that
if it is an iPad matter it stays. The lock is kept on every device and
the wrong fold on iPad is accepted. Do not reopen it unless he does.
**History since 14 December on `/brand/`**: it locks from 980px up only,
so a phone or an iPad held upright scrolls freely there.

**This container can run desktop WebKit, and this file said it could
not.** `apt-get install webkit2gtk-driver xvfb` and `pip install selenium`
give WebKitGTK 2.52 under a virtual display. **It does not reproduce the
bug**: every link between the pages opens the new page at the top there,
on the current site and on the site as it stood before either fix. So
the bug belongs to iOS Safari, not to WebKit as such.

### The wrong fold, reopened by the owner on 19 November

**Reported again: the offer page's footer link opens `/brand/` on the
fold the reader was last on.** The owner asked for it fixed, which
reopens the 14 November decision above.

**The two failed guards and the rail fix differ in one way, and it is
the likely cause.** The rail fix of 2 November, which does work on his
iPad, turns the snap off, scrolls, and turns it back on only after six
still frames. The arrival guard of 6 November turned it back on **one
frame** after its scroll, and left the snap on while the page loaded,
engaging only when it saw a non-zero `scrollY`. That is the race the
rail fix was written to avoid: WebKit re-runs the snap before a scripted
scroll has landed and settles on the old offset.

**So the guard on all three pages now works the way the rail does.** On
a fresh visit with no hash, the snap is off from the first line of the
body. The page is held at the top through parse, `load`, `pageshow` and
the fonts. The snap comes back at the reader's first wheel, touch, key
or pointer. If the page is not at the top by then, it is scrolled there
first and the snap waits for six still frames, capped at 1600ms. Hashes
and back and forward are untouched, as before.

Verified in Chromium at 1440, 1180 and 390: following the footer link
with an offset forced in after arrival ends at 0 with the snap off; the
first swipe then snaps a full fold with `y mandatory` back on; a full
wheel advances 900 and a small one does not, exactly as before the
change; a rail tap as the first action lands on `#marks` and `#weigh`
with the snap restored; `/brand/#system` lands; no page errors.

**This is still a reading, and iOS Safari is the only test.** If the
iPad still opens on a later fold, the remaining fix is the one recorded
above: no mandatory snap on touch devices, which is the owner's call.

### `/brand/` argues trust, on 13 November

**The owner rewrote four folds, the English was checked, and he approved
the corrected table before it went live.** The page now makes one case in
three steps: a mark earns trust outside the company, gives the staff
something to belong to, and raises the standard of the work beside it.

- **Hero.** `h1a` read `Trust before proof.` (replaced on 14 November, below) and carries no `<em>`. `sub`
  reads `A hallmark told a buyer the metal was good before anyone tested
  it. A well-drawn mark does the same. It tells people a company is
  established and accountable before they have read a word.`
- **Alignment.** `aNote` opens `Some people are numb to nuance.` It read
  `Most people`.
- **The result.** `h3a` reads `Something to stand behind.` `dirSay` reads
  `A kamon, the Japanese family crest, told everyone which house you
  belonged to. A company's mark does that for its people. Staff who are
  proud of it wear it, hand out the card and defend the standard.`
- **The close.** `closeB` reads `When the mark is exact, sloppy work next
  to it shows. The mark raises the standard quietly.`

**The fixes to his draft:**

- **`weighed` became `tested`.** A hallmark certifies purity, and purity
  is tested, not weighed.
- **`look established` became `tells people a company is established`.**
  `Look` suggests appearance without substance.
- **`in denial to nuance` went back to `numb to nuance`.** The phrase is
  `in denial about`, and it accuses a reader of refusing to see.
- **`kamon` gained its four-word gloss**, and a bridge sentence joins the
  crest to the client's staff.
- **`who you belonged to` became `which house`**, and `hand over` became
  `hand out`.

**The close reads `Raise the standard.`** His draft carried fold four's
title there a second time, so `Win with class.` stayed for a day until he
chose this one. It carries no `<em>`. The Norwegian and Finnish are a
session's: `Hev standarden.` and `Nosta tasoa.`

**The title's measure went from 12ch to 18ch.** At 12ch the new title set
on two lines, and the close measured 793px on a 720px screen and 832px on
a 768px one. Under a mandatory snap that hides the footer. At 18ch it sets
on one line at every size tried, and all six folds measure exactly one
screen in all three languages, the Norwegian close included.

**What left the page:** `You set the direction.`, the wind in the hero,
`Be one of a kind.` and the clean-vector paragraph. The gallery's `Each
one of a kind.` stays, unchanged at his word; it no longer echoes fold
four. The system fold and the gallery fold did not change.

**The Norwegian and Finnish are a session's**: `Tillit før bevis.` /
`Noe å stå inne for.` and `Luottamus ennen näyttöä.` / `Jotain, jonka
takana seistä.` `Kontrollstempel` and `tarkastusleima` stand for
hallmark, and `etterrettelig` and `vastuullinen` for accountable.

Verified at 1440, 1180, 820 and 390 in all three languages: six folds at
one screen, with the Norwegian close at 1.01 at 1440; no horizontal
scroll; no page errors; no empty strings.

### `/brand/` leads on competence, on 14 November

**The owner set a new headline and asked for the page to run from it to
the close in one line.** He approved the table, with his own changes,
before it went live. The hero's hallmark now proves competence rather
than trust, and every later fold carries the same word forward.

- **Eyebrow.** `kicker` reads `Brand identity`. It was `Brands for
  decision makers`. An eyebrow names the subject and the headline makes
  the claim, and `Competence everyone can see.` never says what is sold.
  `Brands with class` was the owner's draft and was argued down, because
  it makes a claim the reader cannot check.
- **Hero.** `h1a` reads `Competence everyone can see.` The last sentence
  of `sub` reads `It shows people a company knows what it is doing before
  they have read a word.`
- **Alignment.** `aNote` opens `Competence shows in the drawing.`, which
  replaces `Some people are numb to nuance.`
- **System.** `sysSay` is the owner's: `Matching your look to your
  competence takes consistency, and consistency is built on direction
  people can follow. We keep it actionable by keeping it simple: clean
  vectors, not 30-page rulebooks.` His draft had `with your competence`
  and a comma between the subject and its verb.
- **Close.** `closeB` ends `quietly, for everyone.`, which picks up the
  headline's `everyone`.

The result fold and the gallery did not change.

**The Finnish system line was shortened to fit.** The first translation
put the system fold at 1.04 screens at 1280 × 720 and 1.02 at 1180 × 720,
which a mandatory snap turns into a trap. The shipped Finnish says that
simplicity makes it actionable, in place of the longer we-keep-it
construction. **A translation is part of the layout**: Finnish runs about
40 per cent longer than English, so measure it on the shortest laptop
screen and not only on the English.

The Norwegian and Finnish are a session's: `Merkevareidentitet` /
`Kompetanse alle kan se.` and `Brändi-identiteetti` / `Osaamista, jonka
kaikki näkevät.`

**The headline was then hand-broken into three lines**, at the owner's
instruction, with `can see.` alone on the last. It measures exactly three
lines at every size tried, and the hero still fits one screen everywhere.

**Folds two and three overflowed on phones, and they had before this day's
changes. Fixed for short phone screens only, at the owner's word.** The
first measurement was taken at 375 × 667, the full screen, and it
understated the problem: Safari shows the small viewport with its bars
out, so the real heights are shorter. Measured there before the fix:

| screen as Safari shows it | alignment | system | close |
|---|---|---|---|
| iPhone SE, 375 × 548 | 1.46 | 1.34 | 1.09 |
| Android, 360 × 640 | 1.29 | 1.14 | 1.00 |
| iPhone 13–15, 390 × 664 | 1.21 | 1.12 | 1.00 |
| Pro Max, 430 × 740 | 1.10 | 1.02 | 1.00 |

**Every one of them is 1.00 now, in all three languages.** The fix is
`@media (max-width:760px) and (max-height:800px)`: a phone width AND a
short screen, so a tablet, a desktop and a tall phone screen keep the
layout they had. Inside it every value scales in `svh` and stops at what
the bar (69px) and legibility need. What changed on those screens:

- **Alignment.** Less air above, below and between; the three answer cells
  shorter, with the lockup scaled to the cell; and **the `Alignment test`
  strip is hidden**, because it repeats the eyebrow `Alignment` above it.
- **System.** Less air, tighter rule rows, and the four pictures shorter.
  **On the shortest screens, 640px tall or less, the four pictures sit in
  one row** instead of two. That is the one change of shape, and it is
  what lets the iPhone SE fit.
- **The close.** Less air above the signature and above the footer, and a
  smaller signature. Its override sits after the close's own rules,
  because the first attempt sat above them and lost at the same
  specificity, which is the trap recorded on the offer page.

**Still over, and left:** the close at 320 × 568, the first iPhone SE of
2016, at 1.06 in English. **iPads in portrait in Safari overflow the
system fold** — 1.05 at 768 × 950, 1.03 at 810 × 1010 and 834 × 1040 —
and did before (1.06 and 1.04). That is a tablet, outside the phone-only
scope. The one tablet case this day caused, 1.03 at 768 × 1024 from the
longer English system line, is fixed by a scaled trim at 761–979px.

**The last word of the headline is italic**: `can <em>see</em>.`, `kan
<em>se</em>.` and `<em>näkevät</em>.` It is EB Garamond's own italic,
checked loaded, not a slanted upright.

Verified at 1440 × 900, 1280 × 720, 1180 × 720, 820 × 1180, 768 × 1024,
390 × 844 and the phone sizes above, in all three languages: six folds at
exactly one screen; no horizontal scroll; no page errors; no empty
strings.

### Fold two is the quiet test, promoted on 14 November

**`lab/alignment/` won a second time and is deleted.** The owner looked at
it and said promote. `/brand/` hadn't moved since the lab was copied from
it, so the lab file went across whole, with three things changed:

- **The head is the live page's**: its title and its canonical are back,
  and `noindex, nofollow` is off. The first thirty lines are identical
  to the page it replaced.
- **The block's comment describes the fold as it is**, not the strips it
  was first written for, and the dead `.op-lbl` rule is gone.
- **Nothing else.** Every string, the paper loop and the script are the
  lab's own.

**That was wrong, and it shipped a regression for a day.** The lab had
been copied from `/brand/` before the hero's hand breaks, its italic `see`
and the shortened Finnish `sysSay` landed. The check compared commit
order, not content, and the diff it printed listed those lines as
differences that were read as fold two's. Fixed on 15 November.
**Before promoting a lab, diff it against the live page and account for
every hunk outside the fold being promoted.**

**The ticket panel's rules are still in the sheet**, above the new block,
which overrides them. Most of them match nothing now: `.pl`, `.ask`, the
cut corners, the circle, and their short-phone trims. They were left
because removing them by hand is where this page has broken before, and
nothing shows. **If a rule on fold two seems to do nothing, it is one of
those.**

**What the live page now carries that this file used to flag:**

- **The fairness strip is gone.** `Same ink · Same stock · Only the
  drawing differs` is no longer on the page in any form, so the fold no
  longer says the test is fair. `aStrip` stays in `STR`.
- **The `Select →` pill measures 2.13:1**, under the 4.5:1 small text
  needs, by the owner's choice. The whole option is the button, so the
  pill is not the only way in.
- **The new `Begge er fine`** replaces `Begge ser fine ut` in Norwegian.

Verified on `/brand/` at 1440 × 900, 1280 × 720, 1180 × 720, 820 × 1180,
768 × 1024, 390 × 844, 390 × 664, 430 × 740, 375 × 548 and 360 × 640, in
three languages: six folds at one screen. 27 answers at three sizes all
show the answer, the after path lands on `#system` with the snap back on
`y mandatory`, with no empty string, no sideways scroll and no page error.
**The paper loop cannot play in this container.** Check a real browser.

### The lockups in a darker ink, 15 November

**The owner supplied both Turvatikas lockups again in a darker ink**, as
3508 × 2481 sheets on white. Both are drawn in exactly **`#8A6941`**,
read off the ink pixels of each file, so the claim this file makes about
the old files still holds with a new value: **same ink, only the drawing
differs.** Every mention above of `#BD9059` or `rgb(190,145,89)` describes
the files that were replaced.

- **Cut to the same boxes as before**: transparent webp at 1400 and 700
  wide, the alpha taken from the blue channel against the ink, the colour
  held at the ink. Old 1400 × 312, new 1400 × 250, so no `width` or
  `height` in the markup moved.
- **New names, `turva-old-3-*` and `turva-new-3-*`**, because a new
  picture gets a new filename. The `-2` set is deleted. The system fold's
  first cell uses the new lockup too, so it changed with it.
- **`Either looks fine` is a little larger and may take two lines**: 18px
  at 1440 from 15, 13px on a phone from 11, inside an 11ch measure with
  `balance`. English and Finnish set on two lines; `Begge er fine` fits
  on one.

Verified at ten sizes in three languages: six folds at one screen, all
four images load, no page error.

### Folds three and four went to paper and came back, 15 November

**The offer page's weights and ladder spent part of a day on paper**, in
`/brand/` fold two's quiet language, at the owner's word. He judged them
better on green, so the commit is reverted and the live page is as it was
before. What he wants tested is the quiet language and better type on the
green, and that is `lab/home/`.

### `lab/home/` — folds three and four on green, quiet and retyped (15 November, promoted, deleted)

**Promoted the same day, at the owner's word.** `index.html` is the lab
file with the live head put back: its title and canonical, and `noindex,
nofollow` off. The diff was read hunk by hunk first, and every difference
belonged to folds three, four or five, so nothing else on the page moved.
The new lists went to `reference/index.html` too, which is where the
ladder copy lives. Its Swedish comparison stays there, because that page
is the record of the first offer page. `lab/` is deleted for the fifth
time because it won. Everything below describes the live offer page
under its lab path.

**A whole copy of `index.html` with one block appended last**, scoped to a
`.calm` class on the two sections, plus one change in the render: the
currency mark is wrapped in `<span class="cur">` wherever the locale puts
it. `noindex, nofollow`, no canonical, title `Lab: home`. Every string,
price and credit line is the live page's own. **It falls behind the day the
live page moves**; delete it then, or promote it, and diff it against the
live page before promoting, as the 14 November note says.

- **The grounds stay ink and ink-2.** The language is fold two's in bone:
  headings and lede centred, full contrast only on the figures and the
  prices, every other line one step quieter (bone at 62 and 46 per cent),
  eyebrows in the amber at 78 per cent, and the quiet pill as the action.
  The bar's own action keeps full contrast.
- **The weights** are three greens, `#203530`, `#172823`, `#101D19`, a step
  apart in lightness, with the figures in bone, a hairline round the bar
  and the names in light mono.
- **The type, four changes:**
  - **One size per role** in the cards: the label at 10px mono, the name in
    EB Garamond at 21 to 26px, body at 14px, the price at 30 to 44px. It
    had eight sizes across one card.
  - **The three cards share one grid.** Each spans three rows of a
    `subgrid`, so the names, the prices and the lists start on one line
    across all three. Measured at 1440: prices at 429 and lists at 568 in
    all three cards. The middle card keeps its 16px lift.
  - **The currency mark is set small and high**, half size, raised, at 70
    per cent bone, so the figure reads first. The subset fonts carry no
    oldstyle figures and no small caps, checked with fontTools, so the type
    can only be improved through structure, sizes and space.
  - **Measures under sixty characters** for the lede, the note and the
    terms.
- **The shared grid costs height**, because each row takes the tallest
  card's line, so a trim runs at 920px tall and below. Measured on the
  ladder: 1.00 at 1920 × 1080, 1440 × 900, 1366 × 768 and 1280 × 800 in
  three languages; 1.01 to 1.04 at 1280 × 720 and 1180 × 720, against the
  live page's 1.07 to 1.12. The close's 1.08 to 1.11 on those screens is
  the live page's own and untouched.

**Then the cards went, the same day, at the owner's word.** The price
cards have no ground, no border and no corner: three columns held apart by
margins and one hairline between them, the lead column marked only by its
amber label at full strength. The 16px lift went with the card, because a
lift with no edge reads as a misalignment.

- **The list has no dashes.** Each deliverable is a row with a hairline
  above it and one under the last, the annex's own field rows.
- **Every English row is one line from 1366px up.** The rows size the
  columns (`auto` tracks; the paragraphs carry `contain: inline-size` so
  they take the width rather than set it), and the row size comes from the
  row of columns' own width in `cqw`, 12.75px at most and 12px at least.
  Below 12px a row wraps rather than shrinking. Measured, English: one line
  at 1920, 1536, 1440 and 1366; one row wraps at 1280. Norwegian wraps one
  or two rows and Finnish two at desktop widths, because their rows are
  longer; a shorter wording is the only way to one line there.
- **The columns stop short of the rail.** The rail is fixed at the right
  and its labels start 106 to 136px in, the Finnish widest, so the columns
  give back up to 130px in English and 160px otherwise, which is nothing
  above about 1630px wide. Measured clearance 5 to 57px at every size from
  1024 to 1920 in all three languages. **The live page's cards have the
  same overlap with the rail and always have**, about 10px at 1440.
- **The terms are 3, 7 and 14 days**, on the live page too; see the
  pricing ladder.

**Then the columns went further apart, the same day, at the owner's word.**
The one-line rule above is history: the three columns share the row
equally, with up to 56px of air either side of each hairline, and a row
wraps. The rows are 13px. Four more changes, all in the lab only:

- **The price has no rule beside it** and keeps its inset.
- **The lists are the owner's.** The document standard reads `Templates
  for capability statements, reference sheets and tender annexes` / `The
  custom document template end to end, plus file structure and naming` /
  `The pipeline plan. Every project, by client and year, ready at the next
  bid`. **`One revision round` is off the card**, though the pricing
  section still says the tier includes one. The identity system reads
  `Wordmark or mark` / `Colour and typographic system` / `Signage,
  vehicles, trade fair stands, labels` / `Written guidelines your people
  can work from`, in that order. His trailing full stops are dropped,
  because no other row on the page carries one. The Norwegian and Finnish
  are a session's.
- **The Swedish consultancy comparison is off the fold.** `ladder.foot`
  stays in `STR` for its three languages.
- **The free step is centred under the columns**, line over pill, with no
  hairline above it.

Measured: the ladder is 1.00 at every desktop size tried, from 1920 ×
1080 down to 1024 × 768, in three languages. A short-screen trim at 800px
tall and below tightens the rows, which is what keeps the Finnish at one
screen. The live page's ladder runs 1.01 to 1.15 on the same screens.
The close (1.03 to 1.11) and the tender's 1.02 at 1280 × 720 are the
live page's own figures and are unchanged. **Carry the new lists to
`index.html` and `reference/index.html` together when promoting**, since
the reference page is where the ladder copy lives.

**Two more, the same day.** The hairlines between the columns are gone
too, so the three are held apart by their air alone. The identity system
gains a fifth row, `Full document standard` (`Hele dokumentstandarden`,
`Koko asiakirjastandardi`, a session's), which says in the list what the
terms line already says.

**The close's headline is two lines by hand**: `Find out what it cost
you.` / `For nothing.`, with `<br>` in the string in all three languages.
The 14ch measure came off, because at 14ch the first line alone took two
lines. On phones the size is capped by the width, at `/ 9.4` of the
column and `/ 10.6` for the Finnish, whose first line is the longest at
10.3em. So the first line never wraps, down to 320px. **That also fixed
the close's overflow on short laptops**: the three-line headline was what
ran it to 1.03 to 1.11, and it measures 1.00 at every desktop size now,
in three languages. The live page still has both problems.

**Stacked, below 980px, the tiers lose their line too**, at the owner's
word: the hairline between them had come back on top with 28px above it.
The air now scales with the width, `clamp(56px,14vw,104px)`, which is
56px on a phone and 104px on a tablet, and the free step sits the same
distance under the last tier. The lead tier had kept its desktop side
padding on a phone, because `.rung[data-lead]` outranked the phone's
reset, so it sat 18px in from the other two; the reset names both now.

### Fold two's buttons stand off their logos on a phone, 15 November

**At the owner's word, the logo takes the air, not the button.** Below
600px each answer is a stack of logo and `Select →`, and they sat 7 to
10px apart. `.op-art` now carries `margin-bottom:clamp(10px,2.2svh,18px)`
inside the phone block, so logo to button measures 19px on a 568px-tall
screen, 23px on 664 and 28px on 844. Desktop is untouched.

**The 320px phone paid for it and got it back.** At 320 × 568 the extra
put fold two at 1.07 in English and 1.02 in the Nordic, because the
narrow screen wraps the text more. A rule at 340px and below takes the
gap between the three answers down to 6px and the list's own padding to
zero, so the air under each logo stays. Measured after, at 320 × 568,
360 × 640, 375 × 548, 390 × 664, 390 × 844, 430 × 740 and 600 × 900 in
three languages: fold two at one screen everywhere. The close at
320 × 568 (1.06 English, 1.01 Finnish) and the system fold at 600 × 900
(1.02) are figures they had before.

### Fold two's question and third answer, and a tighter hero, 15 November

**Both lines approved by the owner before they went live.**

- **`h2a` reads `Can you see the difference?`**, from `Can you see it?`.
  `Ser du forskjellen?` and `Näetkö eron?` are a session's.
- **`aEither` reads `They look` / `the same`**, from `Either looks fine`,
  hand-broken with `<br>` in the string. The old line was a judgement that
  both are acceptable; the title asks whether the reader sees a difference,
  and this is the answer of one who does not, which `You don't need a
  brand yet.` then follows. `De ser` / `like ut` and `Ne näyttävät` /
  `samalta` are a session's.
- **The hero's line height is `.88`, from 1.08**, in two steps of ten per
  cent at the owner's word: the three lines read apart. Checked in all three languages at 1440: no
  descender touches the line below, the `p` of `Kompetanse` over `alle`
  included. The hero still fits one screen at every size tried.

Verified at ten sizes in three languages: six folds at one screen; the
question on one line, the third answer on two, the hero on three; no page
error.

### `lab/alignment/` — fold two as letterpress, a sandbox (14 November, promoted, deleted)

**The owner asked for fold two rebuilt in a lab, with an image of blind-
embossed paper as the reference.** What he named in it is the very subtle
contrast on everything that is not the images or the options. It is a
sandbox, so nothing here binds it, and nothing in it is evidence that
`/brand/` should change until he promotes it.

**It is a whole copy of `/brand/` with one fold changed**, so the fold is
judged between the hero and the system fold rather than alone. It carries
`noindex, nofollow` and no canonical, and its title reads `Lab: alignment`.
Everything outside `.align` is the live page's own code, so **a copy
change on `/brand/` does not reach the lab**, and the lab falls behind the
day the live page moves. Delete it then, or when it wins.

What changed, all in one block appended last to the stylesheet:

- **The title is `Select the best below.`**, the owner's line, with
  `Velg den beste nedenfor.` and `Valitse paras alta.` (a session's).
- **The answer is set at the title's size**, `var(--t-head)`, in place of
  the binary search that filled the box (58 to 85px). Checked: all 24
  answers, both paths in three languages at four sizes, fit their box.
- **The ground is the close's paper loop**, `ground-paper-2-720`, with a
  38 per cent paper veil over it, mounted 600px ahead of the fold and
  removed under reduced motion, like every other bed.
- **The panel is a raised card and its cells are pressed into it.** Lines
  are a shadow and a highlight rather than a stroke, the cut corners are
  gone, and the foot strip carries the reference's fluted rail.
- **Every label is pressed, not printed**: ink at 34 per cent with a white
  highlight under it, which measures **2.15:1** on its card. That is the
  look asked for and it is under the 4.5:1 small text needs. The labels it
  covers say `Option 01`, `Select`, `Alignment test`, the ink swatch and
  the fairness strip; none of them is needed to answer the question. **If
  this is promoted, the fairness strip is the one to weigh**, because it
  is the fold's claim that the test is fair.
- **Full contrast is spent only on what is being judged**: the two
  lockups and `Either looks fine`. The note reads 5.47:1.
- **The selection and the answer are one step softer**, `#E3DACB` against
  the live `#D9CFBE`, because at the live value the answer box was the
  heaviest block on a fold that is otherwise tone on tone. The owner chose
  `#D9CFBE` on 2 November; restoring it is one line.

Verified at 1440 × 900, 1280 × 720, 1180 × 720, 820 × 1180, 768 × 1024,
390 × 844, 390 × 664, 375 × 548 and 360 × 640 in three languages: six
folds at one screen, no page errors. **The paper loop cannot play in this
container**, which has no H.264; the still was what was checked.

**The same day it was rebuilt from the reference, not restyled.** The
owner's note was that the first build stayed bound to the old panel, and it
had: it was the live ticket with its lines softened. The fold now takes the
reference's own composition, and the bullets above on the panel, its cells
and its foot strip describe the first build only:

- **Three long paper strips, one per answer**, stacked down the column.
  Each is raised from the paper, carries a fluted rail along its foot, and
  sinks into the paper when chosen.
- **The large dark object on each strip is what is being judged**, in the
  place the reference gives its big numerals: the old lockup, the new one,
  and `Either looks fine` set in EB Garamond at `--t-value`.
- **A recessed window on each strip shows the one ink both drawings share**,
  `#BD9059`, lit from inside. Beside it a pressed `Ink #BD9059`, a tick
  ruler and the strip's letter, `A`, `B` or `A = B`.
- **`Select →` is a copper pill**, `#7E5228`, at 5.87:1, because the
  action is part of the option and keeps its contrast.
- **The fairness line is a pressed pill beside the title**, which is where
  the reference puts its one pill.
- **The heading is left-aligned with the strips**, and the fold gives back
  the rail's width on the right from 980px up, as `.duo` does.
- **On a phone each strip is the label, the lockup and the pill**; the
  window and the readouts drop. On screens 640px tall or less the
  fairness pill drops too.
- **No string was added.** Every word on the fold is an existing key.

Verified at 1440 × 900, 1280 × 720, 1180 × 720, 1024 × 768, 820 × 1180,
768 × 1024, 390 × 844, 390 × 664, 375 × 548 and 360 × 640, in three
languages: six folds at one screen. All 36 answers, three paths in three
languages at four sizes, fit their box at the title's size, with no
clipped label and no page error.

**Then the strips went too, at the owner's instruction, the same day.**
The bullets on strips, windows and rails above describe the second build.
The fold now holds:

- **The three answers side by side with no ground at all**: the old
  lockup, the new one and `Either looks fine`, each at up to 300px wide.
- **Under each, the smallest text on the fold**: `Option A`, `Option B`,
  `Option C`, 9px mono at ink 30 per cent, which measures **1.92:1**. It
  is meant to be close to the paper, and it names nothing a reader needs
  to answer.
- **Under that, the same copper `Select →` pill**, at 5.87:1.
- **On a choice all three fade away and the answer arrives in their
  place**, centred, in Geist Mono, the button's face, at the title's size,
  with no background and no circle. The loading line stays, 2px under the
  answer on a faint track, 340px wide at most.
- **On a phone the three sit one above another**, each a row of lockup,
  label and pill, because three lockups abreast at 390px would draw each
  about 100px wide, too small to judge. Side by side holds from 601px up.

Verified at the same ten sizes in three languages: six folds at one
screen; all 45 answers, three paths in three languages at five sizes,
leave the options at opacity 0 and set the answer inside its area in
Geist Mono at the title's size, with no background, no overlap and no
page error.

**Five more corrections from the owner, the same day:**

- **The answer is the button's type exactly**: Geist Mono at 10px, `.16em`
  of tracking, capitals, in full ink. The title's size is gone from it, so
  the bullet above saying otherwise is history. The loading line under it
  shrank with it, to 1px and 200px at most.
- **All text is centred**: the eyebrow, the title, each answer and the
  note. On a phone each answer is stacked and centred too: lockup, label,
  pill.
- **The fairness pill is removed**, markup and rules. `Same ink · Same
  stock · Only the drawing differs` is no longer on the fold in any form;
  `aStrip` stays in `STR` for its three languages.
- **The lockups are 20 per cent smaller**: 240px wide at most from 300,
  and their row 8svh from 10. `Either looks fine` keeps its size.
- **The focus ring is close to the paper**: the page's own ring is 2px of
  `currentColor`, and it drew a dark box round the whole answer area
  whenever the answer took focus. On this fold it is 1px of ink at 8 per
  cent, offset 6px, on the answers and on the answer area. **It still
  exists, and that matters**: a keyboard user needs to see where focus is,
  and at this strength it is barely there.

Verified at the same ten sizes in three languages: six folds at one
screen. All 45 answers match the button's family, size, tracking and case,
sit centred inside their area, and every text block on the fold computes
`text-align:center`, with no page error.

**Three more, the same day:**

- **The lockups are another 20 per cent smaller**: 192px wide at most,
  from 240, and their row 6.4svh from 8. On a phone they are 64 per cent
  of the column at most. `Either looks fine` still keeps its size, so it
  is now the largest of the three answers; matching it is one rule.
- **The `Option A / B / C` labels are gone** from the markup. `aOpt`
  stays in `STR` for its three languages and is rendered nowhere.
- **The answer draws no box at all.** It still takes focus when it
  arrives, so a screen reader announces it, and it carries
  `outline:none`. The faint ring on the three buttons is unchanged, and
  that is the one a keyboard user needs.

Verified at the same nine sizes in three languages: six folds at one
screen; logos 192px at 1440 and 114 / 143px at 390; 18 answers with no
outline on the answer, no option labels and no page error.

**Four more, the same day:**

- **The title is `Can you see it?`**, with `Select the best one below.`
  under it at 15px, ink at 66 per cent. `Ser du det?` / `Velg den beste
  nedenfor.` and `Näetkö sen?` / `Valitse paras alta.` are a session's.
  The line under the title is a new key, `aAsk`.
- **`Either looks fine` is set at the lockups' size, one word to a
  line**: `width:min-content`, 15px at 1440 and 11px on a phone, so the
  block is 48px tall against lockups of 43 and 34px. The Norwegian
  became `Begge er fine`, three words like the other two, because the
  four-word `Begge ser fine ut` stood 64px tall.
- **The `Select →` pill is close to the paper**: copper at 50 per cent
  with a hairline at 16 per cent, measuring **2.13:1**, rising to 3.37:1
  on hover and focus. That is under the 4.5:1 small text needs, which is
  the look asked for; the lockup above each pill is what a reader clicks
  for, and the whole option is the button.

Verified at the same nine sizes in three languages: six folds at one
screen; the answer on three lines in all three languages; 18 answers
shown with no page error.

### `lab/home/` and `lab/video/` — the other two pages on the brand interface (promoted, deleted)

**On 4 November the owner asked for the offer page and the video page
rebuilt in a lab, taking `/brand/`'s visual interface as the template.**
Both are sandboxes, so the rules above do not bind them, and nothing in
them is evidence that a live page should change until the owner says so.

**`lab/home/` is the offer page itself with a layer over it**, not a
rewrite. It is a copy of `index.html` with a block of CSS appended last,
so every string, price, clock, credit line, language and the intake form
are the live page's own code. What the layer changes:

- **The grounds are `/brand/`'s.** Ink `#070D0B`, ink-2 `#0B1512`, and
  the paper `#EFEAE1` with its warm black `#171412`, instead of the offer
  page's greige and green. Each section re-states the tokens it reads
  (`--ink`, `--ink-soft`, `--rule`, `--paper-3`), so the live rules still
  apply and only the values move. The fold order is: the hero on its video,
  the tender on paper, the weights on ink, the ladder on ink-2, and the
  close on the paper loop.
- **Every fold is one screen, locked by scroll snap, from 980px up.**
  Measured `[1,1,1,1,1]` at 1440 × 900 and 1180 × 820. **Below 980px the
  lock is off.** The ladder stacks to 2.59 screens on a phone, and this
  file records that a mandatory snap point taller than the screen traps
  the reader. The brand page's `jumpTo` is ported, so the rail lands on
  its fold with the snap back on.
- **The gate strip moved into the hero's foot**, because a strip cannot be
  a one-screen fold.
- **The weights fold plays its curtain once, on arrival, over 1.8s**,
  instead of being scrubbed through 270vh of pinned scroll. That pin and
  a snapped page are incompatible.
- **The ladder's cards turn dark.** Amber step labels and bullets replace
  the brick, which is barred on ink. The prices are in bone, because the
  gradient's stops fail on ink, and the hover is a faint lift instead of
  the ink fill. The cards are tighter from 980px up so the fold fits; no
  line of copy is dropped.
- **Chrome and actions are `/brand/`'s.** The bar is transparent and the
  actions are outline pills in mono with a dot. The grain and the scroll
  cue are gone, and the close carries the signature mark.

**This crosses the argument recorded in the `lab/max-home/` section**: the
offer page is light first because it emulates print, and taking
`/brand/`'s palette was said to make the site look like two firms. The
lab exists to put that argument in front of the other one; promoting it
would be the decision.

**`lab/video/` is a new self-contained file**, because `/video/` is the
last page on the compiled stylesheet and a layer over Tailwind classes is
not a template. It has four folds: the open on the water loop, the three
Vimeo reels at 9:16 on ink, `Elsewhere` on paper as three ruled columns,
and the close on the paper loop with the signature and the full footer.
It is English only, as `/video/` is, so it has no language control. **Two
lines are the session's and are flagged.** `The rest of the practice.` is
a new headline for the `Elsewhere` fold. The Brand line reads `Every mark
on the three grounds it has to survive.`, because the live page's
`Twelve marks` is stale against seventeen. The phone lock is off for the
same reason as on the home lab.

Verified: no horizontal scroll and no page errors at 1440, 1180, 820 and
390 on both; on the home lab the rail lands on `#weigh` at 1800 with the
snap back on, the curtain finishes and the dimension line draws,
Norwegian switches, and the dialog opens with focus in the email field.
**The Vimeo players and the video beds cannot play in this container.**
Check a real browser.

### The footer line is the same on both pages

**On 4 November the owner asked for `/brand/`'s footer to match the offer
page's.** It is one row of three now: `Arvorealta / Atlas Sahrim`, the
other two pages, then the mail address. It is 9.5px Geist Mono at 600,
`.2em` of tracking, with a hairline above it, in full ink over the paper
loop. Before, the two links took a whole line of their own above the
other two items, at 10px in faint ink. Each page links the other two:
the offer page reads `Brand and identity / Video`, and `/brand/` reads
`Documents and tenders / Video`. Each is in its own page's ink, `#17352C`
on `/` and `#171412` on `/brand/`. The brand links keep 6px of padding
for the 24px target. All six folds still fit one screen at all four
widths, with the Norwegian close at its recorded 1.04.

### Fold two is the alignment test, promoted on 3 November

**`lab/alignment/` won and is deleted**, the third sandbox to go that way.
Its fold replaced `/brand/`'s alignment fold whole: the question, the
ruled panel of three answers in a fixed order, the deeper-paper selection,
the circle and the italic verdict. Everything in the lab section below
describes that fold under its lab path, and it is kept as the record of
why each part is what it is. The live fold is `section.align#alignment`.
Three things changed on the way across:

- **Three languages.** Twelve new keys per language: `aTest`, `aOpt`,
  `aSel`, `aEither`, `aInk`, `aStrip`, `aGroup`, `aLockA`, `aLockB`, `aNo`,
  `aYes` and `aNote`. `h2a` now holds the question. **The Norwegian and
  Finnish are a session's** and carry the standing caveat:
  `Hvilken av disse ser best designet ut?`,
  `Du trenger ikke en merkevare ennå.`, `Vi kommer godt overens.`,
  `Mikä näistä näyttää paremmin suunnitellulta?`,
  `Et tarvitse brändiä vielä.`, `Tulemme toimeen.`. `aNote` joins the
  two Nordic sentences the page already carried. The Finnish option label
  is `Valinta`, not `Vaihtoehto`, because the longer word crowded the
  cell's header at 1180.
- **Accessible names translate.** `setLang` writes `innerHTML`, which
  cannot reach an attribute. So an element carrying `data-ta` takes its
  `aria-label` from the same object, and the two lockups read `Lockup A`
  and `Logo A`.
- **Every rule is scoped to `.align`.** `.q` was already the system
  fold's quad and `.plate` the old alignment plates, and this page has
  three silent class collisions on record. The question block is `.ask`
  and the gridded plate is `.pl`. The old `.plate`, `.sort` and
  `.align .duo-text` rules are deleted with the markup they styled. The
  `We will get along.` path calls the page's own `jumpTo`, so it does
  not fight the scroll snap.

**What left the page with the old fold**: the headline
`First, can you see the difference?`, the `Before` and `After` labels,
and `Look at this before-and-after example and check whether the two look
the same to you.` (the `vsSay` the owner approved on 2 November). The plates no longer
carry a before or after label at all, which is the point of the test.
`Most people are numb to nuance.` and the sorting line survive as the
note under the panel.

Verified at 1440, 1180, 820 and 390, in all three languages: six folds at
one screen, except the Norwegian close at 1.04 and 1.03, which it measured
before; no horizontal scroll and no page errors; no header overflows in
any cell; the verdict fits at 52 to 85px; the after path lands on
`#system` at 1800 with the snap back on `y mandatory`.

### `lab/alignment/` — fold two as a test, a sandbox (deleted, promoted)

**On 2 November the owner asked for fold two rebuilt in a lab**, because it
still looked weak on `/brand/`. Two references set the brief. One is a
calendar dial: thin rays fanning from one point, numbered ends, mono labels.
The other is a suit HUD: reticles, brackets, a scan, readouts. **The fold is
a question now, not a caption.** It asks *Which one of these looks better
designed?* and offers three answers: the two lockups and *Either looks
fine*.

- **The two lockups swapped sides at random on each load (fixed since v4)**, and neither carries
  a label. Their accessible names are `Lockup A` and `Lockup B`, so the
  answer cannot be read off the position, the label or the alt text
- **Picking the old lockup or `Either looks fine`** replaces the options
  with `You don't need a brand yet.` for 4 seconds, then brings them back.
  **Picking the new one** shows `We will get along.` for 3 seconds, then
  scrolls to the next fold. Both durations are the owner's. A hairline
  counts each one down. Clicks during a message are ignored
- **The fold states that the test is fair**: `Same ink #BD9059 · Same stock
  · Only the drawing differs`. That is the measured fact recorded in the
  alignment section above, set as a readout rather than as an argument
- The owner's question was `alignment, first of all, which one of these
  looks better designed?`. It is split into the eyebrow `Alignment` and the
  headline `First of all, which one of these looks better designed?`

**v2, on the owner's corrections.** The headline is his: `Which one of
these looks better designed?`. **The three answers are now one small card
each, all the same size**: 223 × 161 at 1440, 196 × 141 at 1194, and
280 × 118 stacked on a phone. The lockups are drawn 152px wide, against
401px in v1. **The rays are gone.** They were the calendar reference's
dial, and on this fold they stood for nothing, which the owner noticed
before anyone said so. The HUD left is only what a selection needs:
brackets that open on hover and close round the choice, a numbered
readout, a ruler, and an amber scan. **At 152px the new lockup's tracked
wordmark is about 6px tall**, the smallest text on the fold. That is the
size the owner asked for, and it is recorded here so the next session
does not re-derive it.

**v3, on the owner's five HUD references.** They share one grammar:
- a panel ruled into cells by hairlines, like a ticket or a spec sheet
- micro labels in mono, some set on their side
- one big thin numeral
- a cut corner or a filled cell marking the selection
- crosshairs and tick scales

That is the technical annex's own language of fields and rules, which is
why it fits this firm. **The three answers are three equal cells of one
panel**:
- a left column carries the fold's numeral `02` and `Alignment test` on
  its side
- a right column carries a swatch of the shared ink and `Ink #BD9059`
- a foot strip reads `Same ink · Same stock · Only the drawing differs`
  and `Order dealt at random`
- each cell has a slanted tab, a numbered readout, an alignment grid with
  crosshair corners under the lockup, and a tick scale
- hover fills the cell with a cut corner; a choice fills it with ink
- the verdict replaces the three cells inside the same frame, with the
  tick scale as its countdown

**The grid behind each lockup is the one background on the fold, and it
has a job**: the fold is called Alignment. **A side column's text sets
the panel's height**, which is how v3's first render grew a 260px grey
void under the cells, so the long fairness line went to the foot strip.
Cells: 216 × 177 at 1440, 190 × 156 at 1194, 300 × 132 stacked on a
phone.

**v4, on the owner's six corrections.** Each item in the v3 list above
that changed is marked here; the rest stand.
- **The cut corner is on the frame now**, at the bottom left and the top
  right, all the time. In v3 it appeared only on hover. Each corner is an
  18px paper triangle with a hairline along its edge, so the border seems
  to turn the corner.
- **The `02` is gone.** The left column carries only `Alignment test`, set
  at its foot.
- **Every word inside the panel is one size**: 10px Geist Mono, tracked
  capitals. `Either looks fine` was 1.2rem EB Garamond and is now a
  readout like the rest, in full ink. The verdict message is the one
  exception. It replaces the cells rather than sitting in one.
- **The order is fixed: before, after, either**, as options 01, 02 and 03.
  `Order dealt at random` is gone from the strip. **This gives up what
  the random deal was for.** A reader who comes back, or who is told
  where the answer is, finds it in the same place. The owner's call. The
  lockups still carry no label, and their accessible names are still
  `Lockup A` and `Lockup B`.
- **The chosen cell fills with `--paper-ink` `#171412`, not `--ink`
  `#070D0B`.** The page's green-black read as a third colour on a fold
  that holds only paper and its warm black. The text is set in that warm
  black, so the fill now matches it. The light values in the cell are
  the paper's own. The fill also switches instantly instead of fading
  through the hover ground, which passed through a muddy mid-tone. The
  amber lockup on it is about 6:1.
- **The grid is half as strong**: 3.5 per cent ink, from 7. On a chosen
  cell it is 9 per cent paper, from bone at 22.

Re-verified: one screen at 1440, 1194 and 390 (the phone was 1.04 in
v3); all three paths at 4.54 s, 4.51 s and 3.51 s, with the after path
landing on the next fold; no page errors.

**v5, the selection is paper and the verdict grows out of it.** The v4
warm black lasted one turn. The owner asked for a darker paper, not black.
- **The chosen cell fills with `--paper-deep` `#D9CFBE`.** That is one
  step past the hover ground `#E5DED2`, and every word in the cell stays
  ink. So the v4 notes above on the fill and on the grid of a chosen cell
  no longer describe the page. The amber lockup reads about 1.9:1 on it.
  A logotype is exempt from the floor, and the selection lasts 420ms
  before the circle covers it.
- **A circle grows from the chosen cell's centre until it holds the whole
  box**, in that same deep paper. It is `clip-path: circle()` over 0.8 s.
  The script writes the centre and the radius to the farthest corner, so
  the circle closes exactly on the box at every width. **Move the closed
  circle with transitions off.** The hidden state carries a delayed snap,
  so the first build's circle slid in from the box's middle while it
  grew. The fix is `transition:none`, a reflow, then the class.
- **The message is italic and fills the box.** A binary search sets the
  largest size at which the line fits the box's width and height, breaking
  only between words. That is 58px on one line at 1440, and 73px on three
  lines in the 300 × 398 box on a phone. `Result` is gone. The countdown
  is a 2px ink line along the foot of the box.
- **The italic is EB Garamond's own**, `assets/fonts/ebgaramond-italic-latin.woff2`,
  42 KB, OFL. It is declared in the lab page only. **`/brand/`'s hero
  `<em>You</em>` has no italic file and renders a slanted upright**, which
  was a fake. **Fixed at the promotion**: both italic files are in
  `ebgaramond.css` now, latin and latin-ext, and `/brand/` preloads the
  latin one because the hero spends it above the fold.

Re-verified: one screen at all three widths; all three paths at 4.53 s,
4.53 s and 3.49 s, with the after path landing on the next fold; no page
errors.

**It is one self-contained file**, with no shared stylesheet, `noindex,
nofollow` and English only. That is the pattern this file asks a rebuilt
sandbox to repeat. The fold after it is a stub, there only so the `We will
get along.` path has somewhere to land. **Promoting it means three
languages**, and the order of folds on `/brand/` decides what that stub is.
Verified: one screen at 1440, 1194 and 390; no horizontal scroll; no page
errors. All three paths were timed. The verdict cleared at about 4.46 s and
3.47 s, which is the 360ms lock beat plus the owner's 4 s and 3 s, and the
3 s path landed exactly on the next fold. Keyboard order matches the
visual order on the phone, and reduced motion stops the spin and the scan.

### `lab/max-home/` — the offer page at that standard, and the language bar

The owner's call on `lab/max-brand/` was to use it, with the language control added
and the same standard taken to the home page.

**The language control is on both, and it is the offer page's own three.**
English, Norwegian Bokmål and Finnish, the browser's language first and a
remembered choice over it from then on, `html lang` following so a screen
reader gets its pronunciation. On `lab/max-home/` every string was read from
**`STR` copied verbatim out of the `index.html` of the day** rather than
retyped, so every price, every deadline and every word of the Norwegian and
Finnish is the one that page shipped. That was a snapshot and the cost of it
was that a copy change on the offer page had to be carried across.

**The promotion collapses that.** This file IS `index.html` now, so `STR` is
no longer a copy of anything: it is the copy, and there is no second object
to keep in step. What survives is the one real dependency — **the prices and
the deliverables come off `reference/index.html`**, which is where the
original ladder wording lives, and a tier that changes scope changes in both
or in neither.
`lab/max-brand/` has its own short object, which reuses the offer page's tier names,
prices, times and credit lines exactly and writes only the connective prose
around them. **That prose is not a native speaker's** and is the part worth
having checked before the page is used in an approach.

**A project's role line is never translated.** `Advice`, `Negócios
imobiliários` and the rest are what the lockup itself states, and a quotation
does not move language — the same rule the annex editions already carry.
**Since 15 December the gallery's second line is the owner's own sector, in
English, and it follows the reader's language**; a line the lockup itself
states, `Advogadas associadas`, still stays as drawn.

**`lab/max-home/` is LIGHT first, and that is the argument.** `lab/max-brand` is
dark because a brand portfolio is a dark room with pictures in it. The offer
page emulates print, so this one keeps the paper ground and its own two ink
folds, the hero and the award. **Taking the sandbox's palette along with its
standard would make the site look like two firms**, which is the mistake this
repo already made once with the editorial theme on `/brand/`. What crosses is
the standard: one file, no Tailwind, no build step, the argument performed by
the scroll, chrome with two states, and every ground measured.

**The award fold is the thing that got better.** The curtain is the offer
page's own design and the reasoning there is unchanged, but it is scrubbed by
the scroll here instead of played once on arrival: the reader drives the bar
across, the three names arrive as the sweep passes each segment, and the
dimension line carrying `65 / 100` draws last. It is still a part-to-whole bar
and not a progress meter, still `aria-hidden` with the sentence carried in
text, and every track is still `minmax(0,Nfr)`.

**Measured on `after-1` at 1512 x 900**, type hidden so the strips sample the
picture, with the hero's objects held inside the scrimmed left column:

| | median | brightest 2% |
|---|---|---|
| eyebrow, bone at 60% | 5.34:1 | 4.83:1 |
| headline, full bone | 11.94:1 | 6.54:1 |
| standfirst, bone at 80% | 8.42:1 | 7.23:1 |
| scroll cue, bone at 72% | 6.98:1 | 6.82:1 |

**The eyebrow clears here, and the reason is the column rather than the
type.** The live page's table has it failing at 3.28:1 because the headline
runs the full measure and the eyebrow sits in the band where the window
highlights run. Capping the hero's objects at 54% of the width on wide screens
keeps all four inside the part of the frame CLAUDE.md measured as safe. **The
brick is barred here as everywhere on a dark ground** — it reads 1.95:1 over
this photograph, close to the 2.03:1 recorded on flat ink — so the hero and the
award take `bone/60` and the brick is spent only on the paper folds.

**`--ink-soft` darkened to `#4C5B54` measures 4.99:1 on paper and 6.18:1 on
paper-3.** This file has carried that value as a proposal for a while, noting
that the live `#5A6B63` reads 3.93:1 and fails what small text needs, and that
the change has not been made because it shifts the whole page's temperature.
The sandbox runs the darkened token throughout, which is what settles the
contrast half of that question; the temperature half is still a decision and
still the owner's.

**Four faults found in the building, and all four are general.**

**A `let` below the code that reaches it kills the whole module.** The
language bootstrap calls the list renderer, which assigns to `revs`, which was
declared with `let` further down the file: `Cannot access 'revs' before
initialization` threw at load, so nothing after it ever bound and the call to
action simply did nothing when clicked. The page rendered perfectly and was
completely inert. **A temporal dead zone fails silently from the outside.**

**`.on-ink` carried a focus-ring colour and no colour.** The hero headline
inherited `body`'s ink and drew dark green on a dark photograph. A class whose
whole job is inversion has to state the text colour, not only the ring.

**`[hidden]` loses to any rule that sets `display`.** The Remove button
carried the attribute and `.act{display:inline-flex}` overrode it, so it
showed with no file chosen. `[hidden]{display:none!important}` is the fix and
it belongs in the reset.

**A descendant selector beats `.wrap`, and it only shows below the max-width.**
`.hero .inner` at (0,2,0) zeroed the side padding `.wrap` sets at (0,1,0). On
desktop the wrap's own centring margin hid it completely; on a phone the whole
hero ran flush to the screen edge.

**The credit note was mono and carried a price.** Geist Mono gives the comma a
full advance, so `€2,400 credited` drew as `€2 , 400`. The note is a sentence
that is read rather than a label that is found, so it is set in the sans.
**The rule is in this file and it was still broken**, which is the argument for
grepping the prices rather than trusting the eye.

**The homepage sold documents and showed none, and that was the ceiling.**
Asked what was blocking the page, the honest answer was the material: it owns
exactly one photograph, `after-1`, against the brand sandbox's 51 frames and
two films. Everything strong on `lab/max-brand/` is a picture doing work.

**That fold is deleted, at the owner's instruction**, and everything below
it is kept as history because the fold may come back — his words were that
it does not matter as much to be present there *at this time*. What follows
describes a section `lab/max-home/` no longer has. The page is five folds
now: hero · tender · award · cost · close, and the rail is five entries.

**Removing a section means removing everything that writes to it, and this
file already records what happens otherwise** — `renderLists` kept writing
to a node that had gone and threw `Cannot set properties of null`, which
left three other blocks unrendered while the page looked normal. So the
sweep was six places and each was asserted gone before the file was
written: the `.docs` CSS block, the `<section>`, the rail's `#docs` entry,
the `FAN` table, the loop's five element lookups, and the loop's fan block.
Verified after: zero `#docs`, `.fan` or `.legend` nodes, zero page errors
at 1440, 1180, 820 and 390. **7,800 bytes.**

**Fifteen `STR` keys and three images are kept deliberately.** `_docEyebrow`,
`_docH2`, `_docA/B/C`, `_docNote` and `_r2` are dead in all three
languages, and `assets/img/doc-{annex,proposal,deck}-*` are now referenced
by nothing — 81 KB. Both survive for the same reason as the other dead
strings: the fold is paused rather than rejected, and re-writing three
languages of copy and re-rendering three plates is the cost of deleting
them today for nothing.

**The rail here is built the way `lab/max-brand`'s is not**, and this is
the fix for the bug flagged on that page: the label sits in its own
`<span data-t="_r0">` inside the anchor, so `setLang` writing `innerHTML`
lands on the span and leaves the anchor's `<i></i>` marker alone. Measured:
five rail anchors, five `.rail a i` markers. On `lab/max-brand/` the
`data-t` is on the anchor itself and the markers are destroyed on load.

**Three real documents fixed most of it, and they were already on the domain.**
`annex/sample/`, `annex/proposta-motorhome/` and `deck/reference-pipeline/`
are published, ours, and rendered by Playwright into `assets/img/doc-*`, 520px
webp, 81 KB for all three. **Each plate links to the page it was rendered
from**, so the proof is checkable rather than asserted, and the note under the
fold says in the reader's own language that the annex is the redacted sample
and that its client, sums and notice numbers are removed from the file rather
than covered over. The first `/brand/` showed these same three for the same
reason and gave them up when client brand assets arrived; **on the home page
they were never the wrong answer**, because the home page sells documents.

**The fold performs the page's thesis.** One pile of paper fans into three
documents as the reader scrolls, which is `written once, right every time`
stated as a movement rather than a claim, and it is the same move as the brand
page's one mark through three grounds. The eyebrow joins the spine rather than
decorating: the route read `Industrial manufacturer bids` · `Open now` ·
`What it looks like` · `How it is scored` · `What it costs` · `Where to start`.
**With the document fold deleted the spine is five**, and `What it looks
like` goes with it: `Industrial manufacturer bids` · `Open now` ·
`How it is scored` · `What it costs` · `Where to start`, which is the live
offer page's own five exactly.

**`translate(X%)` is a percentage of the element, not of its container.** The
fan was written with the offsets as percentages and a 200px plate moved 60px
instead of 390, so the pile barely opened and read as three documents stacked
badly. The offsets are fractions of the stage now and the pixels are computed
in the loop. **A percentage in a transform resolves against the transformed
box**, which is the opposite of how every other percentage on the page behaves.

**The deck's title slide was invisible on paper and the statement slide was
not.** Slide 0 is near-white on the page's own near-white ground. Slide 1
reverses to full-bleed ink, reads at thumbnail size, and its own line is
`Reference projects are scored. An install nobody documented scores zero.`
**Pick the plate that survives being 250px wide**, not the first page.

**Captions under a fanned pile collide and a legend cannot.** Three labels
positioned under three overlapping plates landed on top of each other and on
the note below. One row under the stage, each name lighting as its own plate
arrives, says the same thing and has no geometry to get wrong. On a phone the
pin is off and the plates stack, so there the legend is hidden and each plate
carries its own caption instead.

**What is still blocking, and it is not code.** There are no photographs of a
document in use, of a plant, or of a tender pack on a desk; there is no
before and after; and the one real demonstration, a scored page, is
`annex/_enviropac-review/` and lives behind the underscore. The copy is also
locked: every string is `STR` verbatim, which keeps the prices and the Nordic
text right and means the structure cannot be re-cut without new headlines in
three languages.

**The hero carries the gold, and the green scrim was eating it.** The owner's
note is that the thing worth keeping from the live hero is the video's warm
light. The scrim was `rgba(17,38,31,…)`, the page's own ink green, which turned
every golden highlight olive; it is a warm near-black at `rgba(18,14,10,…)`
now. Measured across the hero's right half, warmth as mean R minus B went from
olive to **+30.1**, and the type improved with it rather than suffering for it:
eyebrow 4.80:1 at the brightest 2 percent against 4.83, headline 7.17, cue
7.81. **A scrim in a hue the picture does not contain is a colour cast, not a
darkener.**

**The frame is shown as shot, and the crop into the bokeh is recorded as
rejected.** A version cropped to the left third at `scale(1.75)` removed the
subject and kept only the office lights; the owner's instruction is the man in
frame and nothing zoomed, so it runs at `object-position:50% 50%` and
`scale(1)`, which is the least a 1.783:1 source can be cropped inside a 1.68:1
container. **The green was the fault, not the framing**, and the type reads
better at the full frame than it did at the crop: eyebrow 5.24:1 at the
brightest 2 percent against 4.80, headline 6.80, standfirst 8.09, warmth held
at +32.4. The base scale still lives in the scroll loop beside the parallax,
because a CSS rule there is overwritten on the loop's first frame.

**The scrim is gone entirely and the picture is the whole ground.** The warm
near-black above was the second attempt at a wash and the owner's instruction
is that there is no third: remove it. With nothing over the picture the hero
is the warmest thing on the site and every object in it is placed by
measurement. Measured at 1440 x 900, type hidden so the strips sample the
photograph, bone over `after-1`:

| | median | brightest 2% |
|---|---|---|
| headline, full bone | 9.40:1 | 2.28:1 |
| standfirst, bone at 80% | 9.52:1 | 2.74:1 |
| actions | 10.30:1 | 5.85:1 |
| scroll cue, bone at 72% | 10.52:1 | 4.98:1 |

Against the live page's own table — headline 7.25, standfirst 9.49 — every
object is at or above what the site already ships, and the brightest-2%
figures are the bokeh, which is what that column has always measured here.
**The loop was measured too, not only the poster**: across the ten seconds of
`hero-1-720.mp4` the headline's worst frame is 6.04:1 and the standfirst's is
8.36:1, so the floor holds for every frame.

**The eyebrow chip is reversed and the line is back to what it was.** The
owner's call: `Industrial manufacturer bids` in plain bone, no ground. The
measurement below is kept because it is the part that would otherwise be
re-derived from scratch, not as an objection to work around.

**With no wash an object's contrast over a photograph is a lottery decided by
the window.** This is the finding worth keeping and it
is general. The same line at the same place in the same centred stack
measures 5.80:1 at 1440 x 900, 10.75:1 at 820 x 1180, 2.98:1 at 1024 x 768 and
**1.55:1 at 390 x 844** — a 7x spread, because `object-fit: cover` re-crops the
picture at every aspect and the bokeh moves with the crop. Swept at fourteen
heights across all four viewports, only the rows at 40 percent and 70 percent
of the band clear everywhere, and neither is where an eyebrow goes. So the
page stops trying to find a safe position and gives the object a ground: a
60 x 24px chip of the page's own mark, `--on-mark` on `--brick`, which is a
fixed **5.90:1** at every size. It is 0.1 percent of the frame rather than a
wash over it, and it makes the spine read as one device, since every other
eyebrow on the page is that colour. **A single value's contrast figure is a
property of the page; an object's contrast over a photograph is a property of
the viewport.**

**`Brand` belongs to the brand page and not to this one**, which settles an
ambiguity this file carried for a turn. The offer page's spine opens on
`Industrial manufacturer bids` as it always did; `lab/max-brand`'s kicker is
the one word. For the record, what the one word was worth here:  the 28-character line ran straight across the bokeh at 3.87:1 and `Brand` at
the same baseline measured 5.80:1, because a short word can miss a highlight a
long line cannot. **A short label is a contrast tool and not only a copy
decision**, which is worth knowing the next time an object has to sit on a
picture.

**The rail is up from the first frame**, at the owner's instruction. It held
off over the hero for one version, and the figure that argued for that is
still the figure: on the raw photograph its top three rows read 6.9, 6.5 and
6.4:1 and **its bottom row reads 2.43:1**, because that row lands on the
man's white shirt. A fixed object has no vertical move available, so hiding
it or giving it a ground were the only two fixes, and hiding it cost the page
its wayfinding exactly where a reader arrives. It is shown and the one row is
recorded. Every section under the hero is a flat value with a known figure.

**The bar is the one thing still measured against the picture and not against
a ground.** Over the hero the wordmark reads 5.06:1 and **the three language
buttons read 3.20:1**, because they sit at x 160–400, which is the only
stretch of the bar's own row where this photograph is bright — the row runs
8:1 to 13:1 everywhere from x 400 right. The two honest fixes are to move them
right, which breaks the position the owner asked to keep, or to give them a
ground, which is a wash by another name. It is left as measured and flagged
rather than fixed on a guess.

**One descending type scale, six roles, nothing steps over the thing above
it.** The page had three competing largest objects: a close headline at 7.4rem
and a tier price at 7.2rem against a hero headline of 5.6rem, so the two
things a reader met last were bigger than the thing they met first. The scale
is six tokens on `:root` — display, figure, head, value, sub, body — and
measured at 1440 it runs **96 · 67 · 52 · 42 · 28 · 19**, at 390 **43 · 37 ·
30 · 26 · 20 · 16**. Strictly descending at 390, 768, 1440 and 1920, which is
the property rather than the figures. The hero headline and the close are the
only display, the three prices and the award fold's `65` are the only figures,
every section headline is head. **The `65` was smaller than the three numerals
it concludes** and is now larger, which is the dimension line's whole job.

**The cost is a field, not a shout.** The price ran at `--t-figure`, 67px at
1440 against a fold headline of 52px, so the figure was the largest object in
its own fold and larger than the sentence framing it. It takes `--t-value`
now, 42px, under the headline and over the tier name at 28px. The size is
half of it. The other half is that **everything about cost lives in one
column** — the figure, the term and the credit — where the credit used to sit
at the foot of the deliverables list two columns from the number it modifies.
The credit is the ladder's whole mechanic and a mechanic stated far from its
figure is not stated. A hairline on the left of the block says the three
lines are one object, and it inverts with the row.

**The document fold is centred like its neighbours, and its stage was never
centred at all.** It was three rows over a `1fr` middle inside a `100svh`
grid, which is `stretch` by another name: header on the top edge, legend on
the bottom edge, stage taking the rest, so one fold read as full bleed while
every other sticky section read as centred. `align-content:center` over a
stage of definite height fixes it, and the definite height is what the fan's
own pixel maths wanted anyway, since **an `fr` row counts as indefinite**.

**`.fan` carried `.wrap` and its own rule, and its own rule won.** Both are
(0,1,0) and `.fan` is later in the sheet, so `margin: X 0` overwrote the
`margin-inline:auto` that centres every other block on the page. The stage
sat hard against the left edge of the viewport at every width, and it only
became visible past 1312px, where the headline above it starts moving right
and the pile did not. **Longhands, not a shorthand, when a block already
carries a class that sets the same property.** Measured after: plate centre
721 against a viewport centre of 720 at 1440, and 961 against 960 at 1920.

**The pile's own centre is not the stage's.** The three plates differ in
width and in scale, so symmetric offsets do not give a symmetric group: the
open span ran 199 to 1180 inside a 1312 stage, 34px right of centre. The two
outer offsets are pulled left by that much, measured rather than balanced by
eye.

**The close is on paper and it costs the page its third ink fold.** The owner's
instruction, and `--paper-3` is the lightest value the theme already has rather
than a fourth ground invented for one section. The page now runs paper · paper
· paper-2 · **ink** · paper · paper-3, so the weights fold is the single
inversion instead of one of three — which is the reason this file gives for an
inverted moment working at all, and the reason the old dark mode was removed.
The closing eyebrow goes back to the brick, so the spine is one colour from the
hero to the end. **It needed `:not(.eyebrow)`**: `.close p` is (0,1,1) and
`.eyebrow` is (0,1,0), so without it the last eyebrow on the page drew in
`--ink-soft` and the spine broke at its last rung. Same shape as the annex
token bug already recorded here.

**The wrap is the live page's container to the pixel**, `max-w-[82rem]` with
`px-5 sm:px-8`. It was `max(20px,2vw)`, which is 28.8px at 1440 against the
live page's 32, so the hero headline and every section under it sat 3.2px
inside where the homepage puts them. The hero's inner carries `.wrap` and
overrides only the **vertical** padding, in longhand — a `padding` shorthand
there is (0,2,0) and zeroes the sides `.wrap` sets at (0,1,0), which is the
bug this file already records costing one phone layout.

**The hero stack is vertically centred**, which is the live page's own
`content-center` and the owner's preference over the bottom anchor.

**The bar ran 32px off the right edge at 390 and the action was cut in half.**
Measured rather than eyeballed: wordmark 95 + languages 81 + action 167 + gaps
against 350px of usable width. One label for one intent is a rule here, so the
label does not shorten — the chrome does, in two tiers at 560 and 360. Checked
at 320, 340, 360, 390, 430, 560 and 600 with no horizontal page scroll at any
of them.

**No page scroll did not mean it fitted.** The bar is fixed, so it never adds
page scroll, and on 2 December its action measured 37, 21 and 6px past the
screen edge at 320, 360 and 375. Measure the action's right edge against the
gutter, not `scrollWidth`. Fixed with the mark in the bar; see *The mark in
the bar, 2 December*.

**The bar is `lab/max-brand`'s.** Wordmark in Geist Mono at 10.5px with `.3em` of
tracking, the three languages immediately beside it, and the action pushed to
the far right by the languages' own `margin-right:auto`.

### The tender fold is a clock, and it is live now

**The two file buttons are unavailable, since 19 November, at the
owner's word.** `renderLists` writes them as `<span class="file off"
aria-disabled="true">` with no `href`, dashed and at half strength, so
they cannot be clicked or tabbed to. The labels are unchanged. **The
files are still public** at `/assets/vedlegg-5/`, so anyone holding
the old link can open them. **The closed headline is the owner's, since
the same day**: `This one has closed. Wait for the next one.`, in place
of `The attachment it needed is still here.`, which stopped being true
when the buttons went. `Denne er lukket. Vent på den neste.` and `Tämä
on sulkeutunut. Odota seuraavaa.` are a session's. The paragraphs below
that say the attachments stay linked are history.

**Since the evening of 19 November the closed state reads differently,
approved by the owner before it went live.** The eyebrow is `Tenders to
take part in`, from `Closed`; he wrote `tenders to participate`, which
needs an `in`. The headline is `This one has closed.` / `Watch for the
next one.`, hand-broken with `<br>` in the string, so `tick()` writes
`#openH2` with `innerHTML` now rather than `textContent`. `Anbud å delta
i` / `Denne er lukket.` / `Følg med på den neste.` and `Tarjouskilpailuja,
joihin osallistua` / `Tämä on sulkeutunut.` / `Pidä silmällä seuraavaa.`
are a session's. Measured at six sizes in three languages: the headline
on exactly two lines, the eyebrow on one, every fold the same height as
before, no page errors. **The spine's second rung no longer reads
`Closed`**, so the paragraphs elsewhere that say it does describe the
page before this change.

**On 28 October 2026 `index.html` carried `27 Oct 2026, 12:00` under an
eyebrow reading `Open now`, and the deadline had passed the day before.**
That is the third of the three things this file says to flag, because the page
is read by the people running the procurement. **A date typed into copy goes
stale in silence.** It was flagged rather than fixed at the time, which was
the owner's call, and the sandbox carried the mechanism that prevents it
happening again.

**The promotion is what fixed it.** Since 31 October the front page derives
the fold from the timestamps, so on the day of writing it reads `Closed` in
the eyebrow and `The deadline passed on 27 Oct 2026` in the clock, in all
three languages. **That is the correct state and not a regression**: the
fold's own headline turns with it, because `If you are bidding on this
one…` is false once the tender shuts, and the two attachments stay linked
because they stay useful. The next tender replaces two timestamps and
nothing else.

**`lab/max-home/` derives the whole fold from two timestamps.** `TENDER` holds
the question deadline at `+02:00` and the tender deadline at `+01:00`, because
Norway leaves CEST on 25 October and the two dates fall either side of it.
From that one comparison come three things that can never disagree: the
eyebrow, which reads `Open now` or `Closed`; the clock, which counts days,
hours and minutes down or states `Closed.` with the date it passed; and the
rail, which draws the bidding window from the question deadline to the tender
deadline with a marker at now. **Nothing about the timing is typed into copy.**

**The headline turns with it.** `open.h2` reads `If you are bidding on this
one…`, which is false once the tender shuts, so a closed state carries its own
line in all three languages: the two attachments are still there and still
useful, which is what remains true. The rail is `aria-hidden` and the same
content is carried as a sentence, the way the award bar already is.

**`.rung` takes `lab/max-brand`'s treatment and the whole row inverts.** On hover or
focus the row fills with ink and every value in it flips: the brick step to
`bone/60`, the terms and the time to `bone/75`, the bullets' dashes to
`bone/55`, and the price gradient off entirely to flat bone. **The gradient's
amber stop is barred on ink for the same reason the brick is** — this is the
`-webkit-text-fill-color` override, because `background-clip:text` keeps
painting through a plain `color`.

**The section links left the top bar for a rail.** Same as `lab/max-brand`: the bar
keeps the three things that are not wayfinding, which are the wordmark, the
languages and the action, and the six sections sit in a fixed right-hand rail
that takes the chrome's two states and marks where the reader is. It is hidden
below 980px, where the bar's own action is the only control that matters.

**Two dead-zone bugs in one page is a pattern worth naming.** `revs` was the
first and the tender clock was the second: a `function` declaration hoists and
a `const` beside it does not, so a hoisted function called from the bootstrap
reaches into a window where its own module-level lookups do not exist yet. The
element lookups moved inside the function. **Nothing module-level should be
read by anything that can run before the module finishes.**

**Removing a node without removing what writes to it takes the page down.**
The fields row became the timeline and `renderLists` still held
`$("#openFields").innerHTML`, which threw `Cannot set properties of null` and
left the ladder, the files and the clock unrendered while the rest of the page
looked perfectly normal. Every write in that function goes through one guarded
helper now.

**The intake is ported whole, not reimplemented.** Native `<dialog>` with
`showModal`, focus moved by hand to the email field, `visualViewport` driving
`top` and `max-height` on both its events, the 10 MB cap and the extension
list checked before any request, `Accept: application/json` with the
`Content-Type` deliberately unset, the `INTAKE` null branch kept, and the
prewritten mail in the footer filled in the reader's own language. Verified:
the dialog opens, focus lands on the field rather than the close button, the
body locks, the two validation messages fire in order, Escape closes and
unlocks.

### The tender fold features Søre Sunnmøre and keeps a record, 24 November

**The open tender is `800976-2026`, Søre Sunnmøre Reinhaldsverk IKS**: a
four-year framework for waste bins, closing **18 December 2026, 12:00**.
The owner asked for a new tender to be featured and for **the last one to
stay on the page**, so the fold now shows a record of earlier tenders
under the card.

- **`TENDER` is now `TENDERS`.** The open tender comes first and the record
  follows, newest first; `TENDER` is `TENDERS[0]`, so the clock is
  unchanged. **A new tender goes on top and the old one stays.** Each
  record row is `STR.<lang>.open.past[i]` paired with `TENDERS[i + 1]`,
  and its date is the tender's own deadline, formatted, never typed.
- **The rail runs from publication (17 Nov) to the deadline.** SSR sets no
  question deadline: the buyer answers everyone no later than six days
  before the deadline (konkurransegrunnlag §1.4). `_tlA` reads
  `Published` / `Kunngjort` / `Julkaistu`. The field keeps its old name,
  `questions`, because the clock reads it.
- **The two dead file buttons are gone.** In their place is one live link
  to the TED notice. Valdres's files are still in `assets/vedlegg-5/`.
- **The weights fold reads this tender's weights: price 50, quality 20,
  climate and environment 30.** The headline is `Half the score is not the
  price.`, because `Most of the score` became false at 50. **The `65` on
  the dimension line is derived from the data now**, as the first two
  segments summed, and reads 50. The body's claim that the tender weights
  climate on the 30% floor still holds.
- **The record row carries no reveal.** It sits low in the fold, under the
  gate of the reveal sweep. The snap holds the page there, so the row
  would have stayed at opacity 0. This is the gate trap recorded above.
- **The record is labelled `Earlier`, not `Tenders we took part in`.**
  Arvorealta did not bid on Valdres and no bidder took the offer, so the
  label claims only that the tender came first.
- **A short laptop gets a wider headline and body line** (`max-height:860px`),
  so the extra row costs no height. Measured: the fold is one screen at
  1440 × 900, 1280 × 720 and 1180 × 720 in all three languages. Phones
  scroll freely below 980px; the fold runs about 0.1 screen longer there
  than before.
- **The Norwegian and Finnish are a session's**, with the standing caveat.

### The mark in the bar, 2 December

**At the owner's word, the offer page's bar carries the primary mark**, the
way the brand book's index does: the gold fan, 44px wide, 10px before the
spaced name. It is `assets/img/arvo-mark-1-132.webp`, a 4 KB copy cut from
the 1200px file, because the bar is above the fold on every visit and the
600px file is 39 KB. **`/brand/` carries it too since 8 December**, at
the owner's word, at the same sizes and steps. `/video/` does not yet, so
its bar is the one that differs.

- **On `/brand/` the mark gives the bar room.** The name there ran 68px at
  9px, and the mark that replaces it at 600px and under is 32 to 38px. At
  320 the gap before the action went from its 7px floor to 16px at the
  tightest, which is Norwegian. The mark takes 10px of margin at 600px and
  under, because the bar's 7px gap left it touching the EN chip. Measured
  at twenty widths from 320 to 1920 in three languages: the action keeps
  its full gutter at every one, with no sideways scroll.
- **`/brand/`'s language chips are 22px wide at 620px and under**, under
  the 24px target, and were before the mark. The offer page's chips clear
  it. Not changed here, because it was not asked. **History since 14
  December**: the chips are the home page's now, 34px wide from 561px up
  and 22 to 23px at 560 and under, the same as on `/`.

- **At 600px and under the mark stands alone.** The name stays in the link
  for screen readers. Mark, name, languages and action measured 409px
  against 320 of room at 360, and at 561 the action still ran 7px into
  the gutter.
- **The action's label does not shorten**, so its tracking does: `.08em`
  at 400px and under, `.04em` and no dot under 360. The language chips go
  back to 5px of padding under 360, because at 4px they were 19.8px wide
  and failed the 24px target spacing.
- Measured at sixteen widths from 320 to 1920, in all three languages: the
  action keeps its full gutter everywhere. Finnish is the longest label and
  leaves 11px spare at 320 and 360.

**Two things this crosses, kept here so the owner can decide with them:**

- **The brand book's own size rule.** It says the render stops reading
  below about 96px, and that the flat symbol is the version for anything
  smaller. At 44px, and 32 to 38 on a phone, the pleats are gone and it
  reads as a gold fan shape. The book's own index breaks the same rule at
  44px. The symbol, coloured with `currentColor`, would follow the bar's
  bone and ink like the name does; that is the swap if the render ever
  looks wrong.
- **The signature appears twice.** The close still carries the mark at
  size, and this file argues for `/brand/` that a signature shown twice is
  not a signature. The bar's copy is small and the close's is large, so
  they read as a header logo and a signature rather than as two
  signatures. That is a judgement, not a measurement.

### `/brand/`'s bar and rail are the home page's, 14 December

**At the owner's word, `/brand/`'s navigation takes the home page's
design**, value for value. Two things stay `/brand/`'s own. The colours
are its two chrome states, bone over ink and warm black over paper,
because the grounds are its own. And the bar keeps the page's column,
`--pad`, so the mark still sits on the headline's left edge.

- **The bar.** 18px of air above and below, from 20, and 14px between its
  parts. The name is set at weight 600, from 500.
- **The language chips are pills**, set `clamp(14px,3vw,40px)` off the
  mark. They were square tabs 28px off it.
- **The action's hover is a 12 per cent tint** of its own colour, where
  it filled solid, and it presses to 97.5 per cent.
- **The action no longer leans toward the pointer.** The magnet stays on
  the page's other actions.
- **The phone steps are the home page's.** At 600px and under the name
  hides and the chips sit 10px off the mark. At 560, 400 and 359 the
  mark, the chips and the action step down as on `/`.
- **`.act` is also the close's action and the dialog's**, so the bar's
  own is stated as `.bar .act`, and those two are unchanged.
- **The rail is words with a line after each.** The words are 7.5px
  until hovered, focused or current, then 9.5px with a 38px line.
- **A language switch no longer wipes the lines.** Each word is in its
  own `<span data-t>`, which fixes the bug in *The rail's numbers and
  marker lines have never once rendered*.
- **The numbers 01 to 06 are gone**, because the home page's rail has
  none. They had never rendered anyway.
- **The rail still shows from 1101px**, where the page's folds give back
  its room. It keeps its two colour states, and its dim moves with them,
  so its hover is `max(.7, the dim)`.
- **The skip link is the home page's pill**, in bone and ink.

Verified at twenty sizes from 320 × 568 to 1920 × 1080, in three
languages:

- the action keeps its full gutter, nothing in the bar touches, and there
  is no sideways scroll;
- the rail, with any row current, clears every word and picture on all
  six folds from 1101 to 1920;
- six rail jumps land on the pixel with the snap back on `y mandatory`,
  and the bar and the rail turn ink over the two paper folds;
- the Finnish rail keeps all six lines after a switch;
- there are no page errors.

**Unchanged, and the same before**:

- the chips are 22 to 23px wide at 560px and under, under the 24px
  target, as on the home page;
- the system fold measures 1.02 and 1.03 at 600 and 620 × 900;
- the close measures 1.06 at 320 × 568.

### `/brand/` on the owner's draft (14 December, built as `lab/brand/`)

**Promoted to `/brand/` the same evening, at the owner's word.** This
section was written while the page was the lab, so read `lab/brand/`
and *the lab* below as `/brand/`, and *live `/brand/`* or *`/brand/`
itself* as the page it replaced, which git has. What the promotion did:

- **The head is the live page's.** The title, the description, the
  canonical, and the Open Graph and Twitter tags are the ones `/brand/`
  carried, because they exist for search and for a shared link.
  `noindex, nofollow` is off. The font block is the lab's: the home
  page's faces, so `/brand/` no longer loads Geist.
- **The build is deleted with the lab**: `_tools/lab/brand-lab/`
  (`build.py`, `lab.css`, `lab.js`) and `lab/brand/`. Git has them.
  **`brand/index.html` is edited by hand again**, and the paragraph below
  about the build is history. The comments that named the lab now name
  the page.
- **Every check below was run again on `/brand/` itself** and matched
  the lab: folds, rail, layers, currency, form and hand-off, viewer and
  swipe, fonts, centring, and the alignment test's two paths.

**What went live with it, kept here so it is decided rather than
inherited:**

- **The lock holds from 980px up only.** On phones and on an iPad held
  upright the folds now scroll freely, where the owner's decision of
  14 November kept the lock on every device. An iPad held sideways keeps
  it. That also means the iOS wrong-fold report can now only happen
  from 980px up.
- **Montserrat reads where Geist did**, and the hero's line height is 1,
  where the owner set .88 on 15 November. Both follow the home page.
- **The new copy is English in Norwegian and Finnish** until the owner
  has settled the English. The alignment fold and the footer keep their
  translations. **History since 15 December**: translated, at his word;
  see *One form, three languages*.
- **The page now sells**: €8,000 or CHF 7,325, the credit line, and a
  written audit in 48 hours. The CHF figure is computed, and the
  investment line and the credit's wording are a session's.
- **The audit form is on an indexed page now**, drawing on the offer
  page's 50 Basin submissions a month, with `kind=brand audit`.
- **`15+ years` is his statement**; the gallery's earliest dated
  project is 2014.
- **The search head described the old page.** History since the same
  evening: see the next paragraph.

**The search description and the card were redone the same evening, at
the owner's word.** The title stays, because it exists for search.

- **The description**, in both `description` and `og:description`, is
  `Identity systems above your market's visual standard, for companies
  whose work is ahead of how it is seen. Four weeks, fixed fee. Start
  with a 48-hour audit.` It is 157 characters, under the length search
  shows. It is the page's offer, term and first step, with the owner's
  positioning line in the middle. **It does not call the audit free**,
  because the page does not.
- **The card is `assets/og-brand-2.jpg`**, on the page's interface: the
  hero's water ground, the mark and spaced name, `Brand identity
  systems`, and `Competence everyone can see.` centred in EB Garamond
  with the italic `see`. Centred so a square crop keeps the headline.
  Measured with the type hidden, the brightest 2 per cent under each
  line: headline 8.71:1, label 6.92, name 14.24, address 6.16.
  **History since the same evening**: the card is on the site's one card
  design, under the same name, and the label, the address and the
  three-line headline are gone; see *The social cards*. It never went
  live in this version.
- **It is a JPEG, 96 KB**, where the same card as a PNG is 861 KB,
  because it is a photograph. `og:image:type` and `og:image:alt` are in
  the head. A new name, because a new picture gets one; the old
  `og-brand.png` is deleted, since nothing else used it.
- **`assets/_og/brand.html` loads the site's own fonts**, so it needs no
  outside request, and it no longer uses `card.css` or the editorial
  theme. Since the same evening it does so through `card-2.css`. `render.sh` takes the cards to draw as arguments, writes a
  `.jpg` through Pillow or `sips`, and runs here with
  `CHROME=/opt/pw-browsers/chromium sh assets/_og/render.sh
  brand.html:og-brand-2.jpg`.
- **Platforms keep a card they have fetched.** LinkedIn's Post
  Inspector and Facebook's Sharing Debugger fetch it again on request.

**The owner sent a full draft of the brand page's copy** and asked for a
lab: a copy of `/brand/` carrying it, ignoring what does not match, such
as the wrong email and the draft's navigation. It is a sandbox, so
nothing here binds it, and nothing in it is evidence that `/brand/`
should change until he promotes it.

**It is written by `_tools/lab/brand-lab/build.py`, never edited by
hand.** The script copies `brand/index.html` and applies each change as
a replacement that must match exactly once. It appends `lab.css` last
and puts `lab.js` after the language table. Rerun it after a change to
`/brand/` that the lab should carry. It also checks the comments, the
braces and the dashes, and that the head is a sandbox's.

**Where the draft went.** `/brand/`'s design and fold order are kept, and
the draft's words fill them:

- **The hero** takes the draft's eyebrow, its standfirst, the
  single-bar field with its note, and the three-figure strip on the
  hero's floor. **Its headline is `/brand/`'s own since the owner's
  second pass**, and the strip's first figure is his own since his
  third: see below. **It is centred since his fifth pass**, where
  `/brand/`'s hero is held to the left half.
- **The alignment fold is unchanged.** The draft has no counterpart, so
  it keeps its copy and its three languages.
- **The system fold is `Architecture`.** The four layers are one list
  of names, and the pictures beside them are the lockup, three type
  roles, the 10/20/70 band and the Turvatikas card. The water frame left
  to make room for the type cell. The type cell names no typeface.
- **The result fold is `The standard`**: the three tiers on a dark glass
  panel over the dew, and the pull line under them.
- **The gallery is `Selected work`** with the draft's headline. The
  gallery itself is unchanged.
- **A new fold, `Investment`**, holds one offer, the identity system,
  with a EUR and CHF switch. It held the draft's two tracks for its
  first hour.
- **The close is `Start with evidence`.** The footer is unchanged.
- **The intake is the audit request.** It has a track (identity system,
  document system, free diagram test), name, work email, website, the
  gap, and the NDA line. The hero's field carries an email or a web
  address into it. The identity system's button opens it on that
  track.
- **The bar's action reads `Request brand audit`.** The rail is seven
  rows: Open, Alignment, Architecture, Standard, Work, Investment, Start.

**What was left out, and why:**

- **The three case studies**, `Verdant Infrastructure`, `Kallio
  Precision` and `Sorenson & Vance`, with their outcomes. They are not
  clients, and a named client with a result that did not happen is the
  invented proof this file says cannot be recalled. The real gallery
  stands in their place under the draft's headline.
- **`ISO 27001`**, for the reason recorded on the home page: a reader
  takes it as a claim of certification.
- **`encrypted queue`**, because nothing here can show it, the same
  reason `encrypted EU storage` left the home page.
- **GBP and the UK.** The currency switch is EUR and CHF, as on the home
  page. `hello@` is `atlas@`. The draft's navigation links and footer are
  not taken.
- **The diagnostic reticle and the proportion-grid toggle.** The first
  labels a graphic the page does not have. The second would draw a
  construction grid over clients' marks that nobody has measured.
- **The section numbers in the eyebrows**, because the alignment fold
  sits between the hero and `Architecture`. **History since his fourth
  pass**: every fold is numbered now, the alignment fold included, as on
  the home page.

**Edited only where this file's rules ask**: no dashes, British spelling
(`calibre`, `recognise`), sentence case for the layer titles, and
`4-6` for the ranges.

**The owner's first pass, the same day.** Four changes, at his word:

- **The only price on the page is €8,000** (history since 15 December:
  `/brand/` carries all three; see *The offer, settled on 15
  December*), the identity system's, which
  is the ladder's own figure on `/bid-visuals/`. The draft's €9,500 is
  gone, and so is the diagram pack's track with its €850, its `CHF 775`
  and its 60-day credit. **`CHF 7,325` is computed, not his**: €8,000 at
  about 0.915, rounded to the nearest 25, the home page's own rule. The
  fold is centred, the figure at `--t-figure`, and the card holds the
  offer on the left and its five inclusions on the right. Its line under
  the headline, `The complete identity system, at one fixed fee agreed
  before the work starts.`, is a session's, because the draft's line
  offered two tracks. The build fails if `9,500`, `850`, `775`, `8,700`
  or `60 days` reach the page.
- **A centred fold is not moved off centre for the rail.** `/brand/`
  gives the rail its room on the right only, which put the alignment
  test 43px left of the screen's centre at 1440, and live `/brand/`
  still does. In the lab every centred fold (the alignment test, the
  standard and the investment) takes the rail's room on both sides, so
  its centre is the screen's. A left-anchored fold (Architecture and the
  gallery) keeps its left edge on the bar's mark and stops short of the
  rail on the right. The room is one token, `--railroom`: the rail's
  offset plus 165px, its widest row when current, so it no longer grows
  with the column's margin on a wide screen.
- **The Architecture pictures fill the fold's media side, top to
  bottom.** They measured 540 × 345px at 1440 × 900 and measure
  647 × 756 now: 45 per cent of the screen's width and 38 per cent of
  its area, where the owner read a quarter. The lockup runs across the
  top, the type roles and the proportion sit side by side, and the
  printed card runs across the foot at its own 16:9, so nothing in it is
  cropped. The media column is the wider of the two, 1.2 to the text's
  0.8. **The four layer names carry no description and no toggle
  mark**, and the four descriptions are deleted from `lab.js`; git has
  them. At rest every picture shows at full strength. A name picked,
  hovered or focused lights its own picture and dims the other three to
  30 per cent; picking it again lets them all back.
- **The hero's first figure is `17`, `Identities designed since 2014`,
  `Every one in the work below`**, in place of `70/20/10`, which the
  Architecture fold already shows. The build reads both numbers from
  `/brand/`'s `GALLERY`: the projects in the field, Arvorealta's own
  mark left out because it signs the close, and the earliest year among
  them. So a project added to the record moves the figure on the next
  build. The wording is a session's. **History since his third pass**,
  which replaced it with his own words.

**The owner's second pass, the same day.** His words: credits never
expire; he will fix the English himself before it is translated; the
hero's headline is `Competence everyone can see`; the gallery did not
work; and he wants to change the picture by swiping, not only by the row
of thumbnails.

- **The credit is on the card**, under the fee: `Fees already paid for a
  diagram pack or a document standard are credited in full. Credits
  never expire.` The diagram pack's credit is his draft's, which said
  within 60 days; the never is his. The document standard's is the
  ladder's own. The wording is a session's. **The home page sells the
  diagram pack and does not mention the credit.**
- **The headline is copied from `/brand/` by the build**, with its hand
  breaks, its italic `see` and its Norwegian and Finnish, so it follows
  the live page. It sets at the display size and, on a short screen,
  at 10.5 per cent of the height, 9.8 at 780px tall and under, where the
  hero's air and the price card's rows tighten too. Every fold measures
  1.00 from 1024 × 700 to 1920 × 1080 in all three languages.
- **The gallery's viewer was broken in the lab, and live `/brand/` was
  not.** The lab's visually hidden helper was called `.vh`, and `.vh` is
  also the viewer's header row on `/brand/`. So opening a picture hid
  its title and close button, and the strip of thumbnails filled the
  screen as tall slices. On a tablet nothing could close it. **It is
  the fifth time on this page that one class name has meant two
  things**, and the first in a lab. The helper is `.sr-only` now, and
  the build refuses any class the lab brings that `/brand/` already
  uses.
- **The picture changes by swiping.** A touch or a pen swipes it, a
  mouse drags it, one sideways stroke on a trackpad moves it one step,
  and the arrow keys work while it has focus. It wraps at both ends and
  follows the finger a little before it settles. A swipe never opens the
  viewer; a tap still does. The stage takes `touch-action: pan-y`, so a
  vertical swipe still scrolls the page. The viewer already took a touch
  swipe and now takes the trackpad's stroke too. All of it is in
  `lab.js`; `/brand/`'s gallery code is unchanged.

**The owner's third pass, the same day.** Two changes, at his word:

- **The identity system's term is 4 weeks, a fixed deadline,
  everywhere.** In the lab the strip reads `4 wks` and the price card
  `4 weeks · fixed deadline`, where both said 4 to 6. **The same term
  replaced `14 days` on the live pages that sell the identity system**:
  `/bid-visuals/` in its three languages (`4 weeks`, `4 uker`,
  `4 viikkoa`), `reference/`, and the brand book's price columns. See
  *The pricing ladder*. The build now fails if `4-6` reaches the lab.
- **The hero's first figure is his own**: `15+ years`, `Identity
  systems`, `Check portfolio below`. The build no longer counts the
  gallery. **The note invites a check the record does not fully
  answer**: the earliest dated project in the gallery is 2014, twelve
  years back. The figure is his statement about his own practice, so it
  stands; a dated project before 2012 in the gallery would back it.
- **The card's fixed term wraps under the fee** where the card's left
  column is under about 360px wide, which put Investment at 1.03
  screens at 1133 × 700. The short-screen trim tightens the card's
  rows, and every fold measures 1.00 from 1024 × 700 to 1920 × 1080
  again, in three languages.

**The owner's fourth pass, the same day: the lab's type follows the
home page's rules.** Every value below was read off the home page's own
classes and its rendered styles at 1440, then stated last in `lab.css`,
in one block headed *Type, on the home page's rules*. Two steps, 640px
and 1024px, the home page's `sm` and `lg`.

- **The faces are the home page's, loaded the home page's way.** The
  build copies the `@font-face` rules out of `_lab/bid-visuals/index.html`
  in place of `/brand/`'s two font stylesheets. **Montserrat** reads,
  at 400 and 500. **EB Garamond** displays at 400, with Google's italic,
  which is the home page's, on one word to a headline. **Geist Mono**
  labels at 400. 600 stays on the bar, the rail and the skip link, as on
  the home page. Geist is no longer loaded.
- **The display sizes are the home page's:**
  - the hero 60px, on its three hand-set lines, with a line height of 1;
  - section headings 36px, and 30px under 640;
  - the close 48px, and 30px under 640;
  - titles 26px, and 24px under 1024: the four layer names, the card's
    name and the pull line under the tiers. The pull line is upright
    now, because the home page spends italic on one word in a headline
    and nowhere else;
  - the fee 72px, and 48px under 640.
  - On a phone the hero's widest line fills the column, at most 3.5rem,
    the way the home page sizes its own: 56px from 320 up.
- **The reading sizes are the home page's:**
  - the line under a headline 16px, and 14px under 640;
  - body 15px, and 14px under 1024: the tiers and the inclusions;
  - small 14px, and 12px under 640: the credit, `Best for`, the
    alignment note, the dialog's intro and the NDA line;
  - the finest 12px: the strip's notes and the dialog's hints;
  - every line at 1.625.
- **Every label is Geist Mono at 400 in tracked capitals.**
  - **Eyebrows** are 11px at .14em.
  - **The price card's labels** are 11px at .16em, in amber.
  - **The finest labels** are 10px at .12em: the gallery caption, the
    form's labels and `Best for`.
  - **The currency pills** are 11px at .1em, 500 when chosen.
  - **The footer** is 10px at .14em, and its mail address is not in
    capitals.
- **The eyebrows are a numbered spine, 01 to 07**, as the home page's
  are. The number is a `data-n` attribute written by CSS, because
  `setLang` rewrites the eyebrow and would take a number in the text
  with it.
- **Every action in the page's body is Montserrat at 500 in sentence
  case**, at .025em: 14px, and 12px under 640. The hero's pill is 12px
  from 640, 14px under. The dialog's send is 12px at 600. The bar's
  action stays mono, as on the home page.
- **Label colours follow the home page's rule on a flat ground**: amber
  on ink, bronze `#7A5530` on paper.
  - **The close's eyebrow was amber on paper**, which measures 2.4:1
    and which the brand book bars. It is bronze now. The alignment
    fold's took bronze from the brick, which is the darker of the two.
  - **Over a photograph a label takes bone**, this site's rule for type
    on a picture. Amber measured 3.47:1 at its median under the hero's
    eyebrow on a phone, and 2.21 under the dew fold's. Bone measures
    6.66 and 5.41. So the hero's eyebrow is bone at 85 per cent, the
    strip's figures full bone and its labels bone at 72 per cent. The
    dew fold's eyebrow is full bone. That eyebrow still reads 2.37:1 on
    a phone, where the dew's sun sits behind it, which is the cost
    recorded for that fold.
- **Not changed:**
  - the bar and the rail, which were the home page's already;
  - the answer `They look the same`, sized to the lockups beside it;
  - the specimen in the Architecture fold, which sizes itself to its
    cell, though its reading line is Montserrat now.
- **One owner decision this reverses, in the lab only**: `/brand/`'s
  hero line height of .88, his of 15 November. The home page sets its
  hero at 1, and the lab follows it.
- **The fee at 72px and Montserrat's wider lines** put Investment at
  1.04 screens at 1133 × 700. On short screens the card's offer column
  takes 1.2 of the width to the list's .8, and the fold fits again.
- Measured after, in three languages: every fold 1.00 from 1024 × 700
  to 1920 × 1080. At 1024 × 600, the recorded exception, the hero is
  1.08, the standard 1.06, Investment 1.10 and the close 1.02. On a
  phone the hero runs 1.08 screens at 390 × 844, where it was 1.02;
  the folds scroll freely there. The rail jumps, the layers, the
  currency switch, the form and the viewer work as before. The only
  font files requested are the home page's four, with no failed request
  and no page error.

**The owner's fifth pass, the same day: the hero is centred.** Every
object in it sits on the screen's centre line: the eyebrow, the three
hand-set lines, the standfirst, the field, its note and the strip of
three. All of it is in the last block of `lab.css`, *The hero, centred*.

- **It takes the rail's room on both sides from 1101px up**, like the
  lab's other centred folds, so its centre is the screen's and the rail
  fits around it. Measured in three languages from 320 to 1920: every
  line of the headline and every other object within half a pixel of the
  centre; the nearest word 60px clear of the rail at 1101, 100px at
  1440.
- **The inner box states its width**, `min(100%, 52rem)`, because a
  centred grid item shrinks to its content.
- **Each item of the strip is centred in its own cell.** On a phone the
  figure and its label share a line and the note sits under them, so
  each item keeps the two rows it had.
- **The note under the field breaks only after one of its dots**: the
  spaces inside each item, and the one before each dot, are no-break
  spaces in the string, and the line is balanced. Centred, it broke as
  `No pitch` / `deck` on a phone.
- **`/brand/` holds its hero to the left half so the type never meets
  the brightest part of the water.** Centred, it was measured over the
  water instead, with the type hidden so the strips sample the picture,
  bone over the poster frame at 1920, 1440, 1280, 820, 390 and 320. The
  brightest 2 per cent, against the left-aligned hero at 1440, 1280, 820
  and 390:

  | | centred | on the left |
  |---|---|---|
  | headline, full bone | 6.34 to 8.27 | 7.11 to 10.06 |
  | eyebrow, bone at 85% | 5.81 to 7.87 | 5.52 to 9.62 |
  | standfirst, bone at 60% | 3.18 to 3.67 | 3.28 to 3.84 |
  | note, bone at 75% | 4.86 to 7.08 | 4.86 to 7.33 |
  | strip, all three lines | 6.68 and up | 6.68 and up |

  The headline loses about a quarter of its margin and still clears the
  3:1 display type needs by double. **The standfirst was already under
  4.5:1 at its brightest 2 per cent on the left**, and is about the
  same centred; its median is 4.29 to 5.06. If it needs more, bone at
  80 per cent is the step this file takes for quiet lines over a
  photograph.
- **The strip carries no reveal now.** It sits on the hero's floor,
  under the reveal sweep's gate on a tall screen, so at 1440 × 900 and
  1920 × 1080 it stayed at opacity 0 until the four-second deadline.
  That was there before the centring: the gate trap this file records
  for the tender record row.
- Measured after, in three languages: every fold the same height as
  before at 21 sizes, 1.00 from 1024 × 700 to 1920 × 1080; no sideways
  scroll; the rail jumps, the layers, the currency switch, the form and
  its hand-off work, with no page error and no failed request.

**What still differs from the rest of the site:**

- **The page promises a written audit in 48 hours**, a new free step.
- **The form still offers three tracks**, the identity system, the
  document system and the free diagram test, with no price on any.
  **History since 15 December**: the form is the work email and one
  document, with no tracks.

**The lock holds from 980px up only.** The draft carries about twice
the words of `/brand/`, and a phone cannot show them one screen per fold
without hiding some. So below 980px the folds scroll freely, as the
first home lab did. Every fold measures 1.00 from 1024 × 700 to
1920 × 1080, with any layer picked. The exception is 1024 × 600, where
`/brand/` itself runs over: the hero, the standard and the close there,
as before; Architecture and Investment fit now.

**The new copy is English in all three languages** until it is approved.
The alignment fold and the footer keep their translations. **History
since 15 December**: translated.

**The intake posts to the offer page's Basin form**, with `kind=brand
audit`, so it draws on the same 50 a month.

Verified at 1440 × 900 and across the sizes above:

- every rail jump lands on the pixel with the snap back on;
- the rail clears every fold from 1101 to 1920 with any row current,
  in English and Finnish;
- the alignment test, the standard and the investment are centred on the
  screen to the pixel at 1440;
- on an iPad and a phone, touch swipes step the picture both ways and
  wrap, a short one does nothing, a tap opens the viewer and its close
  button closes it; a mouse drag, a trackpad stroke and the arrow keys
  each move one step, and a full wheel still scrolls to the next fold;
- there is no sideways scroll from 320 up;
- the CHF switch, the field's hand-off and each track's button work;
- a bad email is marked on its own field;
- a full form posts every field and shows the thanks;
- there are no page errors and no failed requests.

### `lab/home/` — the homepage with the nine fixes, a sandbox (2 December)

**Deleted on 14 December, at the owner's word**, with
`_tools/lab/build_home.py` and `_tools/lab/home.css`. This section and the
four after it about `lab/home/` are history; git has the files.

**The owner asked for every item of the 2 December assessment built into a
lab.** It is a sandbox, so nothing here binds it and nothing in it is
evidence that `/` should change until he promotes it. The assessment was
also meant to draw on a reference page, explee.com, and **that page could
not be read from this container**: Cloudflare and two 403s refused it, and
reading it through the Wayback Machine was refused by the session's
permission system as a way round the block. The reference items waited
for screenshots or pasted text from the owner. **The screenshot came on 4
December**: see *The core design reference* near the top of this file.

**It is written by `_tools/lab/build_home.py`, never edited by hand.** The
script copies `index.html` and applies every change as a literal
replacement that must match exactly once, then appends `_tools/lab/home.css`
last. So a change to the live page that moves one of those strings fails
the build loudly instead of shipping a lab that differs somewhere nobody
looked. **Rerun it after any change to `index.html`**; that is what keeps
the lab from falling behind. It also checks the comment and brace counts.

What the lab changed, against the nine items. **Since 3 December most of
this list is history**: the lab follows the owner's two sketches, and
*`lab/home/` rebuilt to the owner's sketches* below says what holds now.

- **The bar carries the mark**, because `index.html` on this branch does.
- **The head** is a sandbox's: `Lab: home`, `noindex, nofollow`, no
  canonical and no Open Graph or Twitter tags. The second `<meta
  description>` is gone, and so are the preloads for EB Garamond italic
  (42 KB) and latin-ext (114 KB), which the page never draws.
- **The hero names what is sold.** Eyebrow `Tender documents and brand
  identity`; the standfirst opens with the brand book's own line,
  `Arvorealta designs the documents and marks a company is judged by.`
  The headline is unchanged. The gate's first item reads `Manufacturers in
  public tenders, and law firms with a new name.` The second action is
  `See the work` and goes to the new fold.
- **A new fold II, `#work`, on ink with paper plates**: the redacted
  sample's first sheet linking to `/annex/sample/`, the Turvatikas before
  and after linking to `/brand/`, the anonymised review finding (three
  manufacturers offered a ceiling where the tender asked for a floor), and
  a row of nine client names already public on `/brand/`. No count, so
  nothing goes stale.
- **The tender fold leads on method**: `How we read a tender` /
  `Every tender hides its points.` / `In this one, 30 sit on four answers.`
  The closed state's own strings are untouched.
- **A new fold V, `#how`, on paper**: three steps, then who reads the page
  and what happens to the file, with the action beside them.
- **The ladder argues its lead again** with a faint panel behind the middle
  column, drawn by `::after` so the shared rows do not move. The lede adds
  `You pay once you have approved the final files.`, the promise the owner
  already makes in every reply, and runs the full width from 980px up so it
  stays one line.
- **The identity tier's note reads `Can be the first step.`** That
  changes the offer, not a price: the live note says to take it once the
  document standard has proved itself. **It is the owner's decision.**
- **The close's mark sits on the text's left edge**, not the screen's
  middle, and the close body loses `At zero cost.`, which repeated `For
  nothing.`

**Fold II is the owner's framework, drawn as two roads (3 December).** It
was held on the branch through four passes and went live at
`/lab/home/` on 3 December, at his word, so he could see it online;
`/` is unchanged. His sketch put purpose, brand and documents on
one line of clarity, with a loop between each pair where time is lost and,
to the left, the line resolving into time back and beauty, which returns
to the purpose. His rule for the fold: **the proof is seeing the big
picture, the assets are a shallow layer of proof, and document output is
no proof, because anyone can produce it.** So the sample annex and the
review finding left the fold and the client names stayed as the shallow
layer. His answers, which the drawing and the copy now follow:

- **The money loop is a brand built to sell**, sales put above purpose.
- **The curls on the return arrow**: beauty is tied to the purpose, and few
  see it because of a mentality of lack. So the way back is a faint dashed
  amber line, labelled `Beauty feeds the purpose`, that brightens only
  while the dot travels it.
- **Documents deliver more than the information**: hierarchy, sequence,
  taste and alignment to the purpose. The rule reads `Documents are never
  just the information.`
- **`Loose intel` is meant**: information not tied to a straight line of
  decisions. It is not `lost intel`, which this file and the first
  drawing said for a day.

**It is drawn in the language of his amber reference, after his red-ink
pass on the x-ray version, since the same day.** He marked up a still of
that version and sent a second reference: amber planets on a line, a big
ruler arc with tiny numbers, dotted contours, particles and fog. What his
corrections changed:

- **Three steps, not four.** Purpose, brand and documents are planets on
  one straight line. `Beauty` as a fourth row, `Time back`, the letters
  A to D and the whole right-hand column (`Time lost`, `Exposure to
  error`, the lap counters) are gone.
- **The two vertical lines are named.** The straight line is titled
  `Clarity line`, set on its side and centred on it. The arc on the left
  is `Beauty`, set along its outside, with `Few see this line` along its
  inside, which he kept.
- **The loops are weak lines, not circles.** Each leaves the clarity line
  between two steps as a dashed line that breaks up and fades along its
  length, named `Loop` on the line, and dies before its sentence.
- **Everything is the brand's amber**, with the names in paper.
- **The quiet data he asked for, none of it read**: a big round ruler
  whose arc crosses the leaders, its very small numbers set between the
  label rows so none sits on a line; planets in chamfered brackets; a
  scale beside the clarity line; beside each step its number, a short
  bright bar and a row of dots; under each label a row of dots and a
  hairline; particles, fog and two dotted contours.

**His second pass, the same day, changed six things:**

- **The loops are an aside, not a step.** Each loop's label is one small
  sentence in sentence case, his words: `Building to sell first can break
  this link.` and `Having loose intel can break this link.` It is 9 units
  in amber at 70 per cent, against 14 for a step's name, and takes two
  lines on a phone. The sub-lines `Money · sales · prestige` and `Rework ·
  a loose pipeline` are gone.
- **The three names float.** Purpose, brand and documents sit at three
  different places, off one column and off their rows (wide x 806, 716,
  762; phone 224, 210, 196), and drift a few units each on its own period
  while the drawing runs. Each name's bar and box stay put; only the words
  move. Still under reduced motion.
- **The planets are one size, flat and ringed.** No gradient and no rim
  stroke: one flat amber disc (13 units wide, 9.5 on a phone, about 30 per
  cent under the old large ones), its glow kept, and a ring round it.
- **The square brackets along the beauty line are gone**, with the code
  that lit them.
- **`Clarity line` is the title**, at his clarification that he meant the
  words `clarity line`, not `clarity` alone: 7.5 units, regular weight,
  `.62em` of tracking, paper at 50 per cent, so it is a quiet thing.
  `Beauty` keeps its own setting, which he has not asked to change.

**His third pass, the same day: both lines are orbits**, closer to the
amber reference. Several bullets above describe the straight version and
are history where they say otherwise.

- **The clarity line is an orbit.** It is the left side of a circle whose
  centre sits off to the right (wide 500, 215, radius 260; phone 430,
  230, radius 360), faint round the whole drawing and full strength from
  purpose to documents. The three planets sit on it, so they no longer
  share one column. Its ticks run outside it and stop where the planets
  sit and at the drawing's own edges. `Clarity line` is set along it, on
  the outside, centred.
- **The beauty line is the round ruler, as an orbit inside the first**
  (wide 1040, 215, radius 420; phone 700, 230, radius 545). It is drawn
  the way the reference draws its ruler: a band of round dots, a faint
  rule inside it, ticks outside it, very small numbers turned along the
  arc between the crossings, and a scatter of short dashes. There is no
  separate ruler any more. Every step's leader crosses it, with a short
  bright bar at the crossing, and then bends to its name.
- **`Beauty` reads `Beauty line`**, matching `Clarity line`, both set
  along their orbits at 7.5 units with `.62em` of tracking. `Few see this
  line` runs along the same orbit, between brand and documents. **The
  rename is a session's** and waits for his word.
- **The shapeless background is gone**: the fog, the two dotted contours
  and the plus marks. What is left of the texture is the particles and
  one glitter band across the drawing, as in the reference.
- **The loops sit between the two orbits.** Each still leaves the
  clarity line as a weak line and dies before the beauty line, with its
  sentence on two lines in the gap.
- **The planets lose their brackets**, at his word, to come closer to the
  reference: each is the flat body in its glow, a ring at 6 units and a
  fainter second ring at 12 (4.5 and 9 on a phone), both brightening as
  the pulse passes.

**The motion is a readout.** A pulse runs down the clarity orbit with a
scan line beside it; each planet it passes flares and its leader carries
a bright bar to the label. At documents it crosses to the beauty orbit,
climbs it, which fills behind it, and comes back to purpose with a ring.
Each step fires at its own distance along the orbit, `data-at`. A cycle is about 6 s. **The loops never arrive**: their broken
lines waver in place and a dot goes out along each and comes back. The
ruler turns about a degree each way. It runs only while the drawing is
half in view, stops and resets when it leaves, and never runs under
reduced motion. **Nothing is hidden at rest.**

It is one function, `_scan()` in `_tools/lab/build_home.py`, drawing two
SVGs from two geometries: wide (viewBox 40 0 960 430, left-aligned and
capped at 47svh, replaced on 3 December by the full geometry below) and
tall below 900px (360 × 446). The two orbits are
`orb` and `beauty` in each geometry. The names are Geist
Mono capitals at 500, the heaviest weight the site ships. The ruler's
numbers and the step numbers are not translated. Verified: seven folds at
one screen at 1920 × 1080, 1440 × 900, 1280 × 720, 1180 × 720 and
1024 × 768 in three languages, the rail clear, no page errors, the
drift running and still under reduced motion. **`Few see this line`,
`Beauty line`, the sub-lines and the paragraph under the drawing are a
session's wording** and wait for his approval.

**A dotted amber underline (`.draft`) marks a promise only the owner can
make**: since 3 December, `No records kept. Reply within 24h.`, the two
FAQ answers that repeat it, and the identity note. The 30-day deletion
line and the who-reads-it line left with the fold that carried them. **Check each before promoting**; a promise shipped by accident is
worse than invented proof, because a client will hold you to it.

**New and changed copy is English in all three languages** until the owner
approves it. `setLang` reads a flat `LAB` object first, and the rendered
strings are set in every language. Translating once, after approval, is
cheaper than translating twice.

**Not in the lab:** Swedish, because the copy should settle in English
before a fourth language is written; the social cards, which are rendered
images; and the outreach's five-working-day turnaround, which contradicts
the ladder's 14 days and is a decision, not a layout.

Measured: all seven folds at exactly one screen at 1920 × 1080, 1440 × 900,
1280 × 720, 1180 × 720 and 1024 × 768 in three languages; no sideways
scroll down to 320; the new grids clear the rail; the rail lands on
`#work`, `#how` and `#price` with the snap back on `y mandatory` and the
chrome on the right colour; 18 of 18 reveals; the dialog opens with focus
in the email field. **The hero video and the paper loop cannot play here.**

### `lab/home/` rebuilt to the owner's sketches (3 December)

**The owner sent two hand sketches of the page's copy and structure** and
asked for the readout's text beside it, larger, the client names gone,
and the readout taking the whole fold with a parallax. The lab is five
folds now, each one screen from 980px up:

1. **Hero.** `Identity systems` / `Health is looks.` / `Competence shows in
   your signature documents.` / `Have a higher standard today.`, then a
   pill field, `Your URL`, with `Free assessment` under it. **It stays on
   the live page's left column, not the sketch's centre**: centred, the
   stack lands on the man's white shirt, the one bright object in the
   photograph. The gate strip and the two actions are gone. On a phone the
   words carry a soft shadow, because the crop puts his sleeve under the
   standfirst there.
2. **How does it work** / `Clarity first.` The readout fills the fold
   beside its text. Its cell bleeds to the left edge of the screen, the
   drawing sits against the text, and its orbits run 90 units past its own
   height (`ext`), so a taller screen gets more line, not empty space. The
   geometry is `FULL`, viewBox 120 0 910 720, about 1.26 to 1, which is the
   shape of the space at 1440 × 900. The paragraph is split in two and set
   at 16.5 to 21px. The row of client names is gone.
3. **Open now** / `Tenders on our radar today.` Three cards: Valdres on the
   left with a `Closed` stamp, Søre Sunnmøre in the middle with its clock
   and rail, and a dashed card on the right with a radar sweep for the
   next one. Then a filled pill, `Free bid review`, and `No records kept.
   Reply within 24h.` On a phone the open tender comes first. The clock no
   longer writes the fold's heading, only its own card.
4. **Tiers** / `Our systems in different levels.` The three tiers as they
   were, with the lede and the free-step line under them removed.
5. **It's on** / `Find the next level with zero risk.` Five questions in
   one accordion (only one opens at a time), then the footer. The
   signature mark, the body line and the action left this fold.

**The weights fold and the how-it-works fold are gone**, because the
sketches do not carry them. Every line of script that wrote to the weights
fold is removed or guarded, which is the trap this file records: a node
removed while something still writes to it takes the page down.

**Two free steps share one dialog.** The hero's field and the bar's action
open it as `Free assessment`: website address and email, no file, posted
to Basin as `url` with `kind=assessment`. `Free bid review` opens it as
the old page upload, with `kind=bid review`. The bar's action reads `Free
assessment` now.

**The parallax is three depths and the drawing is not one of them.** The
far dust moves most, the glitter band about half as much, and the ruler a
little against the line it measures. The planets, the leaders and the
text stay still, because they have to stay in register with each other.
It follows the fold's place on the screen, which shows while the snap
carries it in, and the pointer where there is one, which shows at rest.
It is eased, runs only while the fold is on screen, and is off under
reduced motion. The texture moved out of the drawing into the fold's sky
to make this possible.

**What waits for the owner:**

- **`No records kept` is not true by default.** Basin keeps a submission
  for 30 days. It holds only if each one is deleted from Basin once it has
  been answered.
- **`Reply within 24h` is a promise**, and the outreach still carries five
  working days for delivery. A reply is not a delivery, but a reader may
  read it as one.
- **The FAQ is a session's wording**, and so are the dialog's assessment
  lines and the empty card's `Next` and `On the radar`.
- **Every headline carries a full stop**, which the sketches do not show.
  They come off on his word.
- **`Our systems in different levels` is set as he wrote it**. The usual
  preposition is `at`.
- **The tiers keep their columns**, the owner's decision of 15 November,
  where the sketch draws three boxes.

Verified: five folds at exactly one screen at 1920 × 1080, 1440 × 900,
1366 × 768, 1280 × 800, 1280 × 720, 1180 × 720 and 1024 × 768 in three
languages; nothing under the rail; no sideways scroll down to 320; the rail
lands on all five with the snap back on `y mandatory`; 15 of 15 reveals;
both dialog modes validate and post the right fields; one FAQ answer open
keeps the close at one screen at 1280 × 720; no page errors.

### `lab/home/` after the design assessment (3 December)

**The owner asked for the sketch build assessed with every design skill,
then said do it all.** `taste-skill`, `ui-ux-pro-max`, `design-critique`,
`accessibility-review` and `ux-copy` were run against it, and every item on
the list they produced is built. The section above says what the sketches
asked for. **Where the two disagree, this one holds.**

Fold by fold:

1. **Hero.**
   - **The headline is `Health shows.`**, a session's line, in place of
     the owner's `Health is looks.`. It waits for his word; restoring his
     is one string, `lab.h1`.
   - **The field has a visible label above it**, `Your website`, and no
     caption under it. The placeholder was the only label before, and it
     vanishes once a reader types.
   - **On a phone the headline is larger** (55px at 390) and the stack
     sits on the floor of the frame rather than in its middle.
   - **The video waits for the page.** It is `preload="none"` and mounts
     only after `load` and an idle callback, so the page weighs **427 KB
     when it loads, against 3.6 MB**. The 3.1 MB loop follows. On
     Save-Data or a 2G or 3G connection it is never asked for, and the
     photograph is the hero.
2. **How it works.** `Clarity first.` sits over the text column on the
   right, not over the drawing, and the eyebrow is gone. The second
   paragraph is plain: `Step off the line and time is lost in loops. Stay
   on it and the time comes back, with room for beauty. A mentality of
   lack never sees that part.` The drawing's labels are about 20 per cent
   larger in both geometries.
3. **Tenders.**
   - The `Open tender` tag and its dot are gone from the main card.
   - The Norwegian title moved into the notice link, as its quoted second
     line.
   - **The empty card is a sign-up**: `Tell me when the next one opens.`,
     an email field and `Notify me`, posted to Basin with `kind=tender
     alert`. **That is a new draw on the 50 a month, and a promise**:
     someone has to write to every address when the next tender opens.
   - **`No records kept.` is off the page**, because Basin keeps every
     submission for 30 days. `Reply within 24h.` stays, marked as a draft.
   - The `Closed` stamp is `#7A3D38` at full strength, 6.2:1 on its card.
4. **Tiers, as a ladder.** **This crosses the owner's 15 November
   decision** that the tiers stand as level columns. From 980px up each
   column steps up from the one before by half the headline's height, so
   €8,000 sits highest, and a thin amber arrow runs from each price to the
   next with the credit on it: `€600 credited`, `€2,400 credited`. Below
   1180px the word drops and the figure stays; below 980px the tiers stack
   and the arrows go. Restoring the columns is deleting the `--step`
   translations and `.lx-cr`.
   - The headline reads `Our systems at different levels.`
   - The quiet lines are bone at 72 and 74 per cent, **8.5:1 and 8.9:1** on
     ink-2. The eyebrow is gone, and one `Free assessment` sits under the
     row in place of the free-step line.
5. **Close.** The `It's on` eyebrow is gone. **The URL field is back under
   the headline**, so the page ends on the action it opens on, and the
   questions stand beside it from 980px up. The third answer no longer
   promises that nothing is kept.

Across the page:

- **Two eyebrows, not five**: `Identity systems` on the hero and `Open now`
  on the tenders.
- **Headings on folds three to five are left-aligned**, against the
  sketch's centred ones, because a centred head over left-aligned cards
  reads as two systems.
- **No label under 11px.** The rail, the chips, the bar's action, the
  clock's units, the timeline labels, the footer and the dialog's labels
  all came up from 9.5 or 10.
- **Eight sizes, spent by role**, from fifteen: 11 labels, 13 small, 15
  body, 20 lead, 24 card titles, 34 figures, 52 headings, 96 display, at
  1440. They are appended last in `home.css`, because the live page's
  ladder steps its own sizes down at 920px tall and would otherwise win.
- **One pulsing dot**, the eyebrow's. The dots on the gradient buttons are
  off.
- **Each form error sits under its own field**, with `aria-invalid` and
  `aria-describedby` on the field and focus moved to it. An error with no
  field falls back to the foot of the dialog. The tender alert does the
  same.
- **Language chips and footer links are 24px targets** on a phone.
- **The rail's clearance is one token, `--railc:196px`**, the room its
  widest label needs, used by every block that has to stop short of it.

**New and changed copy is English in all three languages**, as before,
until he approves it.

**One fault worth keeping, because it recurs: a pill field in an auto grid
track takes the input's intrinsic width.** On a phone the hero's pill ran
past the screen and pushed the standfirst with it, while `scrollWidth`
reported no sideways scroll, because the hero clips. `grid-template-columns:
minmax(0,1fr)` on the form and `width:0` on the input fix it. The close's
copy also needed its wrapper stretched, or it shrank to the button.

**Not done:** the bar is transparent on phones on all three live pages, so
text scrolls under it. That is the site's chrome rather than this lab's.

Verified:

- five folds at exactly one screen at 1920 × 1080, 1440 × 900, 1366 × 768,
  1280 × 800, 1280 × 720, 1180 × 720 and 1024 × 768 in three languages,
  the rail clear, no page errors;
- no sideways scroll at 390 and 320, the bar's action keeps its gutter, the
  chips are 24px;
- the assessment dialog marks an empty address, an empty email and a bad
  email on their own fields and focuses each; a full form posts `url`,
  `email` and `kind=assessment`; the bid review marks the email, then the
  file;
- the alert marks an empty email, posts `kind=tender alert` and shows its
  thanks;
- with any one answer open, the close is one screen at 1280 × 720,
  1180 × 720 and 1024 × 768;
- under reduced motion there is no video and no snap, and every reveal
  shows.

**The video still cannot play in this container.** Check a real browser.

### `lab/home/` as one sky (3 December, later)

**The owner's ask, after the offer assessment:** solve the offer; go back
to the original typography and alignment; carry fold two's animation over
the whole page; and make the scroll a trip downstream from the logo, from
the sun shining to a structure of smaller stars. One ask everywhere.
**Where this section and the two above disagree, this one holds.** `/` is
unchanged.

**The offer, solved in the lab:**

- **One ask, `Free score`.** The hero's field, the bar's action, the
  button under the tenders and the close's field all open one dialog:
  website address and email, posted to Basin with `kind=document score`.
  The bid review (a page upload) and the tender alert are gone, so there
  is one free step and one deliverable.
- **The hero says what is sold.** Eyebrow `Public tenders`; headline
  `Documents` / `that score.`, hand-broken; standfirst `Competence shows
  in your signature documents.` / `We score one of yours against a live
  tender, free.`
- **What comes back is shown.** The tenders fold's right card is a drawn
  sheet of a review, its lines redacted to bars and labelled `Example ·
  redacted`, under `What comes back` / `One of your documents, scored
  against this tender.` **It is a drawing**, not a real review, and it is
  hidden from screen readers; the card's own line says what it is.
- **The risky promises are off.** `Reply within 24h` and the tender alert
  go. Under the button: `No call. No file to send.` The questions are
  three. The answer to `Do I need to send a file?` is marked `.draft`,
  because it promises to write back and ask for a page when a site
  carries no document.
- **The readout stays**, at the owner's direction.

**The original type and alignment are back**, the sketch build of
3 December (commit b5b2b7e): centred heads with the ruled eyebrow, the
pill with a round arrow and its caption, level tier columns, and `How
does it work` / `Clarity first.` centred over the readout. The
assessment's eight sizes, left-aligned heads, stepped ladder and credit
arrows are gone. **Three of its fixes stay, because they are not type**:
errors sit under their own fields, the pill's grid fix, and the footer
links and language chips are 24px targets.

**One sky:**

- **Two fixed canvases behind every fold**, and no fold has a ground. The
  body is clear and the root keeps the ink. Stars on three depths move at
  their own speeds as the page scrolls, some twinkle, and two glitter
  bands lie over folds two and four. They are faint near the sun and full
  once the reader leaves it, and drift with the pointer where there is
  one.
- **The sun is the owner's symbol**, `brand/book-arv/img/arvo-symbol-amber-2.svg`,
  flattened by the build and moved so the point its spokes meet is the
  origin, and **drawn in thin lines since the same evening** (see the
  next section). Around it: a bloom, hairline rays that carry the ribs
  on, the crown echoed as a measure with ticks and very small numbers
  (the way fold two's beauty line is drawn), two waves and sparks. It
  recedes as the page leaves it.
- **It is sized to the space between the words and the rail**: the crown
  is `min(100vw − inset − 710px, 62svh)` wide, and from 980px up its outer
  rings fade before the rail. On a phone it sits above the words.
- **The line.** It leaves the sun's tip, runs down, goes left along the
  seam between the hero and fold two, and joins the clarity line above
  purpose along its own tangent. Light runs down it, and purpose flares
  when the light arrives. Past documents it follows the orbit out of the
  fold. It is routed left of fold two's centred heading, so it never
  crosses a word.
- **The smaller stars.** The tenders carry three stars on the cards' top
  edges (the past tender, the open one with a ring, what comes back),
  with a pulse walking across them. The tiers carry three under their
  columns, growing in size, the credit walking up. The close shows the
  symbol again at the size of a star, over `It's on`.
- **The lines' canvas fades out under the fixed bar**, from 60 to 124px.
  Without that, the line's descent into fold two ran behind the language
  chips whenever the fold was snapped.
- The line is off below 900px and the constellations below 980px; the
  stars stay.
- **Under reduced motion** the stars hold still and nothing travels; the
  lines are drawn and the sun is at rest. Every keyframe starts and ends at
  rest, because the page's reduced-motion rule runs each animation to its
  last frame at once.
- **The hero photograph, its video and the close's paper loop are gone
  from the lab.** So nothing in the lab waits on H.264 any more.

**Three traps, all general:**

- **A custom property written in percent resolves where it is used.**
  `--pad` is `calc((100% − var(--col)) / 2 + …)`, so inside `top` it
  resolves against the height. The sun's size uses `--padv`, the same
  inset in `vw`.
- **A line that starts on a moving element moves with it.** The sun
  recedes on scroll, so by the time fold two was snapped the tip, and the
  line's first bend with it, had dropped about 270px. The line then ran
  through fold two's eyebrow. The route is anchored to the seam, not to
  the tip.
- **A centred head shrinks a form to its button**, and `.close
  p:not(.eyebrow)` (0,2,1) set the close's caption at paragraph size. The
  wrapper stretches, and the caption is selected as `p.lx-cap`.

**What waits for the owner:**

- **The session's wording, English in all three languages until he
  approves it:** the hero's eyebrow, headline and standfirst; `Free
  score`; the sheet card's two lines; `No call. No file to send.`; the
  three answers; and the dialog's lines.
- **The sky on `/brand/` and `/video/`.** He asked for the whole site.
  Those are live pages, so that waits until he has seen the lab.

Verified:

- five folds at exactly one screen at 1920 × 1080, 1440 × 900,
  1366 × 768, 1280 × 800, 1280 × 720, 1180 × 720 and 1024 × 768, in three
  languages, with any one answer open, and no page errors;
- no sideways scroll at 320, 390 and 820, and the bar's action keeps its
  20px gutter from 320 up;
- the rail lands on all five folds with the snap back on `y mandatory`,
  and 16 of 16 reveals show after a jump to the end;
- the hero's field carries the address into the dialog; an empty and a bad
  email are marked on their own field; a full form posts `url`, `email`
  and `kind=document score`;
- under reduced motion there is no snap, every reveal shows, and the sky
  does not change between frames;
- the container caps even a blank page at 24 frames a second, and the lab
  runs at that cap.

### The logo in thin lines (3 December, later)

**At the owner's word, the lab draws the symbol as the shape in thin
lines, not as its outline.** An outline of each piece doubles every
stroke, and he said so before it shipped. What is drawn is one hairline
down the middle of each stroke of the mark:

- **the crown**: the band's centre line, easing out to meet the
  silhouette at its two points over the last 24 degrees (over 7 it made
  a shoulder);
- **seven ribs**, from the point the spokes meet;
- **a stem**, from that point down to the tip;
- **the base**, the leaf's own lower edge, from the tip out to the two
  points.

`_line_mark()` in `_tools/lab/build_home.py` builds it from the symbol
file, so a redrawn symbol redraws the lines.

**It is used three times**: the hero's sun, the close's star and the
bar, where it replaces the live page's gold raster
(`arvo-mark-1-132.webp`). `/` still carries the raster.

**In the hero:**

- The lines draw on from the tip outward.
- A light travels them in order, at one speed: up the stem and along the
  base, out along the ribs, then from the top of the crown to both
  points. Each part's timing comes from its own length, which the build
  writes into the markup, so the hand-offs meet.
- A soft glow sits behind the lines, and the outer rays are hairlines
  too.
- The filled metal, its blurred halo and the glint are gone.
- Under reduced motion the lines are drawn and nothing travels.

**One trap, general to any SVG hairline that animates.** A non-scaling
stroke (`vector-effect`) keeps a line thin at any size. But Chromium then
lays dashes out in screen pixels, so a dash-based draw-on or travelling
light breaks. Measured: a 50/50 dash on `pathLength="100"` drew solid. So
each drawing carries `data-k`. A script writes `--k`, the drawing's units
per pixel, and every width is `calc(<px> * var(--k))`. The stylesheet's
default `--k` is right at 1440 × 900 for a reader without script.

**This crosses the brand book, and it is a sandbox, so it is noted
rather than asked.**

- The book lists five versions of the mark, and a line version is not
  one of them.
- The book says the render stops reading below about 96px and that the
  flat symbol is the version for anything smaller.

The line drawing is a sixth version. It holds at 32px in the bar. **If
it is promoted, it goes into the book first**, with its own card and
files.

Verified:

- five folds at one screen at all seven sizes in three languages, with
  any answer open;
- the hairline at 1.15px on screen from 1920 down to 390;
- the bar's action keeps its gutter at 320, 390 and 1440;
- the rail, the reveals and the form unchanged;
- no page errors.

### `lab/premium/`, the homepage as a garden walk, a sandbox (12 December)

**Off the site since 14 December, at the owner's word.** `lab/premium/`
is deleted, and its build now writes `_lab/premium/`, behind the
underscore, so a rerun stays private. The section is history.

**The owner ran `/scroll-craft` for a more premium homepage** and answered
its eight questions one at a time. His answers, verbatim, and every
decision built on them are in `_scrollcraft/builds/premium-home/BRIEF.md`.
It is a sandbox, so nothing here binds it and nothing in it is evidence
that `/` should change until he promotes it.

- **One unbroken garden, walked by the scroll**: tree, stones, old
  furniture, sand, moving water. Calm until the water. Each stop is one
  object in empty warm space, which is his reference image's palette and
  materials with his rule of one focus per stop. The image is
  `_references/garden-1.jpg`; its source is unknown, so it never goes on a
  page.
- **Drawn in code, in pixels, at his word.** A canvas about 180 pixels
  tall, scaled up by a whole number. Nothing is generated. **Kie or
  Midjourney come once he approves the structure**, and the drawing stays
  as the floor for reduced motion and a failed load.
- **The stones carry the live tender**: each stone's area is its share of
  the points, 50 / 30 / 20, with four pebbles for the four answers the 30
  sit on. The clock and timeline are derived from the timestamps, as on
  `/`.
- **Every string is `/`'s English.** English only, the tiers without
  their lists, no Norwegian title. The intake is `/`'s, ported whole.
- **His sentence for it**: *It's the site where a garden showed me my
  documents can bring my core offer before it's read.*
- **A walk in first person, the same day, at his word**: *a walk in the
  garden, not linear horizontal or vertical*, with the same pixel
  drawings. The garden has a ground plan in metres now, and a path that
  turns at every stop so the next one stays hidden until the walk turns
  to it. The ground is cast row by row and the drawings stand in it as
  billboards. The plan, and every pine, shrub and stone in the lake, are
  the session's. BRIEF.md has the method.

**It is written by `build.py` from `page.html`, never edited by hand.**
The build inlines the skill's engine, unedited, and checks comments,
braces and em dashes. **Rerun it after editing `page.html`.**

**One trap, general to anything drawn under fixed type.** The footer is
bone over the water, and the sparkle under the sun ran behind it on a
phone: 1.52:1 at the worst frame. The water under the footer is held dark,
measured from the footer's own top edge. That edge moved when the webfont
arrived and rewrapped the footer, which left one frame at 3.25:1, so it is
measured again on every resize of the footer. **A position read once at
load is a position before the fonts.** The walk found the same trap from
the other side. The engine nudges a block down while it fades in, so a top
edge read off the screen mid-fade was 3.05:1 on a 390 × 664 phone. The
edge is read from layout now (`offsetTop`), which ignores the nudge.
**Read a fixed element's position from layout, not from the screen, when
something else animates its transform.**

**One rule, general to anything drawn behind copy: the scene steps aside
for the words, computed, not placed.** In a walk, everything is behind
some block from some stop. For each stop the page projects every drawn
object from that stop's poses. It checks each one against the real boxes
of that stop's copy, and anything that would stand behind them goes into
the mist as the walk arrives. That holds at every screen size, the 21:9
one that sees 100 degrees included. Placing things by hand held at the
sizes that were tried and at no others.

Verified on the walk at 1440 × 900, 1280 × 720, 820 × 1180, 390 × 844
and 390 × 664, and under reduced motion:

- every line clears 4.5:1 at its worst frame;
- every stop composes at both ends of its hold;
- the map lands on all five stops;
- the pebbles press and sit at least 52px apart on a phone;
- the dialog validates and closes;
- there is no sideways scroll and there are no page errors.

The skill's harness reports dead scroll at the holds. They are authored
dwell, and the camera drifts through them.

### `lab/bid-visuals/` — the 48-hour bid visuals pack, a sandbox, the home page (13 December)

**Since the evening of 13 December this page is `/`**, and the offer page
it replaced is at `/bid-visuals/`; see *The home page and `/bid-visuals/`
exchanged places* near the top. Where this section says `/bid-visuals/`
or *the live page*, read `/`. The procedure is the same: edit the lab,
then run `python3 -I _tools/lab/promote_bid_visuals.py`, which now writes
the root `index.html` and compiles the page's Tailwind into it. **It never
touches `bid-visuals/index.html`, which is the hand-written offer page
now.**

**Since 14 December the lab is `_lab/bid-visuals/`, behind the
underscore**, at the owner's word, so it is never published. Read
`lab/bid-visuals/` below as that path. Preview it with `python3 -m
http.server` from the repo root. It loads its two italic files from
`assets/fonts/` as `ebgaramond-italic-google-*`, the same files the home
page loads, so the script no longer copies them and the lab's `fonts/`
folder is deleted.

**The owner supplied a finished landing page and asked for it at a lab
URL with the logo and links made to work.** It is his page, not a copy
of a live one, so nothing here was redesigned and no copy moved on the
first day. It is a sandbox and the rules above do not bind it. What
changed:

- **The head**: `noindex, nofollow`, no canonical, the site favicon. His
  title and description are kept; the title's em dash is a colon since
  the second day.
- **The logo is the real mark**: the gold fan, `arvo-mark-1-132.webp` at
  44px, beside the spaced name, as in the bar on `/` and `/brand/` and
  the brand book's index. It links to `/`. His drawn canopy SVG is gone.
- **The footer links are the site's**: `atlas@arvorealta.com` and
  `linkedin.com/in/atlassahrim`, in place of `hello@` and a bare
  `linkedin.com`.
- **The form sends.** It showed `Test brief received` without sending
  anything. It now posts to the offer page's Basin form with
  `kind=bid visuals test`: name, email, file or pasted text, brand hex,
  the NDA box and the page (since 15 December: email, file and page
  only). It shows the thanks only on a 200, and checks
  the 10 MB cap and the extension first. **It draws on the same 50 a
  month as the offer page.**
- **Two Tailwind classes did nothing.** The page loads the Play CDN,
  which is v3: `/12` is not in its opacity scale, so every `/12` hairline
  drew Tailwind's default grey, and `backdrop-blur-xs` does not exist.
  Both are added to the page's config.

**The second day, at the owner's word, five more changes:**

- **No dashes.** Every em dash in the copy became a comma, a full stop
  or a colon, and every en dash in a range became a hyphen (`Weeks 1-2`,
  `DAYS 01-30`), the site's own rule for ranges.
- **The home page's navigation.** His sticky paper header is gone. In
  its place is `/`'s bar: transparent, fixed, the mark and the spaced
  name, his CET clock where `/` carries its languages (the three
  languages themselves since 14 December, and no clock; see *Three
  languages, and no clock* below), and his action
  (`24H TEST`, `Test 1 page free` since his second page, below) as `/`'s
  outline pill with a dot. It uses `/`'s sizes and steps down to 320px.
  His three section links became `/`'s rail from 980px up (from 1180px
  since the third day), with seven rows: `Tenders`, `Proof`, `Process`,
  `Why not AI`, `Pricing`, `FAQ` and `Start`. `Proof` and `Process` read
  `Samples` and `Workflow` until his second page. Six rows since the
  evening of 13 December, when `Why not AI` left with its section.
  - **Each control takes its own colour**, sampled at its centre against
    the two forest panels. On a phone a panel covers the mark and the
    action; on a desktop it passes between them.
  - **The rail marks the section that has reached the middle of the
    screen**, and the last one at the scroll floor, which the short
    closing band never reaches otherwise.
  - **An in-page link scrolls by script**, instant under reduced motion,
    and focus moves with it.
  - **The hero gives back the old header's 65px**, so it starts on the
    pixel it did.
  - **History since the third day.** From 980px up the sections gave
    the rail room on the right only:
    `max(1.5rem, 1048px + 2 × --railc − 100vw)`, with `--railc` at 168px.
    Measured at fifteen sizes from 320 to 1920, nothing in `main`
    reached the rail, but the page sat left of centre, and the owner
    said not to move it for the rail.
  - **The bar is transparent, so on a phone the page's text passes under
    the mark and the action as it scrolls**, as on the three live pages.
- **Euros and Swiss francs.** The pound prices are gone. The francs are
  CHF 500 and CHF 775, from about 0.915 CHF to the euro in December 2026,
  rounded to the nearest 25 as the pounds were. `CHF` is set at half
  size beside the figure, because at full size `CHF 775` broke onto two
  lines in the card on a phone. The title, a FAQ answer, a FAQ
  question and the footer said `EU & UK` until the third day.
- **The fonts are self-hosted, with the same output.** The page loads
  the same files Google Fonts served, and full-page screenshots before
  and after differ by zero pixels at 1440 and 390. Six of the eight files
  are byte-identical to the site's own in `/assets/fonts/`. Google's EB
  Garamond italic is not the site's, so it sits in `lab/bid-visuals/fonts/`.
  The rules are Google's own, latin and latin-ext; nothing on the page
  falls in another subset. Geist Mono also gets a 600 face from the same
  variable file, for the bar and the rail; no older text asks for it.
- **`FLAT FEE` no longer breaks onto two lines** beside the price on a
  phone.

**The third day, at the owner's word, three more changes:**

- **Every fold is at least one screen tall**, so a rail jump lands on a
  fold and nothing of the next one shows under it. Each section in
  `main` is `min-height: 100svh` with its content centred top to bottom.
  - **The last fold shares its screen with the footer.** A
    ResizeObserver writes the footer's height to `--foot`, and `#start`
    is `100svh` minus that. The selector is `#main > #start`, because
    `#start` alone (1,0,0) lost to `#main > section` (1,0,1) and the
    fold measured 1.07 screens with its footer.
  - **The hero's top padding is the bar's height**, 96px and 112px from
    640px, in place of the old 121px and 145px, since the fold now
    centres it.
  - **Folds taller than a screen stay taller.** On a phone most are,
    up to 2.94 screens at 320 × 568. There is no scroll snap, because a
    mandatory snap on a fold taller than the screen traps the reader.
  - Measured at 1920, 1440, 1366, 1280 × 720, 1180, 1024, 820, 390 and
    320: no fold under 1.00, the last fold with its footer at exactly
    1.00, every rail jump landing within 1px, no sideways scroll.
- **The page stays centred and the rail fits around it.** The right-only
  room above is gone. The rail shows from 1180px up, and there every
  section gives back `--railc` (168px) on both sides, so the column
  stays on the screen's centre line. Below 1180px there is no rail and
  the bar's action is the way in. Measured: centring off by 0px at every
  size, and the rail clear of the column by 42px or more with its widest
  row current.
- **The rail's words are 7.5px until hovered, focused or current**, then
  9.5px. The owner asked for `2 points smaller`; it is read as 2px,
  because 2pt (2.67px) would leave the words under 7px.
- **The three samples were redrawn for a day, and are back as they
  were**, at the owner's word: the earlier graphics are simpler, and
  that fold is for scanning fast. The redraw was one detailed figure per
  sample on a 612 × 324 canvas, cloned from a `<template>` into the tile
  and the inspector, with Word, Excel and SmartArt befores and a wider
  inspector. It is in git at `a8abf37` if a detailed version is ever
  wanted for the inspector alone. **A sample tile is read in a second;
  detail belongs behind the click, if anywhere.**
- **EU and Switzerland, not the UK.** Since his second page the footer
  line, the FAQ answer and the samples below are history; where that
  page says UK, the lab says Swiss or CH. The short form follows the place:
  `CH` in the mono capitals of the footer (`EU & CH PUBLIC TENDER
  VISUALS`), where codes like `CET` and `CHF` already sit, and `Swiss`
  in the title and the FAQ, which are read as sentences.
  - **The FAQ's data law now names Switzerland's own**: `NDA, GDPR,
    Swiss FADP, and ISO 27001 rules`, because the GDPR is EU law and
    Switzerland has its Federal Act on Data Protection.
  - **DBS left the samples.** It is a UK criminal-record check, so the
    methodology sample says `CAFM & Vetting Gate` and `complete security
    vetting` instead.
  - `ITT` stays: the European Commission uses `invitation to tender` too.
- **The footer links the other two pages**, at the owner's word, the way
  the footer on `/` does: `Brand and identity / Video`, between the name
  and the contact, in the same mono capitals as `LinkedIn`. `EDITION 1.0`
  is gone. Three groups in a row from 1024px up, stacked and centred
  below; the last fold still measures one screen with the taller footer.

**The hero is the owner's own copy, since the third day.** It is written
for a reader who does not know what a tender is. Only the punctuation was
changed, at his word: the comma splice became a full stop (`Send us one
rough page. We rebuild it…`), and the headline gained the full stop every
other headline on the page carries. He kept `24H FREE PROOF`, `NDA-SAFE`
and `rebuild it into` over the session's suggestions.

- **Eyebrow**: `01 · FOR PROPOSALS, REPORTS & PUBLIC TENDERS`. The `01 ·`
  is the page's numbered spine, kept.
- **Headline, history since 14 December**: see *Six headlines of the
  owner's* below. It read `Turn dense pages into diagrams` / `buyers understand in
  seconds.`, broken by hand. **The one italic is the word `seconds`**,
  at his word on the evening of 13 December, and the full stop after it
  is upright. Until then the whole second line was italic, full stop
  included. It is EB Garamond's own italic, checked loaded, not a
  slanted upright.
- **On a phone the headline is larger and on four lines, since the
  evening of 13 December, at his word.** History since 14 December, when
  the new hero went to two lines at every width. It was 36px below 640px and
  wrapped on its own into four ragged lines, with `diagrams` and
  `seconds.` each alone on one. Below 768px it is now broken by hand
  as `Turn dense pages` / `into diagrams` / `buyers understand` / `in
  seconds.`, with two `<br class="md:hidden">`. Its size follows the
  width, `min(3.5rem, (100vw − 2rem) / 7.2)`, so the widest line,
  `buyers understand` at 6.72em, fills the column with about 7 per
  cent to spare: 40px at 320, 45.6 at 360, 49.7 at 390, 55.3 at 430,
  and 56px from about 440 to 639. From 640px the size is `text-6xl`,
  60px, so between 640 and 767 it is 60px on the four hand-set lines,
  where it used to wrap on its own too. From 768px it is the two
  lines at 60px, as before. Measured from 320 to 767: four lines
  everywhere, never a fifth, and no sideways scroll.
- **Since 18 December the hero has no field, at his word: one forest
  button, 52px tall at every width, that opens the test dialog.** The
  dialog asks for the work email itself, so the field asked for it twice
  and only pre-filled the dialog. This crosses the core reference's
  *one field on the page itself*: explee's field starts the product,
  this one only opened a form, so there was nothing for it to start.
  The `#hero-email-form > div` wrapper stays, sized to the button,
  because the breeze converges on its two ends. `hLabel` and `hPh` are
  deleted from the Norwegian and Finnish. Measured from 320 to 1440 in
  three languages: the button on one line (192 to 209px wide), no
  sideways scroll, the dialog opening, no page errors. The two bullets
  below on the field are history.
- **Below 640px the field and the button are two pills**, at his word
  on the same evening: the field over the button, each 52px tall with
  10px between them. Before, they were one rounded capsule with the
  button inside it, which drew as a tall box on a phone. From 640px it
  is still the capsule. **The phone field is set at 16px**, because iOS
  Safari zooms the page into any field set smaller. Tailwind trap: in a
  `flex-col`, `flex-1` sets a basis of 0, which beats the field's own
  height and measured it at 21px. The fix is `flex-none sm:flex-1`.
- **A breeze of dots feeds the form from both sides, since the evening
  of 13 December, at his word.** Very small dots come in from the left
  and converge on the capsule's left tip, and from the right on its
  right end. It is a canvas, `#breeze`, drawn by the page's last script,
  with nothing generated.
  - **It went live as lines, at first.** Eleven curved hairlines came
    in from the left and one line left the button's right end, with the
    dots riding them. Then, the same evening, at his word: the lines
    went transparent, first in the lab and then on `/`. The line out
    went too, and the left side was mirrored on the right, so both
    sides feed the input. `LINES_SHOW` is 0; at 1 the paths draw as
    hairlines again.
  - **Eleven paths a side, each with a slow ripple** that travels with
    the wind and dies out as the path converges, so they meet in one
    point. The paths stay level at the edge and curve in late, which is
    what makes it read as wind rather than a fan. About one dot in five
    is amber. Fixed seeds keep the breeze the same on every visit.
  - **The right side is the left reflected about the form's centre**,
    with its own dots and its own ripple phase, so it reads as a mirror
    and not a copy. Where the rail shows, the right-hand dots fade in
    before it. The bound is the rail's reserved room, `--railc`, as well
    as its box, because the box widens when a row becomes current: read
    at load alone, it let dots draw up to 20px past the rail's edge.
  - **The words decide where the paths go, computed, not placed.** On
    every resize and once the fonts load, the script reads every line
    of text in the hero, the form's own excepted, and draws each path
    closer to the form until it clears all of them by its ripple plus
    8px. Measured from the canvas's own pixels at 1920, 1440,
    1280 × 720, 1180, 1024 × 768 and 1024 × 600, moving and still: zero
    alpha on any line of text, inside the capsule or past the rail.
  - **From 1024px up only.** Below that the run from the screen's edge
    to the form is 70 to 220px, and the lines drew as a short spiky
    tuft. It was tried from 768px first.
  - **Still under reduced motion**: drawn once, dots evenly spaced. It
    runs only while the hero is on screen and the tab is visible.
  - `pointer-events: none` and `aria-hidden`, so the form works as before
    and a screen reader skips it.
- **His four terms are the stats strip under the form**, at his word,
  in place of `48H fixed turnaround`, `0% public AI exposure`,
  `170×90MM exact A4 fit` and `15 MIN pre-upload tweak pass`. Since the
  same evening each pair is his own, figure over label: `24H PROOF` /
  `FREE`, `170×90MM` / `EXACT A4 FIT`, `NDA-SAFE` / `SECURITY`, `NO AI
  UPLOADS` / `COMPLIANCE`. (Since 15 December the third pair is `€600` /
  `ONE DOCUMENT`.) **Since 19 December, at his word, the third pair is
  `50%` / `LESS WORK` and the fourth `PRIVATE` / `NEVER FED TO AI`**;
  see *The hero strip on 19 December* below. The second was `EDITABLE` / `IN POWERPOINT`
  until his second page brought the A4 figure back. For a few hours
  before that the session split his terms itself (`24H` / `FREE PROOF`,
  `NDA` / `SAFE`).
  - **The strip is set small and quiet, since the evening of 13
    December, at his word**: he found it too big and too bold. It takes
    the type the terms had when they were a line under the standfirst:
    Geist Mono at 10px, 11px from 640px, tracked capitals at regular
    weight. The figure is forest at 85 per cent and the label bronze.
    There is no box and there are no sparklines. It is two to a row
    below 1024px, and one row of four from there, with hairlines
    between the four. The pairs did not change.
  - **Every figure stays on one line** (`whitespace-nowrap`).
  - **History.** Until then the strip was a glass panel with the
    figures in 20px medium mono beside sparklines. Below 640px the
    sparklines dropped and the figure scaled to `clamp(13px, 4.2vw,
    18px)`. From 1024px each cell took its own width plus an equal
    share of the rest.
  - **For half a day the terms were a line under the standfirst**, set
    as two pairs that never break inside. Set as four loose terms, a dot
    was left alone at the edge of a line on phones.
- **`PROOF` in the strip, `test` and `sample` elsewhere.** The bar says
  `Test 1 page free`, the hero's button `Send 1 test page` and the form's
  `Send my sample page`. That is his choice; one word for the free step
  would be the tidier page.
- **The meta description still carries the old hero** (ITT, mémoire
  technique). It is for search, so it was left.
- **The hero's height barely moved**: 1.03 screens at 1280 × 720
  against 1.06 before, 1.04 at 390 × 844 as before, and 1.56 at
  320 × 568 against 1.76. Folds may be taller than a screen here,
  because there is no snap. Since the quiet strip and the two pills of
  13 December it is 1.00 at 390 × 844 and 1.45 at 320 × 568; since
  the larger phone headline, 1.02 and 1.48.

**His second page, the same day: every word outside the hero is his.**
He sent the whole page again with new copy and asked for the copy only.
His words went into the lab's own layout; his layout, header and head
did not. In the hero only the strip moved (above).

- **The sections take his names**: `Proof`, `The pipeline`, `Why not
  AI`, `Pricing` and `Questions`, numbered `02` to `06` because the hero
  is `01`. His file numbers them from `01`. The ids `#samples` and
  `#workflow` stay, so no link breaks. `Tenders` still names the hero in
  the rail; that word is ours, not his.
- **`04 · Why not AI` is off the page, since the evening of 13
  December, at his word**, with its three cards: `Zero AI Uploads`,
  `Zero Hallucinations` and `Native .PPTX`. `Pricing` is `04` now and
  `Questions` `05`, so the numbered spine has no gap. The rail lost its
  `Why not AI` row and holds six. Every bullet below that names those
  cards or that section is history.
  - **The no-AI promise is still on the page**, in the hero's
    `NO AI UPLOADS` term and in the FAQ, so the settled meaning below
    still governs it. Since 19 December the hero's term reads `PRIVATE`
    / `NEVER FED TO AI`, the same promise.
  - **`--railc` stays at 168px.** It was measured for the `Why not AI`
    row at its widest. It is kept so the column does not move, and it
    is now the bound for the breeze's right-hand dots too.
  - Folds measured after: six, each at least one screen, the last with
    its footer at 1.00 from 320 to 1920. Every rail jump lands within
    1px.
- **History since 14 December, when the clock left the bar: the bar
  read `LIVE STUDIO QUEUE · 48H SLA`** and dropped the date, as
  his header does. The longer line wrapped at 768px, so the clock shows
  from 820px, where it clears the action by 56px.
- **Where his copy had a line the layout had no slot for, the line was
  added in the layout's own type**: a sentence under each sample's
  title, a figure over a label in each sample's two cells (a data tab
  under the cards since the evening of 13 December, below), the pricing
  lede, `No card required…` under the pricing button, a sixth question,
  the close's paragraph, `SAMPLE RECEIVED · 24H TIMER READY` in the
  thanks, and a third layer row in the pipeline. Where there was a slot,
  his words took it: each pipeline step's title is that step's mono
  label. The layer row went with the pipeline's fragments on the
  evening of 13 December (below).
- **Not carried, because it is not copy**: his header, the sparklines
  beside his card titles, the swatch beside `#102F27`, the `Send another`
  button in the thanks, which needs a script, and the `EDITABLE TEXT` /
  `EXCEL LINKED` tags his inspector shows when the layers are lit, which
  need new styles. The samples keep their keys.
- **Kept against his file, because each was settled here**: euros and
  francs (his file has pounds), `atlas@arvorealta.com` and the LinkedIn
  profile (his has `hello@` and a bare `linkedin.com`), the footer's
  links, the head, and Switzerland where he wrote the UK: `European and
  Swiss public tenders` for his `EU/UK`. `EU/CH COMPLIANT` and
  `encrypted EU storage` carried it too, until both left the page (below).
- **Two edits to his words**: `Clear at glance` became `Clear at a
  glance`, and every em dash became a comma or a colon. The pack buttons
  hold `(3 Diagrams)` together with a no-break space.
- **History since 19 December for the Proof fold**: the three sample
  cards are gone, and the fold holds one before and after pair with the
  data tab under it, reading `−60% Space potential`, `8s Scan` and `90%
  Editable`. See *Fold 02 is a before and after pair, live since 19
  December*. The bullets below on the cards and the tab are history.
- **The Proof fold, shortened at his word on the evening of 13
  December.** Its headline read `What actually changes.` until 14
  December (see *Six headlines of the owner's*), one line,
  from `What one rebuilt page` / `actually changes.`; the italic
  `changes` stays. Each sample card's corner label is the arrow `↗`
  alone, from `Inspect before & after ↗`, and it is `aria-hidden`, so a
  screen reader names the card by its title and not by `north east
  arrow`. The line over the cards, `Click any card to inspect before &
  after`, is unchanged, so the cards still say what a click does. The
  arrow is 10px mono, the size the label was.
- **Fold two ends on a data tab, the owner's own drawing, since later
  on the evening of 13 December.** It is one strip under the cards, of
  three figures, each a small mark, a figure and a word: `−60% SPACE`,
  `8s SCAN` and `100% EDITABLE`. The cells in the cards were gone by
  then (history below).
  - **The marks are inline SVG, drawn once, with no script.** The
    space mark is a bar for the 40 per cent left, then dots for the 60
    saved. The scan mark is dots growing to one, a gaze settling. The
    editable mark is three lines of text. They are hidden from screen
    readers; the words are real text.
  - **Three across from 640px**: the outer two sit 32px from the
    strip's ends, the middle one on its centre, with hairline
    separators. The strip lines up with the cards to the pixel, since
    it shares their column. Below 640px the three stack, one to a row.
    Every label is on one line, from 320 to 1440.
  - **Ink, by its job**: figures in forest at 90 per cent and words at
    70, which reads about 5.2:1 on the strip. His drawing has the words
    in a paler grey, near 3:1, and small text needs 4.5. The fill is
    paperlight at 90 per cent: at 60 the page's guide line showed
    through the middle of it.
  - **Two figures differ from his drawing, and the third is new:**
    - **`−60%`, not his `−62%`.** The sample inspector says `−60% space
      saved`, and the page should not say two things. One string
      changes it if he wants 62.
    - **`8s SCAN` is his, and new.** The page has not claimed a time to
      read before. Nothing here backs it.
    - **`0.4 PG`, `18 → 1`, `3 TIERS` and `9PT` left the fold** with
      the meters. `0.4 page` and `9pt` still stand in the inspector's
      subtitles.
  - **The fold is back to its old height**: Proof is 1.00 at 1440 (it
    was 1.11 with the meters), 1.46 at 390 × 844 (1.84) and 2.22 at
    320 × 568 (2.78).
- **History: for an hour the six figures were meters under the cards**,
  drawn after an earlier example of his. Each was a thick forest bar, the
  rest of the track dotted, an axis of ticks and a leader up to the
  figure. Each card's two meters stood under it, and a script placed
  each label where it fit. Six to one row was tried first; at 150px a
  column, three labels had no room for a leader. The data tab replaced
  them, and the meter styles and script went with them.
- **The pipeline and the price card take his layout, on the evening of
  13 December, with the page's words kept.** He sent two screenshots of
  the structure and asked for the layout only; their copy (pounds,
  `Send rough draft` and the rest) was not taken.
  - **The pipeline is a timeline card over a table of the four steps.**
    The timeline reads `Rough notes or an old page` at the start, `No
    discovery call required` over the middle in bronze, and `15-min
    pass` at the end, each a phrase the page already carries. Under the
    line: `00H`, `24H` and `48H` in bronze, and `+15 min`. The line is
    three dots, a bronze rule with a tick every 8 hours, a bronze dot at
    48H, then a dashed run to the end. 48H sits at 91 per cent of the
    track and never closer than 80px to its end, so the last two labels
    never touch on a phone, and the middle label shows from 768px,
    where it clears the first. The timeline is `aria-hidden`, because
    the rows say all of it.
  - **Each row is a mono tag, a serif title and the step's paragraph**:
    `01 · 00H`, `02 · 48H`, `03 · .pptx`, `04 · +15 min`. The tags are
    the only new words, built from figures the page carries. Three
    columns from 1024px, the tag over the title below that, one column
    on a phone.
  - **The titles are his, the same evening**: `Drop your rough notes`,
    `We engineer for speed`, `Studio graphics + editable text` and
    `Paste, tweak, and send on time`. For an hour they were the steps'
    old mono labels in sentence case, the first three longer (`Drop
    rough notes or an old page`, `We engineer the visual for fast
    reading`, `Studio vector graphics + native PowerPoint text`). Each
    sets on one line, except the last two at 1180 and 320, which take
    two.
  - **The fragment boxes beside the steps are gone, and their words
    with them**: `draft-section-3.docx`, `#102F27 brand palette`, the
    `NDA SAFE` chip, `170MM × 90MM` and `9PT MIN`, `Verbatim check OK ✓`,
    the three layer rows (`Editable PPTX Text`, `Linked Excel Numbers`,
    `Locked Vector Base`), the `.pptx .svg .png` chips, and `Delivered
    41h 12m · Ready for upload`. His layout has no place for them. The
    frame size still stands in the hero's strip.
  - **The price card** keeps every word and price. The packs are in the
    sans, sentence case, the currencies in mono, on one row from 640px.
    The price is 72px from 640px and 48px on a phone, the scope is four
    boxes two by two, and the button is a tall full-width pill.
    The card is 672px wide, from 576, so the two toggles fit on one row.
    On a phone the spec line sits under the price rather than wrapping.
  - **The four scope boxes have no stroke and a deeper green ground**,
    at his word the same evening. They were outlined in paper at 80 per
    cent over a 4 per cent paper wash. Now they are `forestdeep`,
    `#0C241E`, a token added to the page's Tailwind config, inset in a
    card that renders about `#223E36`. The labels read 5.7:1 in amber,
    and the sentences 11.2:1 in paper at 90 per cent.
  - **A selected pill kept its hover colour**, so hovering it drew paper
    on paper. The script now drops `hover:text-paper` from the chosen
    pill and sets `aria-pressed` on all four.
  - Measured from 320 to 1920: no timeline label overlaps another or
    leaves its card, the toggles share a row from 640px, the price and
    its spec line keep one line each in all four states, every fold is
    at least one screen and the last with its footer 1.00, and the
    compiled page matches the lab to the pixel in both sections.
- **The 90-day sample's after view is colour-coded, the same evening, at
  his word.** It is the inspector's `mobilisation` sample, not a tile.
  - **A legend replaces the two track titles**: an amber dot with `Team
    Onboarding · HR Lead`, a forest dot with `Systems & Launch · IT &
    Ops`. He wrote a hyphen; it is a middle dot, the page's no-dash rule.
  - **Each track's steps are shades of its colour.** The people track is
    `Briefings` on amber at 30 per cent, `Training` on full amber, and
    the D75 gate's diamond in amber. The systems track is `Spec` on
    forest at 15 per cent, `Testing` at 35, and `D90 LIVE` on full
    forest. Every label on a bar is forest ink, except `D90 LIVE`, which
    stays amber: the layer highlight paints each editable box pale
    amber, and paper type vanished there.
  - **`Highlight editable PPTX layers` is a switch reading `Editable
    layer`**, in the panel's mono capitals. It is a `role="switch"`
    with `aria-checked`, 24px tall; the track goes forest and the knob
    amber when on, through Tailwind's `group-aria-checked`, so the
    script only sets the attribute.
  - **The `DAYS 01-30` row is grey, light to dark, at 8px**, from 9px,
    at his word the same evening, so the colour stays with the two
    tracks. `DAYS 01-30` and `31-60` are black on Tailwind's
    `neutral-200` and `neutral-400` (16.7:1 and 8.3:1), and `61-90` is
    white on `neutral-900` (17.9:1). The layer highlight paints every
    editable box pale amber, where white would read 1.26:1, so
    `.pptx-light-type` turns that label black while the layer is on.
    These are the page's only greys. The rest of it is the four brand
    colours and `forestdeep`, the scope boxes' deeper green.
- **The inspector's after panel has no key under it**, at his word the
  same evening. The two chips `LOCKED VECTOR BASE` and `EDITABLE PPTX
  TEXT / EXCEL` sat at the foot of the panel in all three samples, and
  are gone with the hairline above them. The panel ends on the sample.
  What the key said, that some of the drawing is editable, the
  `Editable layer` switch now shows by doing it.
- **The footer carried his line for a few hours**, `INFORMATION &
  DIAGRAM DESIGN FOR PROPOSALS, REPORTS & PUBLIC TENDERS`, with
  `NDA-READY · EU/CH COMPLIANT · EDITABLE OFFICE FORMATS` under it. Both
  are gone at his word (below).
- **`ISO 27001` is off the page.** His copy dropped all four mentions,
  the made-up bidder's draft included.
- Measured from 320 to 1920: each strip figure on one line; every fold
  at least one screen; the last fold with its footer at 1.00, except
  1.01 at 320 × 568, where the close's new paragraph runs 7px past; rail
  jumps within 1px; nothing overlaps in the bar; the form posts; no page
  errors; no dashes.

**Then four flags fixed and the footer signed, the same day, at the
owner's word.** He asked for his name in the footer and for the claims
flagged below to be removed or fixed.

- **The footer's left group reads `ARVOREALTA · ATLAS SAHRIM`**, as the
  footer on `/` reads `Arvorealta / Atlas Sahrim`. His descriptor and
  the status line under it are gone, and `EU/CH COMPLIANT` with them,
  since it named no law or standard. The footer is 82px from 1024px and
  145px below, and the last fold with it now measures 1.00 at every size
  tried, 320 × 568 included.
- **`100% Human` is `Zero AI Uploads`**, and its label `NDA-SAFE · ZERO
  AI UPLOADS` is `NDA-SAFE · HUMAN-LED`. It read `0 AI Uploads` for a
  few hours; at his word both figures are words, so the second card
  reads `Zero Hallucinations` too. He sometimes uses a local model,
  so a claim of no AI at all was false. A human leads the work, and no
  client file goes into an AI tool, which is the settled promise. The
  card's body sentence already said exactly that and is unchanged.
- **`Human information designers` stays** in the pipeline's second
  step. It says who designs, not that no tool is used.
- **One frame size**: the pipeline's `170MM × 92MM` is `170MM × 90MM`,
  to match `170×90MM` in the strip, which he brought back himself.
  History since the evening of 13 December: the pipeline carries no
  frame size now, and the strip's is the only one.
- **The confidentiality answer drops `store all material in encrypted EU
  storage`.** The test page posts to Basin, and Basin's own GDPR page
  does not say where it keeps submissions, so the claim could not be
  checked. The rest of his sentence stands: the mutual NDA, no client
  content in AI tools, and the 30-day purge on request. **History since
  15 December**: the purge promise is off the page too.

**Live at `/bid-visuals/` since the same day, at the owner's word, and the
lab stays for further edits.** He asked for it live with the lab kept.

- **The live page is written by `_tools/lab/promote_bid_visuals.py`,
  never edited by hand.** Edit the lab, then run
  `python3 -I _tools/lab/promote_bid_visuals.py` and commit both. The
  script swaps the head and copies the two italic font files into
  `bid-visuals/fonts/`, so the live page never loads anything from
  `/lab/`. Every swap must match once, so a lab change that moves one of
  those strings fails the script instead of shipping. This file's rule is
  that a promoted sandbox becomes a second copy that drifts; the script
  is what stops that, as long as nobody edits the live file.
- **The live head**: indexed, a canonical to the live path, and Open
  Graph and Twitter tags carrying the page's own title and description.
  There is no social image, so a shared link shows the text only. The
  lab keeps `noindex, nofollow` and no canonical.
- **The form needs no change.** It sends `page` as `location.href`, so a
  submission says which copy it came from. Both copies draw on the
  offer page's 50 a month, and the live page is indexed now.
- **Nothing on the site links to it yet.** The owner sends the link.
- **The three titles on `Why not AI` step down to 20px from 768px to
  1023px.** At 24px, `Zero Hallucinations` set on two lines at 768
  (an iPad held upright), so the card's text started lower than its
  neighbours'. All three take the step, so they still match.
- Measured on the live path, the same as the lab: every strip figure on
  one line; every fold at least one screen, and the last with its footer
  at 1.00 from 320 to 1920; rail jumps within 1px; nothing overlaps in
  the bar; the three card titles on one line at every width; the form
  posts; the italic loads from `bid-visuals/fonts/`; no page errors.

**It went live loading Tailwind at runtime, and kept it for a few hours
as the home page.** The CDN says it is not for production. The script
is 407 KB, 123 KB gzipped, from a third party, and it writes the styles
in the browser, so if `cdn.tailwindcss.com` was slow or down the page
showed unstyled. This file's rule was that promoting it means
hand-written CSS first. The owner asked for it live, so it went live
with the CDN, and the rule waited for his word. That paragraph is
history: the next one says what replaced it.

**The home page compiles its Tailwind, since the evening of 13 December,
at the owner's word.** He asked whether leaving the CDN was worth it, and
the measured answer was yes, for four reasons:

- **Speed.** On a simulated phone on slow 4G (150ms, 1.6 Mbps, CPU x4)
  the page first paints at **2.7 s with the CDN and 0.8 s compiled**; on
  a fast desktop line, 0.34 s and 0.08 s. The local server sends files
  uncompressed, so the figures are this container's; the gap is the
  finding. The CDN script must download and run before anything is
  drawn, on every visit, and the CSS it writes is 20 KB.
- **Reliability.** With the CDN blocked, the page renders in browser
  defaults wherever Tailwind styles it.
- **A third party sees every visitor.** Each visit sent the reader's IP
  address to Cloudflare and Vercel, on a page that sells NDA-safe work.
  It is the reason the site already self-hosts its fonts.
- **The version moved on its own.** `cdn.tailwindcss.com` redirects to
  the latest v3, so the look could change without a commit.

**Compiled, not hand-written, and that is the owner's choice over the
rule above.** He writes pages in Tailwind classes and pastes sections in,
and hand-written CSS would turn every paste into a conversion. What the
rule protected was a third party at runtime and the old compiled
stylesheet's traps: a hashed file name, and a page list that rendered a
page bare when it was missed. Compiled CSS inside the page keeps the
first and has neither trap, because there is no separate file and the
compiler reads the page itself. **What it adds is one compile step, in
the promote script only.** The lab keeps the CDN, so a pasted section
works there at once.

How it works:

- **The lab pins the CDN**, `cdn.tailwindcss.com/3.4.17`. The script
  reads that version and the lab's own `tailwind.config` from the lab,
  so changing the version there moves the home page with it.
- **`promote_bid_visuals.py` runs `npx tailwindcss@<version>`** with that
  config over the lab file, and writes the CSS in one `<style>` at the
  end of the head, which is where the CDN puts its own. So the cascade is
  the same. npx needs the npm registry the first time it fetches a
  version, about 5 s.
- **Not minified.** The minifier merged rules and rewrote `rgb(... / .25)`
  as 8-digit hex, which moved a pill's edge by 2 levels of 255 against
  the lab. The script compacts instead: every comment but the licence
  out, and each line break with its indent made one space. 26 KB, 4.9 KB
  gzipped, against the minifier's 4.7 KB.
- **The compiler reads the file's text, not the page's DOM.** It writes
  rules for every class it finds, including the ones the script adds
  only after a click, because each is written out in full there. **A
  class built from parts in script would be missed**, so write classes
  whole.

Verified against the lab, which still runs the CDN:

- every rule the CDN writes, after every state (both price toggles, an
  open FAQ, the sample inspector with its layers on, and the test
  dialog), is in the compiled CSS. One declaration is short:
  `transition-colors` lacks `-webkit-text-decoration-color`, a prefix
  only Safari before 12.1, in 2019, needed;
- full-page screenshots at 1920, 1440, 1180, 820, 390 and 320, and the
  four states at 1440 and 390, match to the pixel;
- the home page makes no request to `cdn.tailwindcss.com`, and every
  home test passes: folds, rail, bar, form, fonts, the hero field and the
  card titles.

**Three languages, and no clock, since 14 December, at the owner's
word.** He asked for the language options in the header and the copy
translated, and asked whether `/brand/` needed the clock or whether it
could go. It went.

- **The bar carries `/brand/`'s three languages**, `EN · NO · FI`, where
  the CET clock stood: mark, name, languages, action, as on `/brand/`.
  The chips are the offer page's own, at its sizes and phone steps. The
  choice is stored under the key `/brand/` and the offer page use,
  `arvo-lang`, so a reader arrives in the language they last chose. On a
  first visit the browser's language decides.
- **The clock is gone, markup, styles and script.** Its line read `LIVE
  STUDIO QUEUE · 48H SLA`. That belongs to this offer, so on `/brand/` it
  would say nothing, and `live studio queue` claims a queue the page
  cannot show. It is in git at `09b806b` if it is wanted back.
- **The English stays in the markup and is the source.** Each string
  carries `data-t`, and an attribute `data-ta`. The script reads the
  English off the page once and writes Norwegian or Finnish over it;
  switching back restores the page exactly. A pasted English section
  works unchanged and stays English in all three until it gets keys.
  **A copy change to the English needs the same change in the `nb` and
  `fi` strings**, in the script block headed *THREE LANGUAGES*.
- **What the scripts write follows the language too**: the price and the
  pack line, an open sample's title and subtitle, the file's label, a
  showing error, the sending label and the mail subject. Finnish puts the
  currency after the figure, `850 €` and `775 CHF`; English and Norwegian
  before it, `€850` and `CHF 775`, as the offer page did. Norwegian and
  Finnish take a no-break space before a per cent sign, `−60 %`, and a
  decimal comma, `0,4`.
- **The sample drawings stay English in every language.** They are
  exhibits of a client's document, and a quotation does not move
  language. Their titles, subtitles, tabs and panel labels are
  translated. Translating the drawings is a decision, not a fix.
  **History since 15 December**: the owner made it, and the drawings
  follow the language; see *One form, three languages*.
- **Each language's headline sizes itself the way the English does**:
  its own hand-set breaks, its widest line filling the hero's column, at
  most 60px. The widths are measured in EB Garamond and set as `--h1k`
  (four phone lines) and `--h1d` (two desktop lines) per language. The
  English classes are untouched. Finnish breaks in a different place on
  a desktop than on a phone, with `<br class="hidden md:inline" />`.
  History since 14 December: every language's hero is two lines at
  every width, so `--h1k` and `--h1d` are the same figure and Finnish
  has no desktop-only break.
- **Three terms were cut to fit a 320px phone.** Norwegian reads
  `INGENTING TIL AI` for `NO AI UPLOADS`, because `INGEN AI-OPPLASTING`
  ran 21px past its cell; it keeps the settled meaning that no client
  file goes into an AI tool. **History since 19 December**: that term
  reads `PRIVAT` / `ALDRI TIL AI` now. Finnish reads `TARKKA A4-MITTA` for `EXACT
  A4 FIT`, and its bar action reads `Ilmainen testisivu`, free test page.
- **The pack pills wrap to two rows from 640 to about 670px in
  Norwegian and from 640 to 649px in Finnish**, where English keeps one
  row from 640. The wrapped layout is the one phones already show.
- **The breeze measures again on a switch**, so its dots clear the new
  words.
- **The Norwegian and Finnish are a session's, not a native speaker's**,
  the standing caveat. Procurement terms come from the offer page where
  it had them (`kapasitetsbeskrivelse`, `kapasiteettikuvaus`, `Merkevare
  og design`). The phrases most worth a native eye are `tekstvegger` and
  `tekstimuurit` for walls of text, and `Ingen binding` and `Ei
  sitoumuksia` for `Zero retainers`. The dialog's example names are
  `Ingrid Hansen` and `Aino Virtanen`.

Verified on `/` and on the lab, in all three languages:

- at fourteen sizes from 320 to 1920: no sideways scroll; the headline
  on four lines below 768px and two from there; no strip term past its
  cell; no timeline labels touching; the bar's action keeps its gutter;
  every fold at least one screen, and the last with its footer at 1.00;
- the chips switch every string, and the price, an open sample, a
  showing error and the thanks follow; the address in the thanks
  survives a switch; English comes back exactly; the choice holds on the
  next visit;
- the breeze clears every word, moving and still, at every desktop size;
- the folds, rail, form, inspector, switch and data tab checks pass as
  before, and there are no page errors.

**Six headlines of the owner's, since 14 December.** He sent the hero,
four section headlines and the close's line, and asked for them on the
home page. The English is his as sent, in all three languages:

| fold | was | is |
|---|---|---|
| 01, the hero | `Turn dense pages into diagrams` / `buyers understand in *seconds*.` | `Make your data` / `*glow* in the dark.` |
| 02 · Proof | `What actually *changes*.` | `Same numbers.` / `*Unfairly* easier to read.` |
| 03 · The pipeline | `From rough draft to clear visual` / `in *48 hours*.` | `From raw mess to high-voltage clarity` / `in *48 hours*.` |
| 04 · Pricing | `Flat fee. Zero *retainers*.` | `One flat fee. No monthly *leash*.` |
| 05 · Questions | `Common *questions*.` | `Everything you're about to *ask*.` |
| the close | `See it on your own` / `*work* first.` | `Watch your own work` / `*light up* first.` |

- **His line for `04 · Why not AI` is not on the page**: `Real deals
  eat generic-AI for breakfast.` That section left on 13 December.
  Asked, he said leave it off, so Pricing stays 04 and Questions 05.
- **The close's line is what he called the CTA.** The buttons did not
  change.
- **Chosen here, not by him**: the hero's full stop, since every
  headline carries one; the line breaks; and the one italic in each,
  the page's rule of one italic word or phrase to a headline: `glow`,
  `Unfairly`, `48 hours` (kept), `leash`, `ask` and `light up`.
- **The hero is two lines at every width**, hand-broken, with no phone
  break. Below 640px its size follows the screen,
  `min(3.5rem, (100vw − 2rem) / 6.3)`, so the widest line, `glow in
  the dark.` at 5.87em, fills the column: 45.7px at 320, 52 at 360, 56
  from about 390. From 640px it is 60px. Norwegian and Finnish take 6.6
  and 6.7 for both `--h1k` and `--h1d`.
- **The section headlines balance their lines**, `text-balance`. On a
  phone the pipeline's first line left `clarity` alone and the price
  left `leash.`. Measured, Chromium balanced the text before a `<br>`
  and not the text after it, so no-break spaces hold `One flat fee.`
  and `No monthly leash.` whole, and the Finnish `helpompi lukea`.
- **The Proof headline's column no longer shrinks for the hint beside
  it** (`sm:shrink-0`): at 640 it set `read.` alone on a third line.
  From 640 to about 700px the hint `Click any card to inspect before &
  after` takes two lines instead.
- **The search description is the new hero's**: `Make your data glow
  in the dark: dense pages rebuilt as clear diagrams your writers can
  edit, in 48 hours from €550. Test one page free in 24 hours.` (since
  15 December `for €600 a document`). It is
  148 characters, in the lab's head, which the promote script reads.
  The title did not change. `/` shares a card now; see *The social
  cards*.
- **The Norwegian and Finnish are a session's**, the standing caveat.
  `Få dataene dine / til å lyse i mørket.`, `Samme tall. / Urettferdig
  lettere å lese.`, `Fra rått rot til høyspent klarhet / på 48
  timer.`, `Én fast pris. Ingen månedsbinding.`, `Alt du er i ferd med å
  spørre om.`, `Se ditt eget arbeid / lyse opp først.`; `Anna datasi /
  hehkua pimeässä.`, `Samat luvut. / Epäreilusti helpompi lukea.`,
  `Raa'asta sotkusta säkenöivään selkeyteen / 48 tunnissa.`, `Yksi
  kiinteä hinta. Ei kuukausisitoumusta.`, `Kaikki, mitä olet juuri
  kysymässä.`, `Katso oman työsi / syttyvän ensin.` Most worth a native
  eye: `Urettferdig` and `Epäreilusti` for `Unfairly`, `høyspent` and
  `säkenöivään` for `high-voltage`, and the two words for the leash.
- **The brand book still quotes the old hero** as the landing page's
  line, in *The message*. It was not asked, so it was left.

Measured at fourteen sizes from 320 to 1920, in three languages: the
hero on two lines with its italic loaded; every fold at least one
screen, and the last with its footer at 1.00; no sideways scroll; no
page error. Fold heights moved by about a tenth of a screen at most, on
the smallest phones. The breeze draws under no word at six desktop
sizes, and the compiled page matches the lab to the pixel at 1440 and
390.

**The hero strip on 19 December, at the owner's word.** Two of its
four pairs changed; `24H PROOF` / `FREE` and `170×90MM` / `EXACT A4 FIT`
did not.

- **`€600` / `ONE DOCUMENT` reads `50%` / `LESS WORK`**: `50 %` /
  `MINDRE ARBEID` and `50 %` / `VÄHEMMÄN TYÖTÄ`, with a no-break space
  before the per cent sign. **The hero no longer states a price.** It
  went there on 15 December because the core reference puts money in
  its hero pills; the price is now in the pricing fold only.
- **`50% less work` is his claim and nothing here measures it**, the
  same as `8s Scan`. The nearest measured figure is fold 02's sheet:
  164 words against the published page's 360, 54 per cent fewer, in 45
  per cent of the height. That is less to read, not less work for the
  bid team, which would need its own count.
- **`NO AI UPLOADS` / `COMPLIANCE` reads `PRIVATE` / `NEVER FED TO
  AI`**, worded by a session at his request for a privacy promise.
  `PRIVAT` / `ALDRI TIL AI` and `YKSITYINEN` / `EI TEKOÄLYLLE` are a
  session's too. **It makes no new promise**: it is the settled one,
  that no client file goes into an AI tool, said as privacy rather than
  compliance. A wider promise, such as never shared, is his to make,
  because Basin holds every submission for 30 days.
- **Every term stays inside its cell at 320px** in all three languages,
  measured at ten sizes from 320 to 1920, and the hero is the same
  height as before at every one. The labels were kept to 16 characters
  or fewer, the most a 320px cell holds: `INGEN AI-OPPLASTING`, 19, ran
  21px past it.

**What waits for the owner before it is shown to anyone:**

- **The FAQ says confidential proposals and public contracts frequently
  ban uploading pricing, named staff or briefs into third-party AI
  apps.** It names no country now. It was about EU and Swiss tenders,
  and before that the UK. Nobody here has checked it.
- **`ISO 27001` was the first item here until his second page removed
  it.** If it comes back, the reason stands: ISO/IEC 27001 is a standard
  a company is certified against, so a procurement reader takes it as a
  claim of certification and asks for the certificate.
- **A third price ladder on the domain**: €550 and €850, CHF 500 and
  CHF 775, 48 hours. It shares nothing with the euro ladder or the BRL
  one. **History since 15 December**: `/` sells the euro ladder's €600
  rung instead.

**Settled by the owner on the third day:**

- **The no-AI promises** (`Zero third-party AI exposure` in the meta
  description, `NO AI UPLOADS`, `Zero AI Uploads`, `never touch
  third-party AI apps`, `never upload client content to AI tools`; until
  his second page also `We work strictly offline` and `Zero cloud AI
  training`) are
  met by never putting a client's file into a public AI tool: he edits
  it by hand before any upload, uses a local model, or works by hand
  from a template.
- **The samples are illustrations, and that is his call.** They carry
  no label.
- **The 24-hour promise in the thanks stays, for now.**
- **`100% Human`, `encrypted EU storage`, `EU/CH COMPLIANT` and the
  second frame size were on this list** until he had them fixed; see
  *Then four flags fixed* above. If the page ever stores files in the
  EU for certain, the storage line can come back with the fact behind
  it.

## The tender set, promoted on 19 November (it was the annex lab)

**The owner said promote, and the lab is deleted.** What is live now:

| document | file | stylesheet |
|---|---|---|
| reference annex, private | `annex/_template/` | `assets/annex-2.css` |
| redacted sample, public | `annex/sample/` | `assets/annex-2.css` |
| review, English and Norwegian | `annex/_review-template/`, `-nb/` | `assets/annex-2.css` |
| VKR annex, five sheets | `annex/_vkr-beholdere/` | `assets/annex-2.css` |
| technical deck | `deck/_technical/` | `assets/deck-technical-2.css` |

- **`annex/_template/` and `annex/sample/` are written by
  `_tools/annex/build.py`** from one source, with the leak assertion.
  Edit the build, not the two pages.
- **Each stylesheet is loaded alone**: no theme, no `system.css`. Inter
  for everything read, IBM Plex Mono for everything found, both from
  Google Fonts. White stock.
- **Red is spent only on the required asterisk.** The reference number
  is ink, not red, which reverses the accent rule in the annex spec
  below for these documents.
- **The sample keeps its old head**: indexed, no robots tag, as it was.
  Its redaction set is unchanged.
- `assets/deck-technical.css` and the deck's stock photograph are
  deleted. **`assets/annex.css` and `themes/technical.css` stay, for
  `annex/proposta-motorhome/` alone**, which is still on the old system.
- `assets/img/doc-annex-1-520.webp` shows the old sample. No published
  page uses it; redraw it if the paused document fold returns.
- **The brand book shows the tender set, since 19 November.** Its
  `Tender annexes` card shows `brand/book-arv/img/doc-annex-2-520.webp`, the
  first sheet of the new sample, and `-1` is deleted. The card and the
  Documents rule name the tender set, Inter and IBM Plex Mono on white,
  and the card says each one comes as a page and a Word file. `reviews`
  left the book's lists of documents in the brand's three faces, because
  the review is on the tender set; the line that a review carries our
  domain in its last foot stays. The owner approved the copy first. It
  was changed in place, not through a lab, at his word.

**Word versions of the portrait documents** are made by
`_tools/annex/docx.js` and kept in `annex/_word/`. See that section below.

### The Word editions, 19 November

**The owner asked for a Word version of each portrait document**, so
`annex/_word/` holds five `.docx` files, private like everything behind
the underscore: `reference-annex`, `reference-annex-sample`,
`document-review-ENG`, `document-review-NOR` and `vedlegg-5-vkr`.

    NODE_PATH=$(npm root -g) node _tools/annex/docx.js
    python3 -I _tools/annex/docx_fix.py annex/_word/*.docx

- **Built from Word's own parts**, so a client can fill them: one section
  per sheet with its own header and foot, tables for facts, ruled rows
  and lines to write on. Same faces, sizes and order as the pages, and
  the same page counts, checked by converting each file to PDF.
- **The strings are copied into the script from the pages.** A change
  to a page belongs in `docx.js` in the same commit.
- **Line spacing is a multiple, never exact, since 19 November.** The
  first build set every paragraph to an exact leading copied from the
  page, and the owner could not edit the files: new text kept a fixed
  height, a spacer paragraph held a tall cursor, and Google Docs, which
  has no exact spacing, opened every line wide. `P()` now turns the
  leading the page asks for into a multiple of the face's single line
  (1.43 em for Inter, 1.30 for IBM Plex Mono, read off the fonts' win
  metrics), with 0.85 as the floor. Each paragraph mark takes its line's
  own size, and air between blocks is `before` on a 1 pt empty
  paragraph. The page counts held: 2, 2, 2, 2 and 5. **Do not bring
  `LineRuleType.EXACT` back** to paragraph spacing.
- **Built for Google Docs as well as Word, since 19 November.** The
  owner opened the files from Drive in Google Docs on the iPad and three
  things broke. The foot ran together, because Docs drops tab stops. It
  read `Sheet 1 of 4`, because the page field counts pages and Docs
  pushed each sheet onto a second page. And sheet 1's last line moved to
  page 2. So:
  - **The header and the foot are borderless one-row tables.**
  - **The sheet number is written in** (`Sheet 1 of 2`), not a field.
    Each section is one sheet.
  - **Air is spacing on a real paragraph.** `gap()` only marks it, and
    `flow()` hands it to the next paragraph as `before`, or to the one
    before a table as `after`. An empty spacer paragraph becomes a full
    line in an editor.
  - **Every table carries zero cell margins at table level** as well as
    per cell, because Docs otherwise pads each cell by 5 pt.
  - **The fullest sheets have room to spare.** In LibreOffice, every
    sheet has at least 17 mm free at its foot.
  **Google Docs cannot be run from this container**, so the Docs view
  is checked on the owner's device, not here.
- **Inter and IBM Plex Mono are embedded**, five static TrueType files
  in `_tools/annex/fonts/` (OFL). `docx_fix.py` handles the two schema
  traps recorded from the 18 November templates, the upper-case
  `fontKey` and the place of `embedTrueTypeFonts`, and adds that
  setting, which docx-js 9.7 leaves out.
- **The sample's redactions are solid block glyphs**, not shaded spaces.
  A renderer drops trailing spaces at the end of a line, shading and
  all, which left the redacted figure blank. The glyphs stand for
  nothing, the redacted strings are not in the file, and the build is
  checked by grepping `document.xml` and the PDF.
- **The photographs are pre-cut** to their frames in `_tools/annex/img/`,
  because a Word image cannot be cropped by the layout the way
  `object-fit` crops it.
- **Checked in LibreOffice, not in Word.** The page numbers in the foot
  render slightly larger there, because LibreOffice styles page-number
  fields its own way. Open one in Word before sending it.
- **A copy lives in Drive for easy access, since 19 November, at the
  owner's word**: `Product tenders / Tender set`, private, holding the
  five `.docx` files, a PDF of each, and `technical-deck.pdf`. Not the
  `Arvorealta Brand` folder, which anyone with its link can read. **Drive
  does not update itself**: after a rebuild, upload the new file with
  Manage versions so its link survives, as the brand book's files do.
  **A session cannot do that**: its Drive tool uploads a new file and
  cannot add a version. On 19 November, at the owner's word, the five
  `.docx` were replaced that way, as new files with new links, and the
  old five went to the bin. The PDFs in the folder are the web pages'
  own prints and did not change.

Everything from here to the brand book is the lab's record, kept for its
reasoning. Read `lab/annex/sample-b/` as `annex/sample/`, the lab
template and review folders as their live paths, and
`lab/annex/annex-lab-b.css` as `assets/annex-2.css`.

### The annex lab, 19 November (history)

**The owner asked for the tender annexes redesigned at the brand book's
standard**, with four references: a Bauhaus letter, an Eveo packaging
page, a Cartier receipt and the RSC mission page. His answers: the A4
template, the public sample and the document review; **neutral and
unsigned**, white stock and IBM Plex, no mark of ours. The client-brand
rule is unchanged.

- `lab/annex/annex-lab.css`: one self-contained sheet, no `system.css`.
  One row grammar: a hairline, the label hanging in a 40 mm left column,
  the content on the right. The reference number is the largest object,
  40 pt light, **in ink, not red**. Red is spent on the dot by the
  document's label and on the required asterisk. That differs from the
  live annex spec, where the accent carries the reference number and the
  section labels; promotion is the decision.
- `lab/annex/_build.py` writes `annex/_lab-template/` (full, private) and
  `lab/annex/sample/` (redacted, public, `noindex, nofollow`) from **one
  source**, and asserts that no redacted string reaches the sample.
  Edit the build, not the two pages.
- `annex/_lab-review/`: the review template on the same grammar. The
  Norwegian edition follows on promotion, in the same commit.

Measured: all six sheets fit at zero overflow, and print to two A4 pages
each. `pdftotext` on the sample finds none of the redacted strings.
**Second pass, the same day, on the owner's five notes.** The title is
now the largest object: 31 pt light, the full measure. The reference
dropped to 13 pt mono in the masthead, a filing mark rather than a
headline. **The body face is Inter**, with optical sizes, at 9.5 pt on
5 mm, which is still above the 9 pt competition floor. IBM Plex Mono stays
for labels. `The product is the specification.` is off the annex: a
slogan has no place in a scored document. The rows have 6 mm of air above
them, and the title 10 mm. Both sheets are now at the page budget, so
more air than this means fewer words or a third sheet. The record is two
by two at 15 pt, because four abreast ran past the right margin.

**Third pass, with the design skills.** `taste-skill` and
`ui-ux-pro-max` were run against the lab. The typography search
returned Public Sans, Source Sans 3 and Lato for formal and government
documents. Inter stays: the skill discourages it as a default but allows
it for a neutral, trust-first brief, and it beats all three at 9.5 pt.
Four changes came out of the skills:

- **The red dot by the document's label is gone.** It was decoration,
  which 9.F bans. Red is now spent only on the required asterisk.
- **No rule under every table or list row.** That is the skill's
  "laziest layout". The tables now have one rule under the head and one
  above the total, and the figures are tabular. That is also the Cartier
  receipt's own method.
- **No en dashes.** `2023-2027` takes a hyphen, per 9.G.
- **`Last word` became `Closing`.** The old label was a cute one.

**Lab B, the same day, because A was correct and not good enough.**
The owner's note was that the skills pass did not raise the level, and
he was right: A is one row grammar used six times, every object at the
same middle volume, which reads as a form. B sits beside it so the two
can be compared, and A is untouched.

- `lab/annex/annex-lab-b.css` and `lab/annex/_build_b.py`, which writes
  `annex/_lab-template-b/` (private) and `lab/annex/sample-b/` (public,
  `noindex, nofollow`) from one source with the same leak assertion.
  `annex/_lab-review-b/` is the review on B.
- **One focal point per sheet.** The title is 40 pt, medium, tight, on
  three hand-broken lines. The unit's own line drawing is the one big
  picture and bleeds off the right edge (RSC). The review's three counts
  are 96 pt light numerals.
- **No label column.** Content runs the full measure in two columns;
  labels sit over what they name.
- **Facts out of prose.** The specification is a table of five standards,
  the record four large light figures across the measure, the review's
  document facts a table.
- **Two heavy rules close each sheet** and almost nothing else draws a
  line.

Measured: all six sheets at zero overflow, nothing past the right
margin except the drawing, which bleeds on purpose; three PDFs of two A4
pages; `pdftotext` on the sample finds none of the redacted strings.
The review's counts read `00` until filled, because `[[n]]` at 96 pt runs
off the sheet.

**Lab B, second pass, on the owner's note** that everything above the
recipient held and what was below it, and sheet 2, did not.

- **Sheet 1 closes on a band**: one heavy rule, then the value delivered
  as the sheet's one figure (32 pt extra light, the currency small and
  raised in mono), with recipient, framework and certificate as a
  receipt-style list beside it. The label `Value delivered, 2023-2025`
  now says what the footnote used to explain, so the footnote is one
  line. Before, four values sat at one size directly on the closing rule.
- **Sheet 2**: the purpose is a standfirst under the parties, with the
  variant as one quiet line under it; the two tables no longer stretch
  to different row heights (`.cols` aligns to the start); the
  declaration is a pale panel rather than a ruled box; the supplier
  block is a closing band like sheet 1's. Both sheets now end the same
  way: a heavy rule, then the last thing to read.

Measured: zero overflow on all six sheets, two A4 pages per PDF, no
redacted string in the sample.

**Lab B is the direction, and on 19 November the owner chose to take it
to the whole tender set: build everything privately, then promote in
one commit.** Faces: **Inter** for everything read, **IBM Plex Mono**
for everything found, both from Google Fonts. Built so far, all
private and `noindex, nofollow`:

- `annex/_lab-template-b/` and `lab/annex/sample-b/`, from
  `lab/annex/_build_b.py`.
- `annex/_lab-review-b/` and `annex/_lab-review-b-nb/`, the review in
  both languages. **A change to one belongs in the other.**
- `annex/_lab-vkr-b/`, all five sheets of the VKR annex. Every string
  is the original's; the one addition is a `Sum 100 %` row, which the
  original's figures already add up to. The 65 per cent is the cover's
  one figure, beside the standfirst.
- `deck/_lab-technical-b/` on `lab/deck/deck-lab-b.css`, the seven
  technical slides at 1920 x 1080. **Two copy changes, flagged:** the
  cover carries the project title instead of `The product is the
  specification.`, which is a slogan made for one company, and the
  specification slide gained the headline `Five standards, one
  document.` so it has a focal point. The template's stock photograph
  is replaced by the planter photograph from `annex/_template/`.

**Two traps from the build.** A class name already in the sheet was
reused: `.blank` is the record's write-in field and sets
`display:block`, so `.tbl.fill.blank` turned five tables into blocks
whose rows overlapped the text under them. They are `.tbl.fill.open`
now. And **a table inside a fixed-height flex column shrinks below its
content** unless it is told not to: `.body > :not(.spacer)` carries
`flex-shrink:0`. Write-in rows draw their rule on the `tr`, because
empty cells measured narrower than their own table.

**Promoted the same day.** See the top of this section.

**Body was 10 pt on 5 mm at first, not the 6 mm baseline**, so the annex spec's
baseline figures describe the live sheets, not the lab. Delete the lab
when it wins or falls behind.

## The brand book, two editions (15 November)

**The public edition is on the site since 18 November, at
`arvorealta.com/brand/book/`, and the working edition is still not in this
repository.** The owner's three decisions:

- **Hidden, not locked.** `noindex, nofollow`, and nothing on the site links
  to it. The owner sends the link to whoever asks. **A client's book goes
  the same way**, to its own folder, with the same head and no link.
- **His real phone number stays on the business card drawing.**
- **Black is pure black, `#000000`.** The black files in Drive were
  exported in `#070D0B` and are to be re-exported; the book already says
  pure black.

**How it gets there:** `_tools/book/make_public.py` makes the public
edition from the working book, removing the working-only blocks.
`_tools/book/publish.py` then wraps it as a site page. It gives the page a
full head with the robots tag and loads the fonts from `/assets/fonts/`
instead of Google Fonts. It also copies every image the page names into
`brand/book-arv/img/` and deletes any it no longer names. The working book's
source comes from its artifact, never from a file in this repository.
**Anything in the working book that is not wrapped in `<!--M-->` reaches
the public page**, so that marker is the line between private and
published.

**On 19 November the owner retired the working edition.** He does not
need the dark book with its private notes. From now on the book is
changed in a lab copy and then published. **So `brand/book-arv/index.html` is
now the source**, and the two paragraphs above, and *The public
edition is generated, never edited* below, are history. The lab follows
this file's sandbox rule: a copy of the live page, `noindex, nofollow`, an
underscore name if it must stay off the site, and diffed against the live
page before it is promoted. **Both private artifacts, `Arvorealta Working
Book` and `Arvorealta Brand Book`, were deleted later the same day, at the
owner's word.** They cannot be restored. The site page is the only copy,
plus git. Every mention below of the two artifacts is history.
`_tools/book/make_public.py` and `publish.py` still run, but nothing is left for them to read. The last working-book note is not on any page now: the black
question (`#000000` or `#070D0B`) and the open uploads. The versions file
in Drive (`00 Start here`) lists the uploads.

**The book has download buttons, since 19 November, at the owner's
word.** Rules:

- **A font opens its Google Fonts page.**
- **Every other file opens its own Drive item**, at
  `drive.google.com/file/d/<id>/view`.
- **A file not supplied yet keeps its button**, dashed and not clickable,
  reading `Not yet`.
- **Nothing links the Drive folder.**
- **The masters are not linked.** `Arvorealta Brand` is shared as anyone
  with the link can view, so they can still be read by someone holding
  the folder link. The owner judged that harmless and did not restrict
  `Master`.

On publication: 34 live buttons and 9 waiting. **A Drive link survives a
new version uploaded with Manage versions, so replacing a file needs no
change here. A new file does need one**: its button gets the file's id
and loses `off`.

**The mark's fifth version card is `Icon`, since 19 November, at the
owner's word**, and it was `One colour`. It holds only the three app icon
PNGs (32, 180, 512). It reads `The symbol in amber on forest, square, for
the app icon and the browser tab.`, with `For: App icon, favicon` and
`Files: PNG, square`; the owner approved that copy. **`Symbol` holds the
symbol's files**: the SVGs in amber, forest, paper and black, and its
waiting print PDF. The one-colour sentence moved to the end of its
description. That took out two duplicate buttons, so the book now has
32 live buttons and 9 waiting. The Drive file names did not change.

**Every file's button sits under the picture it downloads, one file per
line, since 19 November, at the owner's word.** No section keeps a loose
row of links any more. The mark cards, the three grounds, the colour
swatches and the Drive tree each carry their own stack. **Documents
shows the stack for the page in the picker only**: Letter, Proposal
(cover and page), Deck, Business card. The social images go under `Web
pages` and the signature under `Email signature`. Each ground gained a
waiting `MP4 1920x1080`, so the book now has 32 live buttons and 11
waiting. The stacks set `display:grid`, so they carry
`.dls[hidden]{display:none}`, which is this file's `[hidden]` trap again.

**Montserrat is self-hosted for the book only**: `assets/fonts/montserrat.css`,
variable, latin and latin-ext. The book also needs Geist Mono at 600, which
`geist.css` does not carry, so the page declares it itself. Neither file is
loaded by `/`, `/brand/` or `/video/`, which render exactly as before.

Before 18 November the whole book was kept out of the repository because
the repository is public. That still holds for the working edition. The
public edition is written to be public, so its source being readable on
GitHub costs nothing. Both editions also live as private claude.ai
artifacts: the **working book** (`Arvorealta Working Book`,
dark and near black and white, every section with its state: Ready,
Proposed, To supply, Draft) and the **public book** (`Arvorealta Brand
Book`, on paper, only what is ready). The grounds were the other way
round for one version; the owner swapped them. On paper the quiet ink
runs at 68 and 62 per cent (5.9:1 and 4.8:1) and numbers take the
brick, because amber measures 2.4:1 there. The owner's call: the working book is the
source of intel, and a section reaches the public book when it is
useful to someone making media for him.

**The public edition is generated, never edited.** One source file
carries both: every block wrapped in `<!--M-->…<!--/M-->` is removed,
every `<!--P:…:P-->` is uncommented, `body.master` becomes
`body.public`, and the section and index numbers are renumbered so the
public book never skips one. Removed, not hidden: anyone can read a
page's source, so unfinished work has to be absent from the public file.

**It is a guideline, not a description of the site.** No spacing
values, no full type scale. Its backbone is the owner's four rules,
the same as `/brand/`'s system fold: message, colour at 70 / 20 / 10,
typeface, culture stack. It is also the template for a client's book,
published at `arvorealta.com/<client>` with the client's permission;
the owner's suggestion is a contract line granting it.

**What waits for the owner:** the other versions of the mark (only the
gold fan is on file), print values for the colours, the wardrobe and
music parts of the culture stack, redrawn social cards, and approval
of the proposed clear space (half the fan's height) and minimum size
(96 px, 20 mm). The old Design System artifact is superseded.

**On 15 November it became the design system template**, at the owner's
three answers: client-neutral with Arvorealta as the worked example, one
document system for our own documents, and Affinity Designer for masters.
Four parts were added, all marked Proposed in the working book:

- **The mark, in depth.** Its anatomy (point, pleats, crown, span, 2.7:1),
  five versions each with one job, and a size test that shows the render
  as an outline. **The primary mark is a render of a metal object, not a
  drawing**, so it cannot be embossed, stamped or printed in one colour,
  and it stops reading below about 96 px. The flat symbol is the first
  version to draw. The meaning of the fan stays out of the public book
  until the owner states it.
- **Space and shape.** One 8 px unit with steps of 8 · 16 · 24 · 40 · 64 ·
  104, a live measure (45 to 75 characters, 62 as the aim), two rule
  weights and four radii: square for print, 3 px for media, 16 px for
  surfaces, a pill for actions.
- **Documents.** Letters, proposals, reviews and decks on EB Garamond,
  Geist and Geist Mono. A4 at 20 mm top and sides and 23 mm foot, the
  annex's 12 × 10.5 mm grid, a 15 pt baseline of 48 lines, labels hanging
  in columns 1 to 3 and reading text in columns 5 to 12 (112 mm, about
  62 characters). Print on white. The deck keeps the 1920 × 1080 geometry.
  **This reverses the two-systems rule for our own documents only, and
  only once the templates exist**: until then `deck/` and `annex/` stay
  as they are, and *Two systems, kept apart* is rewritten when the first
  template replaces them. An annex under a client's name keeps the
  client's brand.
- **Files and Drive.** One folder per brand, numbered in the book's order,
  names as `client_asset_variant_colour_size.ext`, lower case and no
  accents, **no version or date in a live file's name** so a Drive link
  survives a new version, with replaced files in `99 Archive` as `_v01`.
  That is the opposite of the website's new-file-new-name rule, and both
  are right: a URL has to change to beat a cache, and a shared Drive link
  has to stay the same. A live name builder applies the rules.

The working book also carries a master-only section on making a client's
book: which parts stay the same and which are the client's.

**Documents are not made in Affinity, at the owner's word on 18
November.** Affinity Designer makes the mark, the business cards and the
social images, and nothing else. A template a client fills is a Word
file (`.dotx`), because Word is what clients use; our decks stay pages on
arvorealta.com, exported to PDF. **A Word template only looks right where
its faces are installed or embedded**, so they go inside every template.
The palette is `arvorealta_colour_palette.ase`, written here rather than
exported from Affinity: four RGB swatches in one group, which Affinity
and Adobe both import.

**The letter and the proposal were built on 18 November** as
`arvorealta_template_{letter,proposal}_a4.dotx`, outside this repository
like the books. They are A4 on the book's grid: 20 mm top and sides,
23 mm foot, a 15 pt baseline, and the reading column indented 58 mm so
labels hang to its left. The heading style holds both parts of the
section line, label then Tab then heading. Montserrat, Montserrat Medium,
EB Garamond and Geist Mono Medium are embedded as static TrueType from
Google Fonts. Two traps came out of the build. Word's schema wants the
`fontKey` GUID in upper-case hex, and docx-js writes it in lower case.
And `embedTrueTypeFonts` has to sit after `displayBackgroundShape` in
`settings.xml`, or the file fails validation. Flat colour on a vector is named `amber`; `gold` means the metal
render only.

**On 18 November the brand system's reading face became Montserrat**, at
the owner's word, in place of Geist. This file once recorded a
Cormorant / Montserrat pairing as decided against; that was a skill's
suggestion, and this is the owner's decision. EB Garamond and Geist Mono
are unchanged. **It is in the brand books and on the business card only.
`/`, `/brand/` and `/video/` keep Geist, by the owner's decision on
18 November, for convenience.** **History since 13 December**: `/` is
the bid visuals page now and reads in Montserrat, and `/brand/`
follows it since 14 December. `/video/` keeps Geist. The owner's mark files are in Drive,
`Arvorealta Brand/01 Mark`: the flat symbol (nine rays from one point),
the lockup with a spaced wordmark, and the one-colour set. **The
business card is 85 × 45 mm**, the owner's height, and paper on both
sides: the symbol blind-embossed on the front, 40 mm wide, and the name,
`Designer` and the contact on the back. The lockup was tried on the
front first and its wordmark's strokes measured 0.22 mm, under the
0.3 mm most emboss dies hold; the symbol's thinnest ray is 1.39 mm.

**The brand palette has no black, since 18 November, at the owner's
word.** Ink `#070D0B` and paper ink `#171412` measured 1.07:1 against
each other, so the palette carried two blacks doing one job. It is now
four colours: **Forest `#102F27`** for the ground and for type on paper
(12.0:1), **Paper `#EFEAE1`**, **Amber `#BD9059`** (5.0:1 on forest,
never text on paper) and **Bronze `#7A5530`** for labels on paper
(5.5:1, never on forest), in a 70 / 20 / 10 proportion with bronze
outside it. The owner asked for a green darker than the first proposal,
`#1C3A2E`; of the two he named, `#161B14` measures 1.05:1 against the
old paper ink and reads as black, so `#102F27` was taken. It is applied
in both brand books, the business card and
`arvorealta_colour_palette.ase`.

**The website keeps its own values: ink, brick and Geist**, by the
owner's decision on 18 November. They are a site exception, not brand
colours. Brick `#8E4A45` and bronze sit 1.01 apart in luminance and
both clear 4.5:1 on paper, so they do the same job and read as one
family; nothing new is made in brick.

**Since 13 December the book carries the three lines and the three
offers**, at the owner's word; see *The offers and the three lines* near
the top. *The message* opens on the principle, *The offers* is a new
section 03, and every section after it moved one number up. It was
changed in place on a branch, not through a lab, and reaches the site
when the branch is merged.

## Client brand books

**Client brand books have their own pipeline, and it lives outside this
file.** The owner types `/brand-book <Client>`, which is the skill in
`.claude/skills/brand-book/`: `SKILL.md` is the workflow, and it asks for
what is missing. `reference.md` beside it holds the rules every client
book follows. The scripts are in `_tools/book/kit/`. Each client has
`_tools/book/clients/<code>/`, holding `client.json` (everything that
varies) and `NOTES.md` (its own decisions). **Record a client's
decisions in its `NOTES.md`, not here.**

Books live at `/brand/book-<code>/`, `noindex, nofollow`, linked from
nowhere. They go live only with the client's permission. Eliria
(`brand/book-eli/`) is the first, and the template a new book is
copied from. `brand/book/` and `eliria/` are stubs that forward to the
two books' old paths, hash included. Delete one only when nothing says
the old link is still held.

## The social cards

**Since 14 December every live page shares its own card, on one design,
at the owner's word**: the mark large and centred, `ARVOREALTA` under it
in spaced mono, and the page's own line under that, on one line and
smaller.

| page | card | ground | line |
|---|---|---|---|
| `/` | `assets/og-home-2.jpg` | the dew still, `/brand/`'s fourth fold | `Competence everyone can see.` |
| `/brand/` | `assets/og-brand-2.jpg` | the hero's water | `Competence everyone can see.` |
| `/video/` | `assets/og-video-3.jpg` | the hero's dew still, mirrored | `Cut for the scroll. Built to survive it.` |
| `/bid-visuals/` | `assets/og-bid-visuals-1.jpg` | the hero's photograph | `Written once. Right every time.` |

- **One stylesheet, `assets/_og/card-2.css`.** Each card's file names
  only its ground and its line. The mark is 340px wide, from the 1200px
  file. The name is Geist Mono 600 at 20px with .42em of tracking. The
  line is EB Garamond at 44px, with its page's one italic word kept. The
  faces are the site's own, so a render makes no outside request.
- **Every line stays inside the middle 630px**, so a square crop keeps
  it. The longest, `/video/`'s, runs from 307 to 893.
- **`/`'s card carries `/brand/`'s line, at the owner's word, later on
  14 December**, on the green dew still, `ground-dew-1-720.jpg`, rather
  than flat forest. For an evening it was `og-home-1.jpg`: forest
  `#102F27`, an amber glow behind the mark and the hero's own line,
  `Make your data glow in the dark.` That file is deleted.
  - **Two cards now say the same line on two grounds**, and `/`'s card
    no longer names what its page sells. The title and the description
    shared beside it still do.
  - **The card is dark for a light page.** The page is on paper, and
    the gold mark on paper measures 1.35:1 at its median.
  - **A scrim of ink runs from .40 at the centre to clear at the
    edges**, so the still's pale sun is softened behind the mark and
    the green shows at the edges. At .55 the type gained about one
    step of contrast and the green went grey.
- **The office photograph is drawn 24 per cent larger from its left
  edge**, so the man's white shirt, its one bright object, sits right of
  the line and not behind it. Behind it, the line's brightest 2 per cent
  measured 4.39:1; beside it, 8.46.
- **Measured with the type hidden**, the brightest 2 per cent under each
  line:

  | card | name | line |
  |---|---|---|
  | `/` | 10.58:1 | 9.44 |
  | `/brand/` | 12.51 | 10.11 |
  | `/video/` | 10.58 | 9.48 |
  | `/bid-visuals/` | 5.93 | 8.46 |

- **JPEGs of 71 to 95 KB**, with `og:image:type`, width, height and alt
  on all four pages. `/`'s tags are written by `HEAD_LIVE` in the
  promote script, and its `twitter:card` is `summary_large_image` now.
- **`/video/` and `/bid-visuals/` keep their descriptions**, which still
  describe the pages.
- **`/video/`'s card moved to the dew with its hero, on 15 December**,
  mirrored so it is not the home card's picture, under the same scrim
  as the home card. `og-video-2.jpg`, the water card, is deleted.
- **`assets/og-video.png` is deleted**; nothing else used it.
  **`assets/og.png`, `assets/_og/index.html` and `card.css` stay for
  `reference/` alone**, in the retired Cinzel and Playfair, with the old
  offer page's line.
- **Redraw** with `CHROME=/opt/pw-browsers/chromium sh
  assets/_og/render.sh`, which draws all five, or name the pairs to draw
  one. The Chrome render matches Playwright's to under 1.2 of 255. A
  new picture gets a new name.
- **Platforms keep a card they have fetched.** LinkedIn's Post
  Inspector and Facebook's Sharing Debugger fetch it again on request.

## The favicon

**Every published page carries `<link rel="icon"
href="/assets/favicon.svg" type="image/svg+xml">`**, the old mark, and a
new page takes the same line. The app icon was tried as the favicon on
21 November and the owner preferred the old mark.

**The brand books are the exception, since 22 November, at the owner's
word: each book's favicon is its own logo's symbol, in the brand's dark
on a light browser and in white on a dark one, with no ground behind it.**
One square, transparent SVG switches with `prefers-color-scheme`, written
by `_tools/book/kit/favicon.py` from the symbol file, the brand's dark and
`#FFFFFF`: `brand/book-arv/img/arvo-favicon-2.svg` (forest),
`book-eli/img/eliria-favicon-2.svg` (ardósia) and
`book-mre/img/mulheresreais-favicon-2.svg` (raiz). **No PNG `rel="icon"`
sits beside it**, since that square icon carries a ground and some
browsers prefer it; the first build kept one and the owner saw the ground.
**No `apple-touch-icon` either, since 23 November, at the owner's word**:
Safari shows it in tabs and on its start page, so the photographic 180 px
icon was being read as the favicon. A page saved to a home screen gets the
browser's own tile.

**Since 23 November the SVG has two transparent PNGs beside it**,
`<slug>-favicon-2-32.png` and `-192.png`: the same one-colour symbol in the
brand's dark, no ground, written by `_tools/book/kit/favicon_png.js`. **Chrome
on iPad takes no SVG favicon**, so with the SVG alone it asked Google's
favicon server, and that server still holds the 21 November app icon (the
symbol on forest) for the whole domain. Checked at
`t1.gstatic.com/faviconV2?...&url=https://arvorealta.com/brand/book-mre/`:
a 16 px forest square for every path. Clearing the browser does not clear
it. The PNGs come first and the SVG last with `sizes="any"`, so a browser
that reads SVG still gets the light and dark switch. **The PNGs switch too, by script**: each has a
`-light` twin in white, and one line after the links swaps `href` to it
when `prefers-color-scheme: dark` matches, and back on a change, because
Chrome on iOS honours neither SVG nor `media` on an icon link. Without
script a browser gets the dark pair.

## The pricing ladder

**Since 15 December the euro ladder is on `/` and `/brand/`**: `/`
sells its €600 rung, `One document`, however many pages, in 48 hours,
and `/brand/` all three, at 48 hours, 7 days and 4 weeks, with CHF 550,
2,200 and 7,325. Each fee starts by email. The €550 and €850 diagram
packs are retired. `/bid-visuals/` is legacy and still says 3 days for
the €600 rung. See *The offer, settled on 15 December*. The paragraph
below is history where it disagrees.

**There are three ladders on this domain and this section is the euro
one, which sells on `/bid-visuals/` since 13 December.**
`/proposta-motorhome/` carries a separate four-tier ladder in BRL for a
different market; it shares the credit-walks-up mechanic and shares no
figure. The home page sells the diagram pack at €550 and €850, CHF 500
and CHF 775, and states no credit. Changing one does not change the
others, and nothing checks them against each other.

**Since 13 December the studio's offers are three stages**: the diagram
pack, the document system and the identity system. They carry no prices,
and this ladder has not been reconciled with them. The mapping and what
is open are in *The offers and the three lines*, near the top.

Three tiers on `index.html` and a free step that is not one.
**Free** one page scored · **€600** one document · **€2,400** the full
document standard · **€8,000** identity system.

**The free step is the mouth of the funnel and it is not a rung.** It is not
bought, nothing credits into it, and it carries the page's only action —
which is why it lives in the hero, the nav and the close, with one line and
the same action under the ladder row rather than inside it. The ladder fold
itself shows the three things that have a price. It stood as four rungs for
a while, with Free as the first; the owner asked for the earlier three-tier
fold back and that is the shape now.

The credit only works walking up — you cannot buy the €2,400 first — and the
page keeps one CTA label for one intent.

Every tier credits in full into the one above. €600 comes off the €2,400,
€2,400 comes off the €8,000, and €600 credits into €8,000 directly if the
middle rung is skipped. Credits never expire.

**The ladder fold's headline is `Then make it a system.`** It is the bridge
from the open tender above it to the top rung, and it states the ladder's own
mechanic rather than a claim: one document, then the document standard, then
the identity system, which are the tiers' own names. The credit line sits
under it as the lede.

**That lede no longer carries the €8,000-against-€11,000 figure**, which it
did until the owner replaced it. The mechanic survives in each card's credit
line, and the reasoning below is unchanged, but the single sentence that made
the whole ladder legible at a glance is off the page. If the credit ever
stops landing with readers, that figure is the first thing to put back.

**€8,000 is chosen, not rounded.** High enough that €2,400 reads as reasonable
rather than suspiciously cheap, close enough that the step does not look like
it is missing a rung, and under the €10,000 mark where most of these companies
need a second approval signature. The credit is what holds that: a client who
walks the whole ladder spends €8,000 in total, not €11,000, and so never
crosses the threshold. Break the credit and the price logic goes with it.

Do not simplify the mechanic and do not round the numbers. If a price looks
wrong, say so and give the reasoning. Changing one is not a copy edit.

**The terms are 3 days, 7 days and 4 weeks.** They were 3, 7 and 14
days, at the owner's word on 15 November, in place of `3 to 4 days`,
`two weeks` and `six weeks`. They changed on `index.html`, the lab and
`reference/index.html` together, in all three languages: `3 dager` /
`7 dager` / `14 dager` and `3 päivää` / `7 päivää` / `14 päivää`.

**Since 14 December the identity system's term is 4 weeks, a fixed
deadline, at the owner's word**: `4 weeks`, `4 uker` and `4 viikkoa` on
`/bid-visuals/`, `4 weeks` on `reference/` and on the brand book's
price columns, and `4 weeks · fixed deadline` on `/brand/`. He said
to substitute it everywhere the brand's deadline is stated. The brand
book's Geist Mono specimen, `What it costs · 14 days · Option 01`, is
sample text and was left. The other two terms did not move.

**Since 15 November the ladder's lists are the owner's**, and `One
revision round` is no longer on the €2,400 card; the term below still
holds. The identity system ends on `Full document standard`, and the
Swedish comparison under the row is gone. See the `lab/home/` section.

€2,400 includes one revision round. Past that it is a new agreement at a new
budget, never an extension. What €8,000 excludes is settled in the scope
document agreed before the work starts, not listed on the page.

## Files

```
index.html              the home page since 13 December: the 48-hour bid
                        visuals offer, written from _lab/bid-visuals/ by
                        _tools/lab/promote_bid_visuals.py, with its two
                        italic fonts in assets/fonts/ as
                        ebgaramond-italic-google-*. Tailwind classes
                        with the CSS compiled in by the same script, no
                        CDN; edit the lab, never this file. English,
                        Norwegian and Finnish since 14 December
_lab/bid-visuals/index.html
                        the home page's source, private since
                        14 December: Tailwind from its CDN, previewed
                        with python3 -m http.server from the repo root
brand/index.html        brand identity: the work and the identity system
                        offer, on the owner's draft since 14 December.
                        One self-contained file, edited by hand. Dark,
                        with a paper close. Seven folds, locked by scroll
                        snap from 980px up. English, Norwegian and
                        Finnish since 15 December
brand/book-eli/index.html
                        a client's brand book, Eliria, noindex, nofollow,
                        linked from nowhere. Portuguese
brand/book/, eliria/    stubs forwarding to the two books' old paths
brand/book-arv/index.html
                        the public brand book: noindex, nofollow, linked
                        from nowhere. The source since 19 November: change
                        it in a lab, then promote. Download buttons point
                        at single Drive files. Pictures in brand/book-arv/img/
branding/index.html     a noindex stub redirecting to /brand/
home/index.html         a noindex stub redirecting /home/ to /
proposta-motorhome/index.html
                        a Portuguese offer page on the retired editorial
                        theme, noindex, with its own four-tier BRL ladder.
                        Not the same file as annex/proposta-motorhome/
video/index.html        video portfolio. One self-contained file on
                        /brand/'s interface since 6 November; English,
                        Norwegian and Finnish since 15 December
bid-visuals/index.html  the offer page, the home page until 13 December.
                        One self-contained file, hand-written CSS, vanilla
                        JS, no build step and no Tailwind. On /brand/'s
                        interface since 6 November: five one-screen folds,
                        the gate inside the hero. Three languages, the
                        intake form and the tender clock. lab/home/ is
                        built from it
reference/index.html    the first offer page, kept for reference — noindex.
                        Still where the original ladder copy lives
templates/index.html    index of every template
deck/<slug>/index.html  one deck per folder
annex/<slug>/index.html one A4 annex per folder
annex/_review-template/
annex/_review-template-nb/
                        the template for a scored document review, English
                        and Norwegian. The six real reviews moved to the
                        private Professional repository on 12 November
assets/
  img/                  photography, as webp + jpg at the widths the source
                        actually holds — the name carries a version:
                        after-1-<width>.<ext>; and the primary mark,
                        arvo-mark-1-{132,600,1200}.webp, 132 for the bar;
                        and proof-before-1.webp, the anonymised before
                        page in fold 02 of /, since 19 December
  land/                 the brand page's 54 landscape frames, 18 marks on
                        three grounds — <slug>-<ground>-<ver>-<width>.webp.
                        Eliria's three are built by _tools/portfolio/eliria.py
  video/                the hero clip; the owner's own footage,
                        ground-{water,paper}-2-720.{mp4,jpg}; and
                        ground-dew-1-720.{mp4,jpg}, the direction fold's
                        bed and /video/'s hero, generated and supplied by
                        the owner
  vedlegg-5/            the open tender's example PDF and fillable Word file
  fonts/                Geist, Geist Mono and EB Garamond upright and
                        italic, self-hosted woff2
  themes/arvorealta.css tokens for the editorial system
  themes/technical.css  tokens for the technical system
  system.css            structure only — no colour, no typefaces
  deck.css              editorial deck — slide geometry + print
  deck-technical-2.css  technical deck, self-contained, since 19 November
  annex-2.css           tender annexes, self-contained, since 19 November
  annex.css             the old A4 system, annex/proposta-motorhome/ only
  site.js               live clocks, scroll reveal — reference/ only
_references/            design references, private: explee-home-1.jpg, the
                        core reference, and explee.md, read fold by fold
_prompts/               prompt templates, private: decision-diagram.md turns
                        one dense bid page into a diagram plan, from the FT
                        Visual Vocabulary, LIDA's steps and the dataviz
                        rules, then builds it as HTML, PPTX or DOCX from
                        native objects. Run once, on a public page. The
                        process around it is the decision-diagram skill
CNAME                   custom domain
```

Pages load a **theme first, then `system.css`.** Order matters: the theme
defines the custom properties the system reads.

## Two systems, kept apart

There are two visual identities and they are meant to stay separate.

| | Editorial | Technical |
|---|---|---|
| Theme | `themes/arvorealta.css` | `themes/technical.css` |
| Type | Cinzel · Playfair · Shippori Mincho | IBM Plex Sans · IBM Plex Mono |
| Ground | warm greige, ink green, taupe | white, near-black |
| Job | presenting concepts | products, manufacturing clients, tenders |
| Deck | `deck.css` → `deck/_template/` | `deck-technical.css` → `deck/_technical/` |
| Document | — | `annex.css` → `annex/_template/` |

They share exactly one value — the accent red `#C7392F`. That is what keeps
them the same firm's work while letting each do a job the other cannot.

**The two deck stylesheets duplicate the canvas maths on purpose.** Sharing a
base would mean every editorial tweak risked the technical deck and the
reverse. The geometry is identical so a slide can be moved between them;
nothing else is. Their root classes differ — `.deck` and `.deck-t` — so the
two can never be loaded onto one page by accident.

Rules below marked **editorial** apply to `deck.css` only. The technical
system's rules live in the annex spec and in `deck-technical.css`.

## The editorial system

Three typefaces, loaded from Google Fonts in each page `<head>`:
**Cinzel** for labels, **Playfair Display** for display type and numerals,
**Shippori Mincho** for body.

Palette: ink `#17352C`, ground `#D9D7D4`, secondary `#5A6B63`, accent red
`#C7392F` — the red is used **once per page at most**, to mark the point of
failure. Never decoration.

The red cannot carry small text on paper. It measures 3.61:1 there, under the
4.5:1 a reader needs, so on a light ground it is available as a graphic mark
and not as a word. The offer page currently spends it nowhere, which the rule
allows; eight red dashes in the comparison did not.

**The red belongs to the light grounds, and they are the whole list.** Measured
against every ground in this theme: paper 3.61, paper-2 4.01, paper-3 4.47,
taupe 2.40, ink 2.56. The three papers clear the 3:1 a graphic mark needs and
not one of them clears the 4.5:1 a word needs, which is the rule above stated
across all three rather than only on paper. **Taupe and ink clear neither**, so
the red does not appear on them at all, as a mark or as anything else.

This file said for a while that the red mark lives on paper or ink. The taupe
figure was measured and the ink one was not, and the ink half was wrong. A
statement slide reverses out to full-bleed ink, so there is no point of failure
to mark there in red. Use `--paper-3` or a light value at low opacity instead.

Muted brick `#8E4A45` is the **mark**. The red says something failed; the mark
says here is the thing. Its contrast writes its own rules, and all three are
hard:

- **Never on ink.** 2.03:1, far below the 3:1 a graphic mark needs. The mark
  belongs to the light grounds — 4.55:1 on paper, 5.05 on paper-2, 5.63 on
  the paper-3 cards
- **As a fill it carries only `--on-mark`**, the warm beige `#F7F3EC`, at
  5.90:1. Paper-3 on the mark is 4.55, which passes but sits far closer to
  the floor, so the beige is not interchangeable with the other light values
- **It is `#8E4A45` and not `#A85751` for one reason.** The lighter brick was
  the first choice and it measures 3.53:1 on paper, under what small text
  needs. Darkening the value four steps clears 4.5 while reading as the same
  colour at eyebrow size. Do not lighten it back
- **Never in the same block as the accent red.** They sit 1.26 apart in
  luminance and share a hue family. Read together they look like a printing
  inconsistency rather than two decisions

On the offer page the brick carries the eyebrows on the light grounds, the
tier card's `.step`, the ladder bullets' dashes and the tender card's own
marker — five places, checked in the file. **`.tag`, `.vocab` and
`.heroqual` are gone**: they belonged to the Tailwind page and no live page
defines them. The recommended tier used to take the mark as its ground and
now takes the price gradient instead.

**`.heroqual` no longer exists on any live page**, and the reasoning is kept
because the move is reusable: a label over the line it names, which is the
annex field brought across — a small mark eyebrow that is found, and under
it a sentence in ink that is read. It carried the hero's audience gate,
which had been set in the notes' size and grey while doing a different job.
Caps and a contour were the obvious fix and the wrong one, because the line
runs to 58 characters, past where tracked capitals stop reading. **On the
rebuilt offer page that gate is the `.gate` strip under the hero**, which is
the same answer by a different route: out of the hero, into the strip.

**`--ink-soft` measures 3.93:1 on paper, under the 4.5:1 small text needs.**
It carries the standfirst, every hero note, the figure captions and the
second line of the document caption, so this was the one contrast on the
offer page that did not clear. Darkening the token to about `#4C5B54` fixes
all of them at once and changes nothing structural. It was not done for a
long time because it shifts the whole page's temperature, which is a
decision rather than a fix.

**It is now done on one page and not in the theme, and the two disagree.**
Measured in the files: `index.html` ships `--ink-soft:#4C5B54` at 4.99:1 on
paper and 6.18:1 on paper-3; `assets/themes/arvorealta.css` still carries
`#5A6B63` at 3.93:1, and that is what `reference/`, the decks, the annexes
and `/proposta-motorhome/` render. **The darkened value won on the page that
was rebuilt and nothing carried it back to the theme.** Taking it is one
line in one file; the reason to pause is that it moves the temperature of
every deck and annex at once, which no one has looked at.

On the ink ground the same value measures 2.35:1 and is unusable. Anything
crossing into `.inv` takes `rgba(233,231,228,.75)` at 6.73:1, and an eyebrow
there takes `.6` at 4.91:1. **The mark never crosses** — 2.03:1.

The **price gradient** is sampled off the Turvatikas ground: amber `#954D13`
running through `#743813` to chocolate `#5A200A`, at 45deg so the light end
sits at the low corner as it does in the original. Three uses. It fills the
prices on the two light tiers, it grounds the recommended tier, and it fills
the nav action, which the mark used to fill. The hero and the close carried
gradient buttons for a day and now carry text links again, so the nav is the
only action wearing it. It cannot
do both on the same card — a gradient numeral on a gradient ground is the same
colour at the same point — so that tier's price stays `--on-mark`, which
measures 5.67:1 against the amber stop at its worst and 11.54 at the
chocolate end. As price fill on the light grounds the stops run 4.37 to 11.01,
and prices are display size, where the floor is 3:1. That rule is guarded by
`@supports`, so a browser without `background-clip:text` shows ink rather than
an invisible price.

Third ground: warm taupe `#BEAE9E`, carrying **ink** type at 6.16:1. A third
ground cannot be a mid-tone — every clay and umber between paper and ink
fails both text colours at once (4.4:1 and below). Two rules follow from the
contrast, and both are hard:

- **Never the accent red on taupe** — 2.40:1. The red mark lives on the light
  grounds, and neither taupe nor ink is one of them. See the measured set above.
- **Never taupe as a panel beside paper** — 1.50:1 apart, so they read as a
  printing error rather than a choice. Taupe is a whole-slide ground.

Its job is evidence — image and case slides — so a deck reads
**paper** (argument) → **taupe** (evidence) → **ink** (statement).

**A photograph is a fourth ground, and it is the only one that has to be
measured per image.** The other three are single values with fixed contrast
figures written above. A photograph is thousands of values, and the figure
that governs is not its average but its worst pixel under the type.

Measure before you design on one, and measure **the strip each object sits
in**, not the frame. A frame average hides the only thing that matters, which
is what is directly behind a glyph.

**The current photograph is dark and the band carries its own ink ground**, so
the type is bone and the wash token `--hero-photo` runs at 1. There is no wash
and no vignette. Measured on `after-1`, bone over the picture across the left
half of the frame, which is the column the hero's objects occupy:

| | median | brightest 2% |
|---|---|---|
| whole type column | 8.76:1 | 1.44:1 |
| under the eyebrow | **3.28:1** | 1.45:1 |
| under the headline | 7.25:1 | 1.95:1 |
| under the standfirst | 9.49:1 | 3.75:1 |

**Only one object fails, and it is the eyebrow.** The picture is a dark room
with bokeh highlights, and the eyebrow is the one line sitting in the band
where those highlights run. Everything below it is comfortably clear: the
headline needs 3:1 at display size and has 7.25, the standfirst needs 4.5 and
has 9.49. The 1.44:1 figures are the highlights themselves, which are small,
scattered and mostly not under type.

**So the fix for a dark photograph is vertical, not a wash.** Move the object
out of the bright band, or drop it. Washing the whole picture to rescue one
11px line costs the picture and fixes nothing the other three objects needed.

That is the opposite of what the previous photograph required, and it is why
the ladder of wash values that used to live here is gone with it. `gateway-3`
was light, held near-white and near-black inside any box that could be drawn
on it, and nothing cleared anywhere at any setting. A picture like that has to
be lifted over a light ground; a picture like this one has to be left alone and
designed around.

**The stylesheet's name is its own content hash, and `_build-css.sh` is the
only thing that should write it.** A changed value served stale costs ten
minutes. A changed **class name** served stale costs the page: the new HTML
asks for a rule the cached stylesheet has never heard of, so the rule does
not exist at all and the element renders with nothing. That is how a hero
with a corrected `min-height` arrived on the owner's screen with no
`min-height` whatever, looking worse than the bug it fixed. Twice in one
session a fix was reported as still broken when the fix was live and the
stylesheet beside it was not.

**History: the build script and the stylesheet are deleted.** Run
`sh _build-css.sh` after any change to **`video/index.html`** or
`_tw.src.css` was the rule while they existed. It compiles, hashes the output, names the file after the
hash, repoints the page and deletes the previous one. Never hand-edit the
compiled CSS and never rename it by hand. **It used to say `index.html`
here, and that is now wrong in a way that would waste a session**: the offer
page has no `<link>` to rewrite and no class for the compiler to find.

**Every file the page links to carries a version in its name, not only the
photographs.** GitHub Pages serves `max-age=600` with an ETag, so a file whose
name has not changed is held for ten minutes and, on a phone that has the page
open, often longer. That is long enough for the owner to look, see the old
thing, and reasonably conclude the deploy failed. It has now cost three round
trips: once on the hero image, once on the stylesheet carrying the wash. The
stylesheet is `assets/tw-<hash>.css` for exactly that reason. `index.html` itself
cannot be versioned, since it is the entry point, and its ten minutes are the
one wait that has to be lived with.

**A new photograph gets a new filename.** Overwriting `foo-1920.webp` with
different bytes leaves every browser that has seen the page serving the old
picture from cache, and the deploy log will tell you it succeeded while the
owner, on their own phone, sees the old one and reasonably concludes the work
did not land. That happened once and cost a round trip. The version sits in
the name — `after-1-<width>.<ext>` — so the URL changes when the content does
and no cache can hold the wrong file. Delete the old set in the same commit.

**Re-measure when the image changes, and delete the old table with the old
file.** A different photograph is a different set of figures, and a table left
behind describes a picture nobody can see. `gateway-3` was the third hero
photograph and the one the wash ladder was built on; it was light, it failed
every contrast at every setting, and the whole apparatus of washes and
vignettes existed to make it usable. It is deleted and so is its table.

**With no wash, the picture decides where type can go, not the layout, and
which lever you have depends on which way the ratios fall.** The band is the
whole viewport now, so at 1440 × 900 the container is 1.600:1 and `after-1` is
1.783:1. The picture is the wider of the two, so `object-fit: cover` scales it
by height and crops horizontally: the **vertical** half of `object-position`
does nothing at all and the horizontal half is the only lever. That is the
reverse of what this file said while the band was 1440 × 736, and the reverse
is worth checking before reaching for the property.

**Measured, the lever does not save the eyebrow.** Swept across the full
range, bone over the ground under each object:

| `object-position` X | eyebrow | headline | standfirst |
|---|---|---|---|
| 0% | 3.16 | 8.74 | 9.56 |
| 45% | 3.34 | 7.30 | 9.16 |
| 62% | 3.49 | 7.25 | 9.49 |
| 100% | 3.16 | 7.85 | 10.00 |

The headline and the standfirst clear comfortably everywhere. **The eyebrow
clears nowhere**, because it sits in the band where the picture's highlights
run and that band moves with the crop. 3.49:1 passes the 3:1 a graphic mark
needs and fails the 4.5:1 a word needs. It takes full bone rather than
`bone/75` for the quarter-stop that buys, and beyond that there are two
honest fixes and no third: drop the line, or move it out of the band. The
audience gate it carries is already stated in the strip one fold down, which
is where this file says that kind of line belongs.

Three rules follow, and they are the same shape as the taupe rules above:

- **Only ink crosses onto a washed photograph.** At 0.35 `--ink-soft`
  measures 2.58:1 there and the mark 2.35:1, and both fall further as the
  picture strengthens. Ink is the only value that holds at any setting of the
  token, so the standfirst and every eyebrow take full ink over the image
- **The band runs full bleed and fades out, it is never a panel.** A
  photograph inset beside paper is the taupe mistake with more detail in it.
  A radial vignette carries bone at the edges out to the page's own ground at
  the last stop, so the band has no seam and the frame ends where the light
  runs out rather than where the markup does
- **The picture spends the page's accent.** The hero image already carries one
  brick line. Under the once-per-page rule the CSS does not spend it again
  above the fold

**Measure the image, not the layout.** The figures above belong to this
photograph. A different one is a different set, and the only honest way to
get them is to sample the file.

Web type scale lives in `system.css` and is fluid (`clamp`). Body line-height
is 1.75; display is 1.04. That contrast is the system's signature — keep it.

### Deck spec (1920 × 1080)

- Margins are set so the **headline** and the footer sit the same distance
  from their edges — 155 px of ink to ink. Balance to the section label
  instead and you are weighing a tick mark against a line of type, which is
  what made the top look heavy. Content area starts at 100, the label rides
  above the headline as a kicker, the headline itself starts at 140, and the
  footer holds 140 clear of the bottom edge
- Grid 12 columns × 100 px, 40 px gutters (12×100 + 11×40 = 1640)
- Baseline 40 px — 20 per slide. **Display is exempt** and always was: 96/100
  is not a multiple of 40. Label and body snap; display keeps the 1.04
  leading, which is the part that reads as ours
- Display **Playfair Display 96/100**, tracking −0.012em
- Body **Shippori Mincho 24/40**
- Label **Cinzel ALL CAPS 17/40**, tracking +0.16em
- Running footer, baseline 100 px from the bottom: project and page as one
  cluster left (`Deck Template · 3 of 7`), site right. There is no header —
  identification sits at the foot so a page pulled out of the deck still says
  what it is. Contact details are not running chrome; they close the deck
- Section labels read `01 · THE PROBLEM` with a hairline rule to the right margin
- Statement slides reverse out: full-bleed ink, display type only, no chrome
- Interior slides hang from the top left: section label, then the headline at
  full display size. The air collects at the foot
- Rules 1 px, ink at 18% opacity

### Technical deck spec (1920 × 1080)

**History since 19 November**: `deck/_technical/` is on
`assets/deck-technical-2.css` now and `deck-technical.css` is deleted.
The figures below describe the old sheet.

`deck-technical.css` with `themes/technical.css`. Same canvas, margins, grid
and baseline as the editorial deck, so a slide can move between them. What
differs:

- **Four type roles, not three.** Display 96/100 weight 600 · **Value 56/80**
  · Body 24/40 · Label mono 17/40. A technical sheet states figures as
  fields, and a figure set at body size is not a figure. That extra level is
  the reason this system exists
- Labels are **IBM Plex Mono**, tracking +0.06em. Mono is already wide, so it
  needs far less tracking than a serif small cap to read as a label
- **Two rule weights only:** 3 px in ink closes a slide, 1 px at 20% divides
  columns and field rows
- The accent carries the reference number, section labels and the statement
  bar — it is wayfinding here, not a single mark
- Grounds are white and near-black. There is no third ground; the taupe
  belongs to the editorial system

### Annex spec (A4)

**Since 19 November this describes `assets/annex.css`, which only
`annex/proposta-motorhome/` still loads.** The tender annexes are on
`assets/annex-2.css`: 20 mm sides, 16 mm head, 24 mm foot; title 40 pt
on the cover and 30 pt on a section sheet; body 9.5 pt Inter on 4.9 mm;
labels 7.5 pt Plex Mono; red only on the required asterisk. The rules
below on redaction, page budget, no maker's mark and the review are
unchanged and still govern.

A deck is for presenting; an annex is for submitting, and the two obey
different masters. The deck scales a 1920 × 1080 canvas with a `--px` unit.
`annex.css` does not scale at all — it is set in the units print is measured
in, millimetres for the page and points for the type.

**Annexes use a second theme.** `themes/technical.css`: white stock,
near-black ink, **IBM Plex Sans** for anything read as a sentence and
**IBM Plex Mono** for every label and figure. The deck theme persuades; this
one is built to be scored by an engineer, and IBM Plex was drawn for
technical documentation. The two themes share exactly one value — the accent
red `#C7392F` — which is what keeps them the same firm's work.

Two differences from the deck's rules, both deliberate:

- **The accent is a system colour here, not a single mark.** It carries the
  reference number, the section labels and the statement bar. On a deck the
  red appears once; on a technical sheet it is the wayfinding.
- **Two rule weights, and only two.** 0.6 mm in ink closes the page — above
  the masthead, below the last block. 0.25 mm at 20% separates rows inside a
  block. Nothing else draws a line.

Facts are stated as **fields, not sentences**: a mono label with the value
under it, so an evaluator scanning for a sum or a date finds it without
reading. Narrative prose stays sentence case — the reference sets its
overview in full capitals, and past about forty characters that stops being
readable, so it is the one thing from the reference not copied.

- Page 210 × 297 mm. Margins 20 mm sides, 24 mm head, 27 mm foot. The
  strictest published tender rule found is 15 mm, so every edge clears it
- Content 170 × 246 mm — 41 baselines of 6 mm
- Grid 12 columns × 10.5 mm, 4 mm gutters (12×10.5 + 11×4 = 170)
- **Nothing a reader reads sits under 9 pt, and the floor is a compliance
  decision, not a taste one.** Published tender rules put the floor for
  proposal body text at 9–11 pt depending on the procedure. 11 pt clears all
  of them; 10 pt clears most. The template runs body at 10 pt and the sheet 2
  standfirst at 9 pt, which buys the page budget back. **Check the procedure
  before submitting an annex built from this template**, and take body back to
  11 pt if it names a higher floor. Field values and table figures carry the
  weight instead — they are what an evaluator scans, and they sit at 15 and
  11 pt. Labels are not read, they are found, and at 8 pt they are furniture
  rather than submitted text
- **There is one label size on the sheet and no exceptions to it.** Every set
  of capitals that names something — section eyebrow, field label, table row
  label, signature line, running foot — is 8 pt mono. Capitals at more than
  one size read as a mistake before they read as a hierarchy. The statement
  block is the only capitals on the page that are not a label; it is display
  type carrying a sentence, and it keeps its own size
- Scale 30 / 22 / 15 / 11 / 10 / 9 / 8: reference number, title, heading,
  statement and field value, table figure, body, standfirst, every label.
  Sheet 1's title spent a while at 18 pt, because two long lines were sitting
  level with the reference number and competing with it. Tighter leading and
  two baselines of air under the masthead fixed that at the cause, so the
  title is back at 22
- **The proportions are the design, not the sizes.** A label sits well under
  the body because a label is found rather than read; a field value sits well
  over it because the whole point of setting a fact as a field is that the
  figure is bigger than its name. Both sat at 11 pt for a while, which is
  exactly why neither worked
- **Space is measured in baselines.** 6 mm sets a block off from the one
  above, 12 mm opens a new section, and a block with neither belongs to the
  thing above it. A label is one object with what it labels, so nothing at
  all sits between them. Arbitrary 4 mm gaps are what drift a page off the
  grid, and there are none left. **An annex loads `system.css` before
  `annex.css`, so a loose rule in the shared sheet lands on these pages.**
  One did: `.field{margin-bottom:clamp(1.75rem,3.5vw,2.5rem)}`, left behind
  by a web form no page has any more, put 10.58 mm under every field block
  on every sheet — a viewport-relative value inside a document measured in
  millimetres, 4.58 mm off the baseline. It is gone, and the one baseline
  it was accidentally providing is stated in `annex.css` instead. Before
  adding a rule to `system.css`, check what it does to an A4 sheet
- A title that runs to two lines takes `.title-2`, which tightens the leading
  to 9 mm so the pair reads as one object and still lands on the grid at 18.
  It is for two lines and only two, and it is what lets a two-line title hold
  the full 22 pt without crowding the reference number
- **A signature row is three baselines and all of its air is above the rule**,
  because that is where the pen goes. 12 mm to write in, the rule, then the
  label immediately under it. Space below the rule is space nobody can use,
  and it pushes the label away from the line it names
- **`annex/sample/` is the published one, and it is redacted.** It is the
  same two sheets with the client, the contract values, the notice references
  and both images removed, marked `Redacted sample` in the running foot the
  way a real document carries its status. **The mark removes the content, it
  does not cover it** — a black rectangle drawn over live text in a PDF is
  not a redaction, because the text is still in the file and still
  selectable. The `.redact` elements are empty and there is nothing
  underneath them; the export is checked by decompressing every stream and
  searching for what should be gone. Redaction widths are set in `em`, so one
  class covers about the same number of characters at 22 pt as at 10 pt
- **Redact by judgement, not by rule.** The standards, the material grade,
  the unit counts and the CPV code stay — they are public, they identify
  nobody, and they are what an evaluator actually scores. What goes is the
  authority, the money, the notice numbers and the signatures. A sheet
  blacked out everywhere proves nothing
- **The sheets carry no maker's mark.** No Arvorealta in the running foot, no
  credit line, nothing that tells an evaluator who set the document. What
  goes out under a client's name is theirs. The foot identifies the document
  and nothing else — reference number, sheet, and the framework reference an
  evaluator matches against their own file.
  **A sheet that goes out under our own name is the exception**, and there is
  one kind: a document review, which is a report *about* somebody else's
  document rather than a document submitted as theirs. It is read by the
  company whose sheet was scored, and a report with no author is a report
  nobody can reply to, so its last foot carries `Arvorealta.com`.
  The rule above is unchanged for everything an evaluator sees
- Narrative sits in seven columns — 97 mm, about 55 characters. The full
  170 mm measure runs past 85 characters and stops being readable
- **On screen a sheet scales, it never reflows.** A published annex is a
  210 mm page on a phone, so below a viewport that fits one the whole sheet
  is zoomed down to fit, the way a document viewer behaves — the reader sees
  the shape and pinches in to read. Screen only; print never sees it
- **Page budget is the design constraint.** A tender that caps pages discards
  the overflow unread, so air costs content. Measure every block against the
  246 mm before adding to a sheet. **Measure it, do not estimate it**:
  `.sheet-body` is 930 px at a desktop width, so `scrollHeight - clientHeight`
  on it is the overflow in pixels and 3.78 px is one baseline. Both sheets of
  the review below came in 91 mm and 18 mm over on the first pass and read as
  though they fitted
- **`.gap-1`, `.gap-2` and `.measure` do nothing on a `p`, a `.title` or a
  `.heading`, and that is a specificity bug, not a rule.** `.sheet p` sets a
  `margin` shorthand and `max-width:none` at (0,1,1), and `.sheet .title` sets
  `margin:0` at (0,2,0); the tokens are single classes at (0,1,0) and lose.
  Measured: `.gap-2` on the template's own `h1` computes to `0px`, which is
  why the title sits tight under the masthead although this file says it has
  two baselines of air. **The fix is to raise the tokens' specificity, and it
  is not free** — `annex/_template/` and `annex/sample/` both fit at exactly
  zero overflow today, so switching the tokens on adds 12 mm to four sheets
  that have no room for it and all four need re-tuning in the same change.
  Until that is done, anything that is not a `div` carries its air in a
  wrapper `div`, which is what `annex/_enviropac-review/` does

### The document review — what the free step delivers

`annex/_enviropac-review/` and `annex/_enviropac-review-nb/` are the first
one: the free tier's deliverable, built as two A4 sheets on the technical
system. It scores a supplier's own published product datasheet against the
requirement specification of a live tender. Sheet 1 is the map — what the
document can and cannot answer, and the count. Sheet 2 is four findings, each
with the requirement quoted beside a crop of their page and one line saying
what the gap is.

**It is a report with cutouts, and the two alternatives were both rejected.**
Marks drawn on their own PDF would mean our typography never appears, which
is the entire thing being sold. A corrected version of their sheet is the
€600 tier given away. A separate document that quotes theirs is the only
form where the work is visible and the paid rung is still intact.

**There is no numeric score anywhere on it.** The count — nine answered,
seven partial, eighteen absent, of thirty-four — is a count of what is in the
document, which is checkable. A score is an evaluator's judgement on a live
procurement, and inventing one is the claim this file says to flag before
making. The sheet says so in its own standfirst: *the buyer scores.*

**Two documents, one in each language, and never one document in two.** The
first build set the prose in English with the Norwegian `krav` quoted inside
it, on the offer page's own rule that a foreign string is quoted rather than
left loose. The owner's correction is that the rule solves a different
problem: a page that has to serve three readers at one URL mixes languages
because it cannot do anything else, and a document that is sent to one
company can simply be the right language all the way through. A review that
is half English on a Norwegian evaluator's desk is useless at both ends. So
the edition is the unit: `-nb` is the same document, not a translation
appended to it, and **a change to one belongs in the other in the same
commit.** The quotations stay Norwegian in both, because a quotation is the
one thing that must not be translated.

**The Norwegian edition's vocabulary is the buyer's own, and that was
measured rather than hoped.** Every substantive word in the Norwegian sheets
was checked against a corpus of the competition document, Bilag 1 and
Bilag 2: **83 of 107 distinct terms five characters or longer appear in the
buyer's own files.** That is what reading the procurement buys, and it is why
the caveat this file carried — that the Nordic text is not a native
speaker's — is narrower here than on the offer page. A quoted term cannot be
the wrong term.

**What is left is idiom, not vocabulary, and it is about ten sentences.** The
twenty-four unattested words are proper nouns, plain Norwegian, and three
compounds written here rather than found. One of those, `hjulmotsigelsen`,
was a literal translation of an English metaphor and is gone; the line now
uses the buyer's own `kravet til hjuldiameter er oppfylt`. The residue is the
connective prose between the quotations, and **a native speaker reading ten
sentences is a far smaller favour to ask than reading a document.** Re-run
the check after any rewrite — it is a corpus and a regex, not an afternoon.

**The approach email goes in English even though the document is Norwegian**,
and the reasoning is the inverse of the document's. An email is pure
connective prose with no quotations to lean on, and it is the first thing a
stranger reads: Norwegian that is slightly off register reads as machine
translation, which reads as spam. The document quotes the tender and has to
be Norwegian. `_research/enviropac/approach.md` holds both drafts, the named
contact and the deadlines.

**The email contextualises the document, it never summarises it.** The first
draft carried the two missing standards and the PCR wording in the body, and
the owner cut them: a summary that good leaves the attachment nothing to
deliver, and a reader who already has the answer has no reason to look at the
evidence. What the email says is what the document is, what is on each page
and what it costs — about 130 words against 250. **The count is the one
figure that crosses**, because 9 of 34 is a question rather than an answer
and it cannot be acted on without opening the file. The deadline crosses too,
since it changes whether the file is opened today or next week, and it is not
a finding. Everything else stays in the PDF, which is the thing being sold.

**Figures are numerals in the email and words in the document.** `9 of the
34` stops the eye where `nine of the thirty-four` slides past, and this
reader scans rather than reads — the same reason the sheets set every fact as
a field. Sheet 1's statement block keeps `Nine of thirty-four` because that
is display type carrying a sentence, which is read. Same figure, two jobs,
two treatments. **The attachment also gets its own line**, so a reader
skimming on a phone sees it without parsing a sentence.

**The close offers a conversation about the improved version and its price,
never an easier future.** The owner first proposed ending on *how easy
bidding can be with a clean document standard*, and the trade was argued
rather than taken. The two pages the reader has just finished are specific
and checkable, so an unevidenced promise about ease breaks the register the
document established, and a sales manager for public tenders already knows
bidding is not easy — `gradient-copy` carries the same rule as **never invent
proof**.

**The owner's final wording is better than the draft that answered it**, and
the correction is worth keeping because it is the kind a session will make
again. The draft read *I will show you what the fixed version looks like*,
which promises a built thing: a reply would have obliged the corrected
datasheet before any money moved. The line that shipped — `we can talk about
a full improvement version for your document, and what it costs` — keeps the
outcome and the price and commits only to a conversation, which is all a
first reply should be. **A free tier's close offers the next conversation,
not the next deliverable.** The price stays in either way, because most cold
approaches hide it and saying it is what disarms.

**`Have a nice day.` is the owner's sign-off and stays as written.** It is a
voice choice rather than a rule, and `gradient-copy`'s own line is that a
writer's voice is protected rather than sanded down to whatever reads as
standard.

**The exported file is named in plain words, never by its reference number.**
`document-review-NOR.pdf` and `document-review-ENG.pdf`. DR-001 went out as
`DR-001-NO.pdf` and the owner's objection is the right one: **this is an
attachment from a stranger**, and a filename that reads as a code is a
filename a cautious reader does not open. The reference number lives inside
the document — in the masthead and in both feet — which is where it is useful
and where it cannot look like malware. Add the recipient's name to the
filename only if a reason appears; it has not yet.

**The sheet names the publisher of every document it scores, as a legal
entity where the document states one.** DR-002 carries `Fritz Schäfer GmbH`
and `Craemer GmbH`, each taken from the document's own cover or imprint, in a
source block of three `col-4` footnotes under the fields row. Three reasons,
and the third is the one that was not obvious. It is what a technical annex
does. It puts the findings where they belong, which is on the manufacturers'
documents rather than on the distributor reading the sheet. And **it is the
cheapest signal that a person read the file** — a colophon is at the back, in
small type, and naming it is the kind of thing a generated summary does not
do.

**Name only what the document states.** The Norwegian Craemer four-pager
carries no imprint at all, so it is cited as `Craemer` and not as
`Craemer GmbH`; the German brochure carries the full entity and is cited with
it. A legal entity inferred from a brand name is invented proof.

**A review that makes a claim about a live website carries a date.** Sheet
1's masthead reads `Document review · 6 October 2026`, because finding 01
says the older datasheet is still served and that is a fact about somebody
else's server on a particular day. Both files were re-checked at HTTP 200 the
morning it was sent. An undated claim of that shape goes stale silently,
which is the worst way for a claim to fail.

**Date somebody else's document from `pdfinfo`, never from its URL.** The
first build dated both sheets by their upload folder — the MGB one 2020 and
the Citybac one 2025 — and **both were wrong by years.** The MGB PDF was
created 25 June 2015 and the whole Citybac family on two days in August 2022;
`/2025/02/` is a re-upload of files that already existed. The gap the review
describes is seven years, not five, which makes the finding stronger, but it
was stated wrongly first and the reader is the one company that can check it
in two clicks. The field is labelled `File dated` rather than `Published`,
because what the file says about itself is checkable and when it went online
is not. **The error surfaced only because the owner sent the source PDF back
and asked whether it was the one reviewed** — the answer was yes, by
sha256 — so verifying identity caught a mistake that verifying content had
not. Check the metadata of anything being scored.

**Check the supplier's whole published set before scoring one sheet of it.**
The first build scored a two-page datasheet dated 2020 and opened on the
finding that only one container size of six was documented. **Both halves of
that were wrong.** EnviroPac publish a current eight-page sheet for every
size the framework buys, under a different product name, at a different path,
and the older file is still served beside it. The count went from eight of
thirty-four to nine, the findings changed completely, and the one thing that
survived was the shape of the document. `_research/enviropac/datasheets.md`
holds the full map and the method. **A review built on a superseded document
is worse than no review, because it is wrong in a way the reader can see at a
glance and we cannot.**

**What it cost to find was a loop over URLs, not an afternoon.** The product
pages each link their own current sheet, which is the sure route; probing the
upload folders for a size list is the fast one. Do one of them before scoring
anything.

**The scope is stated on the page, not assumed.** Of the sixty requirements
in Bilag 2, twenty-six ask for a delivery plan, an option price or a
complaints procedure, and no datasheet answers those; the thirty-four that
remain are what a datasheet is the natural home for. The closing footnote
names all six sizes and says the absences hold across the family, which is
only sayable because the family was checked.

**Four classes were added to `annex.css` for it**, and all four are structure
rather than taste:

- `.fields.of-3`, which is the row of three counts
- `.plate-doc`, a crop of somebody else's page quoted as evidence. It sits
  in a hairline frame on the sheet's own stock, holds its own proportions
  with `contain` rather than being cropped again with `cover`, and takes its
  natural height so a figure hangs from the top of its cell. It must not
  read as our photograph, because it is not one
- `.quote`, a sentence quoted verbatim in the language it was written in.
  Mono, 9 pt, sentence case — mono because that is what says the words are
  somebody else's, sentence case and 9 pt because it is read rather than
  found, which is what keeps it clear of the one label size. It carries no
  bottom margin: the line under a quotation is what the quoted document does
  about the thing quoted, so it belongs to it, exactly as a label belongs to
  its value
- `--annex-of`, the running foot's joining word. It defaults to `" of "`, so
  every existing annex is unchanged, and the Norwegian edition sets
  `" av "` beside `--annex-total`. The foot is the one piece of chrome that
  has to speak the sheet's own language

**The crops are generated, not screenshotted by hand.** `pdftoppm -r 200`
renders the source PDF and the boxes are cut with Pillow, so re-cutting them
after a source change is a script run rather than an afternoon. Finding 01's
plate is a composite of two covers scaled to one height, which is how a
figure says *these are two documents* without a caption.

**Sheet 2's foot carries the maker's mark and says what the document is:**
`Arvorealta.com · Tier zero, free review`. The mark is the domain rather than
the bare name, at the owner's instruction, so the one line that says who wrote
the document is also the one line that says where to find them. The context is there on purpose — the
signature appears on this kind of sheet and on no other, and naming the tier
is what makes that legible rather than inconsistent. Sheet 1's foot stays
document identification. See the carve-out in the annex spec above.

**The close is the hero again, on ink.** Same eyebrow, headline, standfirst,
qualifier, call to action and both notes, word for word. Every class the hero
owns therefore needs an `.inv` counterpart, and the ones that were missing
are the reason `.sub` sat at 2.35:1 there for a while.

**`.doc` is the one photograph on the page and it is of a document** — the
redacted sample, at full measure, because a document is judged at the size it
is read at. Its caption runs two lines: what the thing is, in ink, then its
status in `--ink-soft`, quieter because it qualifies the first line rather
than adding to it. Regenerate the image from `annex/sample/` if the sheets
change.

## Rules that matter

**One content column, and it is the site's only width.** 82rem as the outer
box, with 20px of gutter inside it below 640 and 32px from 640 up, so the
measure is 1248px at 1440 and the text starts at 96. **`/video/` is the only
page that still writes it as `mx-auto w-full max-w-[82rem] px-5 sm:px-8`**,
which is where the figure comes from; `index.html` carries that string in a
comment and nothing else. The rule it protects is unchanged — **the top bar
is inside the column too**, which is why a wordmark sits on the same left
edge as the headline under it.

The two pages that are now `/` and `/brand/` wrote their own figures while
they were sandboxes and drifted: `max(20px,2vw)` on one and `max(18px,2vw)`
with no max-width at all on the other, so above 1312px the brand page's
headline ran to the screen edge while its own gallery did not.

Both declare the standard as tokens now, `--col`, `--gut` and `--pad`, and
nothing writes a width figure of its own. **So the column is stated three
ways across three files and nothing enforces it**, which is the same trade
the type scale carries and the same place to look first when the pages stop
lining up. **`--pad` is the same column
expressed as padding**, for a section that bleeds full width and only wants
its content inset:
`max(var(--gut), calc((100% - var(--col)) / 2 + var(--gut)))`. The
`+ var(--gut)` is the part that is easy to leave out and wrong without:
82rem is the outer box, so a section that centres 82rem of *content* is 64px
wider than every other page and the drift comes back one level down.
Verified on both pages at 320, 390, 640, 1024, 1440, 1920 and 2560: wordmark
and headline on the same pixel at every one.

**Media bleeds and content does not.** A photographic hero, a WebGL stage and
a video bed still run the full viewport; everything a reader reads sits in
the column.

**Hand-break headlines** with `<br>`. Never let display type wrap on its own —
every line ending is a decision.

**A break class needs a counterpart, or the rule only holds at one end.** A
single conditional break hides at the widths it does not serve and leaves
those widths wrapping on their own, which is the thing the rule above
forbids. `.brs` is the wide break and `.brp` is the narrow one, each hidden
where the other shows, so the line endings are chosen at both ends and by
nobody's algorithm in between. **Check which way round the page has them.**
`system.css` shows `.brs` below 33rem and the offer page shows it above
46rem, so the same class name means the opposite thing in two places. That
inversion has already cost one session an afternoon.

**Every label carries the same weight.** The label face is set at 600
wherever it appears at eyebrow size — eyebrows, section tags, card steps, the
vocabulary chips, the comparison headings, the nav, the footer headings and
the form's own labels. A label found at one weight and read at another is two
systems. The wordmark is the exception: it is the mark itself, not a label,
and it keeps 400.

**The three rules below govern `system.css` and the pages that load it**,
which is `reference/`, the decks, the annexes and `/proposta-motorhome/`.
`/` and `/brand/` carry their own six-token scale, their own hero and no
`--gap` at all, so a session editing those two should read this as the
reasoning rather than as the mechanism.

**Three type sizes.** Display 96, body 24, label 17 — that is the whole scale.
An intermediate Playfair was tried and retired: giving the headline a wider
column solved what the extra size was covering for. If a fourth seems
necessary, widen the column before you add a level.

**On the web those three are the anchors of a fluid scale, not fixed pixels.**
`system.css` sets display as `clamp(2.6rem, 1.1rem + 6.4vw, 6.5rem)`, which
is a curve through 96 rather than a value at it. A **scoped** clamp on one
headline is therefore a re-drawing of the curve and not a fourth size,
**provided it still lands on 96 at the desktop width the page is designed
for.** The hero takes one: at nine words its first line measured 1175px
against a 696px column at tablet width and broke four ways, taking 433px of a
900px screen on its own. Widening the column was tried first, as the rule
above requires, and the column was already full. The re-drawn clamp lands on
96px at 1440. **Scope it to the block that needs it and leave the page's
scale alone.**

**The hero closes above the fold.** Eyebrow, headline, standfirst, action, and
the action is the last thing in it. Anything else that is true — the audience
gate, the terms of the free step, the vocabulary — belongs in the strip
directly under the band, where it loses nothing. Six objects in a hero is a
list, and a list is read after the decision rather than before it. Measure
this rather than judging it: the band ran 1284px at 1440 × 900 and put the
action 400px below the fold while looking, in a screenshot, entirely fine.

**A full-bleed band zeroes `--gap`.** Every section carries the page's own
section padding, 128px a side at 1280. A band whose air comes from an image's
edges and from the block inside it does not want another 256px, and that
padding is exactly what pushed the hero's action off the screen.

**A repeated label is a system when it is numbered and a tic when it is not.**
The nine section tags read `01` through `09` in order, so a reader can follow
them and they are one device used nine times. An unnumbered eyebrow above a
headline is an independent decision each time, and those multiply until every
fold opens the same way. **The offer page runs five**, one per fold, and the
sixth section — the gate strip under the hero — carries none, which is what
keeps it a strip rather than a fold. **Keep the numbered spine unbroken and
keep the unnumbered ones under about one per three folds.**

**The second rung of that spine is not a constant.** It reads `Open now`
while the tender is open and `Closed` once it shuts, because the clock
derives both from the same two timestamps. A spine that names where a reader
is has to be allowed to say the place is shut.

**The site has no dark MODE, and that is the rule. It is no longer light
only, and that was the owner's decision.** `/brand/` is a dark page: five
folds on ink and a close on full paper, chrome included. It was promoted
out of the sandbox knowing it crossed the rule as the rule was written, and
the rule is rewritten here rather than quietly broken.

**What the rule forbids is one page rendering two ways. It does not forbid
two pages on two grounds.** A preference-toggled second identity is what
the argument cannot survive — the firm's whole case is what a document
looks like when it is printed and scored, at A4, at 1920 × 1080 and on a
paper ground on screen, and a page that reverses itself because of a
setting is a second identity for that firm. A page that is dark for every
reader is a choice the firm made once, which is the same kind of thing as
an ink statement fold. **Do not add a mode as a courtesy.**

Checked on all three live pages at 1440: under `prefers-color-scheme: dark`
every one of them renders the identical computed `background-color` and
`color` as under light. Since 6 November all three are dark pages with
paper folds, not modes: one rendering for every reader.

The offer page carried a real mode for a while, as a toggle in the nav, and
it is gone. Two things killed it. The page is three greens — paper ground,
ink statement fold, ink-2 dark ground — so in dark mode the statement fold,
whose entire job is to be the one inverted moment on the page, had nothing
left to invert against and the page flattened to three shades of the same
colour. And it cost a `dark:` variant on every colour utility, a pre-paint
script, a listener and a stored preference, for a second identity this file
says not to have. **That reasoning is why `/brand/` being dark is not the
same thing**: it has no second state to flatten into.

**Snap to the baseline**, including captions and table rows. Display excepted, above.

**No inline colour or font values.** Everything reads from tokens, so a theme
swap is total.

## The offer page's folds

Six sections, in order: the photographic hero, a two-item strip, the open
tender, the award's weights on ink, the pricing ladder, and the close. That
shape survived the rebuild; most of the mechanics under it did not.

**Read this whole run as the page BEFORE the promotion.** It was React, htm,
Motion and compiled Tailwind, and the offer page is a single hand-written
file now. Three kinds of thing are mixed together below and they age
differently:

- **Still governing.** Every contrast figure and every photograph
  measurement, the ladder's prices and deliverables, the credit mechanic,
  the dialog's own mechanics — `showModal`, `visualViewport`, the 10 MB cap,
  `Accept: application/json` with the `Content-Type` unset, focus moved by
  hand — which the new page ports whole and unchanged
- **General findings, worth keeping whatever the page is built in.** The
  observer trap, the curtain, `fr` tracks taking a min-content floor, Motion
  writing inline `opacity` over a class, the autoplay gesture retry, measuring
  the image rather than the layout
- **History.** Everything about React, htm and Tailwind: `<br />` inside
  `html\`...\``, a prop name matching what a component destructures,
  backticks in a markup-template comment, React not writing `muted`,
  Tailwind's preflight on `cursor`. **No page on the site loads a runtime or
  a utility compiler any more**, so none of it can bite today. It is kept
  because the repo has vendored a runtime twice and may again.

### Type, and the one failure the serif solved sideways

The page sets **EB Garamond** for display type — headlines and prices only —
with **Geist** for body and UI and **Geist Mono** for every label and figure.
Self-hosted at `assets/fonts/ebgaramond*.woff2`, OFL, 44 KB latin and 114 KB
latin-ext, so the no-third-party-request rule still holds. **The italic
arrived on 3 November**, at 42 KB and 91 KB, from the fontsource-variable
build. Until then every italic EB Garamond on the site was the upright
slanted by the browser.

It is not a decorative reach. The page set everything in one sans at four
sizes for a while, which is why it read as a software landing page rather
than as a firm whose product is documents. `ui-ux-pro-max` returns EB
Garamond for "law firms, legal services, contracts, formal documents,
government", which is this reader exactly.

**It also fixed the hero's one contrast failure, by accident.** The serif
sets larger than the sans it replaced, which moved the hero's whole stack 9px
up — an eyebrow at 260 became one at 251. **Measured there the eyebrow reads
5.36:1 against 3.49 before**, because the strip under it at that height is
darker. The headline reads 8.04 and the standfirst 10.20. The photograph
section above says the eyebrow clears nowhere and that the only two honest
fixes are to drop the line or move it out of the band; this was the second
one, reached by changing the type rather than by moving the object, and
**nine pixels was the whole difference.** It is one photograph at one width.
Re-measure before trusting it anywhere else.

### The controls

**A skip link, first in the document.** Measured before it existed: the first
Tab landed on the wordmark and it took eight stops to reach the hero's own
action. It is invisible until focused, which is the whole pattern.

**A focus ring the page owns**, 3px of ink at a 2px offset, inverting to bone
inside `.on-ink` — the hero, the header while it is over the photograph, and
the award fold. Before it, every control fell back to the browser's `1px
auto`, which on the hero drew in a colour nobody chose.

**Write it as longhand, not the `outline` shorthand.** As a shorthand the
width and the style landed and the colour did not: Chrome reported the ring
as `currentColor`, so on the hero it drew bone at 75% rather than the ink
asked for. Both were measured before settling on the longhand.

**`cursor: pointer` on buttons.** Tailwind's preflight sets `cursor: default`
on `button`, so the three language controls were the only clickable things on
the page that did not look clickable. Measured: they reported `default` while
every `<a>` reported `pointer`.

**Targets that clear 24px.** Measured before the fix: the three nav links at
21px tall, the wordmark at 20px and the footer address at 17px, against the
24px WCAG 2.2 asks for. They are padded with negative margins so nothing
moves.

### The award fold

**One horizontal bar at full measure, and it is a measured one.** Three
segments, 30 climate and environment, 35 quality, 35 price, with 2px of the
page's own ink ground between them. It is a part-to-whole bar and **not a
progress meter**: there is no track behind it to fill against, the three
segments are the whole and they sum to 100.

It was a hundred-cell waffle for a day. A waffle can be counted, which a bar
cannot, and that was its whole advantage — but a hundred cells is a texture,
and a texture reads as decoration before it reads as a score. The bar came
back with four things the first bar did not have.

**One, the 65 is drawn rather than inferred.** A dimension line spans the
first two segments — end ticks, a hairline broken for the figure, `65` at
display size with `/ 100` in mono beside it. A dimension line, not a bracket:
a bracket groups, a dimension line states a measurement, which is the
language a firm whose product is technical documents already speaks. It is a
figure and not a phrase, so it needs no translating and all three languages
carry the same mark. The first attempt set it as a 10px bordered box with an
11px label and read on screen as a stray rule.

**Two, the figures sit inside the segments**, so there is no legend to hop
to. Measured on ink the three fills read **9.85:1, 6.12:1 and 3.88:1**, all
clear of the 3:1 a graphic mark needs, and ink type on those same fills reads
the same three figures. The numerals are display size, where the floor is 3:1
rather than 4.5:1. **The names stay outside on the ink ground** at 8.19:1 and
5.50:1, because words are small text and small text does not go on the
geometry.

**Three, the fills separate properly.** The first bar had to sit the two
non-price fills almost on top of each other so the 65 would read as one mass,
which left them nearly indistinguishable. The dimension line does the
grouping now, so the three descend in clear steps and still group. That was
the waffle's one real gain and it is kept without its cost.

**Four, the motion is a single sweep, and it is a curtain rather than three
fills.** Three segments each growing from their own left edge animate as
three events; one block of the page's own ink ground sliding right off the
whole bar is one event at one constant speed, and the segment geometry is
never distorted while it runs. It also sidesteps the trap this file records
twice — an element that starts outside its own box is never seen by the
observer watching it — because the curtain starts covering the bar and is
therefore always in view. Each name fades in as the sweep passes its segment,
and the dimension line draws last. The wrapper clips, since the curtain
travels a full bar width to the right and an unclipped one would take the
page with it.

**The corner is 16px and it is the open-tender card's.** The bar went pill,
then square, then here. The pill was a dashboard control. The square was the
only hard corner on a page whose every other surface — the open-tender card,
the dialog, the price cards — is a 16px card, which made it read as
unfinished rather than as precise. **One radius across the page is a system;
three are three decisions.** The radius lives on the bar's wrapper rather
than on the segments, so the bar is one rounded surface with 2px of ink cut
through it, not three rounded tiles.

**The sourcing note sits under the bar, on the same left edge as the headline
and the first segment.** It spent a version opposite the headline as a
spread, which was a fix for a different problem — the fold then ran 745px
with a 100px band of chart in the middle and an empty right half above it —
and the spread made the note read as a standfirst. It is not one. It says
where the three figures come from, so it belongs under the three figures,
where a caption goes. Measured at 1440: note and headline both at x=96.

**The dimension line, the bar and the names are three rows of one grid**, so
the 65 boundary lands in the same place in all three to the pixel, and the
track widths come from the data. Every track is `minmax(0, Nfr)` and not
`Nfr`: **an `fr` track takes its min-content width as a floor**, so at 375
the longest name pushed its own column 13px wider than the segment above it
and the three rows stopped lining up. The names take the segment's own
padding from `sm` up so each sits under the figure it names; on a phone they
run near flush instead, because 28px of matching inset left 59px of measure
and broke "Climate and environment" over three lines.

**Accessibility.** The bar is `aria-hidden` and a sentence carries the same
content, because a chart is not reading matter. Identity is never colour
alone: every segment holds its own figure and sits over its own name. The
isolation dims the other two by mouse and by keyboard focus alike.

**The hover dim can be a plain class on the segment, and on the name it
cannot.** Nothing in the bar itself is animated by Motion, so a class holds
there. The names are, and **Motion writes `opacity` inline while it animates,
which beats any Tailwind opacity class on the same node** — the first version
of that row was measured doing nothing at all, three names at opacity 1 with
a segment hovered. The outer div owns the dim and the interaction, the inner
motion div owns the arrival, and the two multiply. The waffle learned the
same lesson at a hundred cells.

The waffle's other trap is the general case and worth keeping: **an element
that hides itself cannot be the thing you observe.** Given its own
`whileInView` each cell waited to be seen, and the grid was taller than a
phone, so landing mid-section left the bottom rows permanently at zero. Same
shape as the first bar's fill, and the reason the curtain is built the way it
is.

`ui-ux-pro-max`'s chart data offers three forms for a part-to-whole of five
categories or fewer and ruled two out for this page: a **pie**, whose own
"when NOT to use" lists an accessibility-first context and a reader who needs
precise values, and a **radar**, which compares entities across attributes.
The **waffle** was the third and it lost on the fold. The nearest thing in
the 21st.dev catalogue is a Partition Bar, which is what this is, and taking
it would have meant `npx shadcn add` and a build step on a page that vendors
everything.

### The ladder fold

**Three tiers as cards, the middle one wider and lifted.** Each carries its
deliverables as a list under the price, which is the thing a reader comparing
three tiers actually scans for. The fold stood as four hairline-separated
rungs for a while, each tier compressed to a sentence, and **one deliverable
went missing in that compression** — "The index. Every project, by client and
year, ready at the next bid." It is back.

**The objection to cards is about equal columns**, which say "pick one of
these four" and are the opposite of a ladder. These are not equal: the middle
runs `1.25fr` against `1fr`, lifts 16px out of the row and carries the only
solid border. Measured at 1440: 369 / 462 / 369, equal heights at 621, the
middle starting 16px higher. The shape carries the argument before a word is
read, which is what the rule was protecting.

**All three cards take the open-tender card exactly** — `rounded-2xl`, a
hairline at `ink/15`, `paper-3`. So the recommended rung is argued by the
wider column, the lift and the solid ink border rather than by being the only
card with a ground.

**Three tiers, not four.** The free step was never in this ladder. A line
under the row carries it with the page's one action beside it, so a reader
who came straight to the price fold still has somewhere to go. The comparison
that closes the fold is the 15,000 kr a Swedish bid consultancy publishes for
one draft of one bid.

**It is a grid and it never scrolls sideways.** One column on a phone, three
from `lg`. It was a snap scroller for a day and that was the wrong call: a
carousel asks a reader to discover there is more and then work for it, and a
price list is the one place where every option has to be visible at once —
the credit mechanic only makes sense when €600, €2,400 and €8,000 can be seen
together. **Horizontal scrolling is not a layout for anything the reader has
to compare.**

**If a snap scroller ever comes back, `scroll-padding` has to match its
padding.** The row carried `px-5 sm:px-8` and a negative margin to bleed to
the screen edge. Without `scroll-pl-5 sm:scroll-pl-8` beside it, `snap-start`
aligned the first card to the padding edge, the browser scrolled the gutter
away on load, and the row opened 32px to the left of the headline above it.
Every width was mechanically fine and it still looked broken. The scroller is
gone, the trap is not.

**Every figure and every deliverable comes off `reference/index.html`**, which
is where the original ladder copy lives. Do not round a price and do not
invent a deliverable. If a tier's scope changes, change it there and here
together.

**Prices are set in the sans and the serif, never the mono.** Geist Mono
gives the comma a full advance, so `€2,400` draws as `€2 , 400`. The page's
other large figures carry no separators and stay mono. **One exception
since 15 December, at the owner's word**: `/brand/`'s two smaller fees,
set as the hero's strip at 11px with tracking; see *The price card,
quieter*.

A fold showing the free template's own five scored blocks stood here for a
day. It was accurate and nobody could tell what it was for from its heading,
which is the signal that a fold is explaining rather than selling. The offer
took its place.

### The call to action, and the intake

**The call to action opens a form, and it delivers to Basin.** The reader is
asked for an email address and the page itself, which is the thing a
prewritten mail could never guarantee: a mail that arrives with nothing
attached is a round trip before the work can start. The site is static on
GitHub Pages and has no server of its own, so `INTAKE` in `index.html` posts
to a Basin form endpoint instead.

**The prewritten mail is still there, in the dialog's footer**, as the path
that always works. The reasoning for it holds and is worth keeping: an empty
compose window asks the reader to write the thing we are asking them for,
which is where most of them stop. Subject and body are filled in the reader's
own language. `encodeURIComponent`, not `escape`: the body carries newlines,
and two of the three languages carry non-ASCII.

**The endpoint is not a secret and is not treated as one.** A form action
lives in the page's own HTML, so anybody reading source has it, and hiding it
at local scope the way an API key is hidden would be theatre. What stands in
for secrecy is Basin's own spam protection, switched on at their end. This
file said otherwise for a turn and that was wrong.

**Basin's free tier is 50 submissions a month, one form, 100MB of storage and
30 day retention, and storage is the binding limit rather than the count.**
100MB against the dialog's own 10MB cap is ten worst cases, where a one page
PDF is well under one. Virus scanning is Pro only, so on the free tier files
arrive from strangers unscanned — which matters, because what arrives is
tender documents from people nobody has met. Anything worth keeping comes off
Basin inside thirty days. **The form is now on a public, indexed page rather
than an unlisted sandbox, so the 50 is exposed to whatever finds it. If the
quota starts emptying without real submissions behind it, that is the cause.**

**`Accept: application/json` is not optional.** Without it Basin answers a
form post with a 302 to its own thank-you page; through `fetch` that redirect
is followed silently and `ok` reads true off Basin's HTML, so the dialog
could not tell a delivered file from a rejected one. **The `Content-Type` is
deliberately not set**: `FormData` writes its own with the multipart
boundary, and naming it by hand drops the boundary and the upload arrives
empty.

Verified against the live endpoint, not assumed. A real multipart POST
returns `200` with `{"success":true}` and `access-control-allow-origin: *`,
so the browser call is not blocked. The browser path itself is verified by
intercepting the request and replaying that response, because **the sandbox
Chromium does not trust this environment's proxy CA** and cannot reach
`usebasin.com` at all — `ERR_CERT_AUTHORITY_INVALID`, the same shape of
sandbox limit as the missing H.264.

The `INTAKE` null branch is kept on purpose. If the endpoint is ever unset
the dialog says nothing was sent rather than faking a success, which is
better than silently swallowing a file.

**The cap is 10 MB and it is checked before any request**, along with the
extension: `pdf, doc, docx, odt, rtf, png, jpg, jpeg, webp`. A reader who
finds out from a server that their file was too large has already waited for
the upload.

**A native `<dialog>`, not a div.** `showModal()` gives the focus trap, the
inert background, Escape to close, `::backdrop` and focus returning to the
control that opened it, and all five are things a hand-rolled modal gets
wrong. One dialog is mounted at the root and the opener travels down as
context: four copies would be four copies of the reader's half-filled form,
and whichever one they opened second would be empty.

**Focus is moved by hand, and that is the video bug again.** Written as
lowercase `autofocus` in the template, React did not put the attribute on the
element at all — measured — so `showModal` fell back to the first focusable
thing in the dialog, which is the close button. It is set on the node through
a ref now, exactly as `muted` had to be. **Check the live property, never the
JSX.**

**The software keyboard is driven by `visualViewport` and nothing else.**
Reported on an iPad in landscape: the keyboard pushed the dialog off the top
of the screen with nothing to scroll back to. **The first fix was wrong and
is worth recording as wrong**, because it looks right: the dialog was capped
at `100svh` and the viewport meta took `interactive-widget=resizes-content`.
Neither reaches iOS. `interactive-widget` is Chromium only, and **on iOS
Safari `svh` and `dvh` do not shrink for the keyboard at all** — the layout
viewport keeps its full height and the keyboard simply covers it.
`window.visualViewport` is the one API that reports what is actually visible.

**`offsetTop` matters as much as `height`.** iOS scrolls the visual viewport
inside the layout viewport, and a `position: fixed` dialog does not move with
it, which is exactly how it ended up off screen. The dialog's `top`,
`max-height` and `margin-top` are all written from `visualViewport` on its
`resize` and `scroll` events, centred while there is room and pinned to the
top once there is not. `interactive-widget` is kept because it genuinely
helps Chromium; it is simply not the iOS fix.

**The file input is hidden and a real button clicks it.** A file input styled
`sr-only` is still focusable, so the focus ring lands on something nobody can
see; a button that forwards the click puts the ring where the reader is
looking.

### The rest of the page

**The page has no section numbering and five eyebrows, one per fold, and they
are a spine rather than a tic.** Read down the page they go
`Industrial manufacturer bids` · `Open now` · `How it is scored` ·
`What it costs` · `Where to start`, which is a reader's own route through the
argument. **It used to match three nav links and there are none**: `nav` is
a dead key in `STR`, rendered by nothing, and the wayfinding is the
five-row rail instead — the same five, in the same order. That is more than
the one-per-three the taste skill allows, and it is the owner's call: an
eyebrow that names where you are is wayfinding, and an eyebrow that
decorates a headline is the thing the rule is actually against. **If a
seventh section arrives, it joins the spine or it gets none**, which is what
the gate strip already does by carrying no eyebrow at all.

**A proof fold was tried and removed.** The pattern this page is built on
puts proof second and this page has none — no logos, no case studies, no
quotes — so the sandbox carried three published documents under the hero,
headed "Read the work before you trust it." The reasoning still stands and is
worth keeping: with no tender client to name, the work itself was the only
honest proof available, and **a logo wall would have been faster and would
have been a lie.** What it could not answer is whether proof belongs above
the offer at all on a page whose first step is free. If it comes back it
joins the spine or it gets no eyebrow.

Tracked capitals name a section and nothing else — a label that names a value
beside it is mono at 12px in sentence case, because it is found rather than
read and it should not look like a section opening. On the ink fold the
eyebrow takes `bone/75` at 6.76:1; the mark is 2.03:1 there and barred.

**The hero carries a video over the photograph, and the photograph is the
floor.** `assets/video/hero-1-720.mp4`, 1280 × 720, ten seconds, 3.1 MB,
versioned in its name like everything else. It is mounted over the `<picture>`
rather than in place of it, starts at `opacity: 0`, and fades in on
`canplaythrough` — not `canplay`, which fires with a few frames buffered and
leaves a ten second loop stalling two seconds in. Three paths fall back to the
photograph and all three are tested: `prefers-reduced-motion`, where the
element is never mounted at all because a `<video autoplay>` cannot be stopped
from CSS; `onError`, which drops it; and a blocked autoplay, whose rejected
promise is swallowed.

**The fade is gated on `playing`, not on `canplaythrough`, and that was a
reported bug.** The video did not appear on mobile. `canplaythrough` promises
the whole file can run without stalling, and **iOS throttles preloading hard
enough that it frequently never fires** — so the video was playing behind
`opacity: 0`. `playing` fires when playback has actually started, which is
the literal condition the fade wants. `timeupdate` backs it up for anything
that skips `playing`, and `canplaythrough` is kept as a third path.

**`preload` is back at `metadata`, and the change to `auto` is recorded as a
guess that was not measured.** It went to `auto` in the same commit as the
`playing` gate, on the reasoning that metadata plus a throttled connection is
the state where none of the three events fire. The owner then reported that
the hero had autoplayed on mobile before that session, and the one byte that
had changed in the element itself was this. `preload` does not grant or
withhold permission to autoplay — the block is the autoplay policy, and the
gesture retry below is the actual fix — but a value nobody measured is not
worth keeping over a behaviour the owner watched change. **If it is ever put
back to `auto`, measure first.**

**iOS Low Power Mode blocks autoplay of muted video outright**, and Safari
lets a reader turn auto-play off entirely. In both cases `play()` is rejected
on load and the page cannot override it.

**What the page can do is keep asking, and that is what it does.** The
owner's own report was the first diagnosis: *"the video is paused and rolls
out only after I push the button."* A gesture lifts the restriction for the
whole document, so the first touch anywhere — not only on the video — is
enough.

**`once: true` was the first version of that and it had a hole.** A gesture
that lands before the element exists, or while the restriction is still in
force — Low Power Mode is not lifted by a tap — spends the only attempt there
was and nothing asks again. Reported as a phone that played and a tablet that
did not. The listeners now stay until `ready` flips, which is the frame
playback actually starts, and the effect tears them all down at that point —
so nothing lives for the life of the page, which was the whole point of
`once`. Six events: `pointerdown`, `touchstart`, `touchend`, `click`,
`keydown` and `visibilitychange`, the last because iOS pauses a backgrounded
video and does not always resume it.

**There is no per-size setting for this, and there cannot be.** Asked whether
two viewports need two settings: autoplay permission belongs to the device
and its owner — Low Power Mode, and Safari's own per-site Auto-Play toggle
under the `aA` menu — and **no media query can grant it**, because the policy
is not a function of the layout. A phone and a tablet showing the same page
differently is two devices with two settings, not two widths. The only
difference the page is allowed to make by size is `prefers-reduced-motion`,
which is not a size at all.

If the video is still missing after a touch, the photograph is the right
answer and it is not a bug to chase.

**React does not write `muted`, `autoplay` or `playsinline` for you, and a
video missing any of them does not autoplay anywhere.** Written as plain
lowercase attributes, all three were simply absent from the element —
measured, not assumed. They are camelCase props now AND set on the node
through a ref, with `play()` called there, because React writes `muted` as a
property and skips it often enough to matter. Check the live properties,
never the JSX, when a hero video will not start.

**`index.html` cannot be versioned and that is how a live fix gets reported as
broken.** It is the entry point, it carries `max-age=600`, and a phone or
tablet with the tab open holds it far longer than ten minutes. This has now
cost four round trips. **Before debugging a reported bug, check what the live
page is actually serving** — `curl https://arvorealta.com/ | grep <the new
string>` settles it in one command — and have the owner open a private tab,
which is the only reliable cache bypass on iOS.

**The sandbox Chromium has no H.264**, so playback cannot be verified here at
all: `canPlayType('video/mp4; codecs="avc1.42E01E"')` returns empty and the
hero falls back to the photograph every time. That proved the failure path and
proves nothing about the video. **Check a real browser after deploying.**

**A void element inside `html\`...\`` must be self-closed.** A bare `<br>`
makes htm treat everything after it as that element's children, and React is
handed the props object as a child: *Minified React error #31, object with
keys {class}*. The whole page renders nothing. It is invisible in review
because `<br>` is correct HTML everywhere else on the site, including the
`<noscript>` block three lines above. Bisected to it by rendering each
section alone: every component containing a bare `<br>` threw, every
component without one mounted. The offer page already writes `<br />` and
that is why. The same applies to `<img>`, `<hr>` and `<input>`.

**A prop name has to match what the component destructures, and htm will not
warn you.** `Rise` took `class` at every call site and destructured
`className`, so every tier card in the sandbox shipped with no border, no
ground and no padding, and it read as a layout opinion rather than a bug.

**No backticks in a comment inside a markup template.** An HTML comment
written inside `html\`...\`` is still inside a JavaScript template literal, so
one backtick closes the string and the whole module stops parsing. It
happened twice in the award fold, the second time in the sentence warning
about the first.

## Three languages on the offer page

**The home page carries the same three since 14 December**, with the
same control and the same stored choice, built another way: its English
stays in the markup. See *Three languages, and no clock* in the bid
visuals section.

English, Norwegian Bokmål and Finnish, in one object in `index.html`, with a
three-letter control in the nav. The page is small enough that shipping all
three costs less than a round trip would, so a reader who switches gets the
new language in the same frame.

The first language is the browser's, so a Norwegian or Finnish reader
arriving cold gets their own and everyone else gets English. A choice, once
made, is remembered and outranks the browser from then on. `html lang`
follows, because a screen reader gets its pronunciation from it.

**A foreign string is quoted, never left loose in a sentence.** The first
version kept the tender's title and the annex names in Norwegian inside
English and Finnish prose, on the reasoning that a bidder has to match them
against the documents in front of them. The reasoning is right and the
execution was wrong: `Bilag 2 and Bilag 3 are handed out as finished forms`
reads as a half-finished translation, and it was reported as a bug twice.

The rule now: **every sentence is in one language.** Where a foreign string
has to appear, it is pulled out of the prose and set as a quotation, in mono,
with its own `lang` attribute and a label in the reader's language that says
what it is. The tender's heading is translated, and the official Norwegian
title sits under it after `Named in the competition documents as`. The prose
counts the annexes rather than naming them. The buyer's registered name is
not translated in any language, which is normal for a company name; only the
country moves.

A quotation from another document reads as deliberate. The same words loose
inside an English sentence read as an unfinished job.

**The Nordic text is not a native speaker's.** The procurement vocabulary in
it is the part worth having checked before the page is used in an approach.

## Skills, and which one wins

`.claude/skills/` holds nine of ours, seven vendored from one upstream
bundle and `scroll-craft` from another. `.claude/skills/VENDORED.md` carries the source, the commit, the
licence and what was checked before installing.

Ours: `audit`, `brand-book`, `decision-diagram`, `eu-tender-documents`,
`midjourney`, `plan`, `profile`, `research`, `taste-skill`.

**`decision-diagram` is the process of 18 and 19 December, kept as a
skill at the owner's word**: one dense page rebuilt as a diagram sheet,
measured against the original, and shown as a before and after if asked.
It opens on a goal dial (space, balanced, looks or clarity, with a height
budget), because the first run's goal was space before looks and the next
may not be. It wraps `_prompts/decision-diagram.md`, which stays the
planning half. Its three scripts measure the original's text
(`measure_page.py`), check the rebuilt sheet's height, overlaps, edges,
smallest type and words (`check_sheet.js`), and take names off a page
image by replacing pixels (`anonymise.py`). Tested on the first run's
files: 228.0 mm of source text, 102.3 mm of sheet content inside a
121.07 mm budget line, and a footer blanked identically to the published
image. **It names no maker**; the scripts that do stay in a session's
scratch, or go to `Professional/arvorealta/`.

**`scroll-craft` is vendored too, since 12 December, at the owner's
word**: Nate Herk's skill for premium scroll-driven pages, MIT, pinned in
`VENDORED.md`. **Its workspace is `_scrollcraft/`**, set by
`.scrollcraft.json`, because its default `scrollcraft/` has no underscore
and would publish. It ranks with the vendored seven: this file and
`taste-skill` outrank it. Its interview, fingerprint gate and contact-sheet
harness are worth using. Its kie.ai generation is not, for anything that
would read as a client's delivered work. **It asks its eight questions one
at a time**, a local change at the owner's word, recorded in
`VENDORED.md`. Its first build was `lab/premium/`, off the site since
14 December and written to `_lab/premium/` now, and its fingerprint row
is in `_scrollcraft/FINGERPRINTS.md`.

**`midjourney` is also in the owner's claude.ai account, since
5 December**, so sessions outside this repository have it. He installs
it from a `.skill` file. **The repository copy is the source.** After
editing it, repackage it with skill-creator's `package_skill.py` and
send him the new file; until he saves it, his account keeps the old
copy. Inside this repository both copies may be listed, and they match
until one changes. Its parameter notes were checked on 5 December from
search results, because docs.midjourney.com refuses automated readers;
the entries marked **check** in `references/parameters.md` are the ones
to confirm against his account. Its first worked example is his own
RAFMASTER prompt and what Midjourney made of it.

Vendored from `ui-ux-pro-max-skill`: `banner-design`, `brand`, `design`,
`design-system`, `slides`, `ui-styling`, `ui-ux-pro-max`.

**This file outranks every one of them, and `taste-skill` outranks the
vendored seven.** They are reference material, not a mandate, and several of
them will suggest things this site has decided against:

- `ui-styling` is built on shadcn/ui and Radix. **This page has no build step
  and no runtime dependency it does not vendor itself.** Its script
  `shadcn_add.py` shells out to `npx shadcn add`; read what it is installing
  before running it here, and prefer not to
- Several of them treat **dark mode** as a default to implement. The site
  has no dark mode and the reasoning is above — but note it is a mode that
  is barred, not a dark page: `/brand/` is dark for every reader
- They carry their own palettes, type scales and token architectures. The
  editorial and technical systems above are the brief; a vendored palette is
  something to read, never to apply

Use them for what they are good at, which is breadth — font pairings, chart
forms, platform sizes, stack-specific patterns — and resolve every conflict in
favour of this file.

## How to report back

**Every reply ends with a plain-language synthesis.** A few short sentences,
as if explaining to a five-year-old, saying what was done and what it means.
It goes last, under its own heading, after the detail rather than instead of
it. The detail is still the work; this is the part that can be read in ten
seconds on a phone.

**Reply in the language the owner writes in.** He writes in Portuguese
as often as in English, and the synthesis is headed `Em resumo` then.

## Adding a client theme

1. Copy `assets/themes/arvorealta.css` to `assets/themes/<client>.css`
2. Change **values only** — never add rules to a theme file
3. Load that client's fonts in the page `<head>`
4. Link the client theme instead of `arvorealta.css`, still before `system.css`

Nothing else changes. That is the point: the same structure, delivered in
someone else's brand.

## PDF export

Decks print to PDF from the same source that serves them. In `deck.css`:
`@page { size: 1920px 1080px; margin: 0 }`, each slide `break-after: page`,
and `print-color-adjust: exact` so reversed slides keep their ground.

**Export with the command, not the print dialog.** Chrome's dialog has no
1920 × 1080 paper size and its Paper size dropdown overrides `@page`, so
printing by hand silently gives you Letter. Run this instead:

```sh
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$HOME/Desktop/deck.pdf" \
  "https://arvorealta.com/deck/<slug>/"
```

Verified output: 1440 × 810 pt per page — that is exactly 1920 × 1080 px,
since 1 px = 0.75 pt — with both grounds intact. Backgrounds need no flag;
`print-color-adjust: exact` carries them. If Chrome rejects
`--no-pdf-header-footer`, drop it and add `--headless=old`.

Points, not pixels, is what the page is really measured in. If you ever need
the GUI, macOS can do it: Print → **Print Using System Dialog** → Paper Size →
Manage Custom Sizes → **20 in × 11.25 in**, margins 0. Same page — 1920 ÷ 96
and 1080 ÷ 96.

iPadOS has no custom paper sizes and no Chrome CLI, so it cannot produce a
correct deck export at all. Generate the PDF elsewhere, or present the deck
full-screen from the browser — it is already responsive at any width.

**Annexes are the easy case.** A4 is a standard paper size, so an annex
*can* be exported from the print dialog — Destination "Save as PDF", Paper
size A4, Margins None, scale 100%. The same command works too, and is still
what CI runs:

```sh
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$HOME/Desktop/annex.pdf" \
  "https://arvorealta.com/annex/<slug>/"
```

Verified output: 594.96 × 841.92 pt against a 595.28 × 841.89 pt A4 — Chrome
rounds by about a tenth of a millimetre, which no printer will show. The
export is tagged, carries a document language and keeps the `alt` text, so
it already meets the EN 301 549 floor for a non-web document. It is **not**
PDF/A; if a notice demands that profile, post-process with Ghostscript.

`.github/workflows/deck-pdf.yml` exports every deck and annex on push and
attaches them to the run, asserting 1440 × 810 pt for decks and A4 for
annexes so a wrong page size cannot ship quietly.

## Deploy

Push to `main`. GitHub Actions (`.github/workflows/pages.yml`) builds and
deploys. Nothing to run locally.

**A deploy can fail on GitHub's side with nothing wrong in the repo.**
Twice, on 5 and 8 December, `deploy-pages` failed with `Fetching
artifact metadata failed`, and the live site stayed on the previous
version. On 13 December it failed a third time with `Deployment failed,
try again later.`, which is the same fault in other words, and a fresh
run deployed it. **Check the run after every push, and check the live page for a
string the change added.** A green push is not a deployed page.

- **Do not re-run the failed job.** The re-run uploads a second
  `github-pages` artifact into the same run, and `deploy-pages` then
  refuses with `Multiple artifacts named "github-pages"`.
- **Start a fresh run instead**, which the workflow allows:
  `gh api -X POST repos/atlassahrim/arvorealta/actions/workflows/pages.yml/dispatches -f ref=main`.
  That deployed on 8 December. Never push an empty commit to kick it.
