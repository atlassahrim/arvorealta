# Midjourney parameters

**Checked on 5 December 2026, and partly from secondary sources.**
docs.midjourney.com refuses automated readers, so the version notes
below come from Midjourney's own announcements as quoted in search
results, and from third-party guides. Each row is marked:

- **solid**: long-standing, unchanged across versions, safe to use;
- **check**: version-specific or reported only by third parties.
  Use it, but tell the user to check docs.midjourney.com if it errors
  or behaves differently.

When something here turns out wrong, correct this file.

## Versions

- **V8.x is the default.** V8.1 became the default in mid 2026
  (Midjourney's update "V8.1 is now the default model"). Third-party
  write-ups report V8.2 as the default since 24 July 2026, with the same
  parameters as V8.1. **check**
- **V8 improved text rendering when the text is in quotation marks**,
  according to Midjourney's V8 alpha announcement. It is still not
  reliable below headline size. **check**
- **V7 is still selectable** with `--v 7`. Use it when a feature exists
  only there (Omni Reference). **check**
- Niji, the anime and illustration model, is selected with `--niji`
  and a version number. Check which number is current.

## Parameters

| Parameter | Shorthand | Range and default | Status | Notes |
|---|---|---|---|---|
| `--aspect` | `--ar` | `w:h` in whole numbers, default `1:1` | solid | Sets the canvas. `16:9`, `16:10`, `9:16`, `4:5`, `3:2` are the useful UI shapes. |
| `--chaos` | `--c` | `0`–`100`, default `0` | solid | How different the four results are from each other. |
| `--no` | | comma-separated words | solid | A negative prompt. Keep it short; it dilutes when long. |
| `--stylize` | `--s` | `0`–`1000`, default `100` | solid | How strongly Midjourney's own aesthetic is applied. Low for UI. |
| `--raw` | `--style raw` | on or off | solid | Less house style, more literal reading of the prompt. |
| `--seed` | | `0`–`4294967295` | solid | Same seed and prompt give closely related results. Use it to test one change at a time. |
| `--tile` | | on or off | solid | Seamless repeating pattern. |
| `--repeat` | `--r` | a small whole number | solid | Runs the same prompt several times. |
| `--weird` | `--w` | `0`–`3000`, default `0` | solid | Unusual, off-kilter results. Not for UI. |
| `--sref` | | image URL(s) or a style code | solid | Style reference: copies look, palette and texture, not layout. Needs a text prompt with it. |
| `--sw` | | `0`–`1000`, default `100` | solid | Style reference weight. |
| `--sv` | | version number | check | Which style-reference algorithm to use. Leave it at the default unless a result calls for it. |
| `--iw` | | `0`–`3`, default `1` on V7 | check | Weight of an image prompt (an image URL at the start of the prompt) against the text. |
| `--exp` | | `0`–`100`, default `0` | check | Experimental aesthetics. Above about 25–50 it overrides `--stylize` and personalization. Not for UI fidelity. |
| `--draft` | | on or off | check | Faster, rougher images for exploring. Half the cost on V7; reported as the same cost as fast mode on V8.2. |
| `--hd` | | on or off | check | **V8.1 and later**: renders natively at 2048px. `--sd` is the standard 1024px. Reported to cost several times a standard image. Worth it for a final UI image whose text you want legible; not for exploring. |
| `--q` | `--quality` | V7: `1` default, `2`, `4` | check | On V8, `--q 4` is reported to improve coherence at a higher cost. |
| `--oref` | | image URL | check | Omni Reference: puts a specific object or character into the image. **V7 only** by several reports; V8 reportedly has an Edit Model instead. Sources conflict. |
| `--ow` | | `1`–`1000`, default `100` | check | Omni Reference weight. V7. |
| `--cref`, `--cw` | | | check | Character Reference. V6 only; replaced by `--oref` in V7. |
| `--stop` | | `10`–`100` | check | Stops generation early for a softer image. Not supported by every version. |
| `--p` | | profile or moodboard code | check | Personalization. When it is on in settings, every image leans toward the user's taste profile. Switch it off for UI fidelity. |
| `--v` | `--version` | version number | solid | Picks the model. Omit it to use the default. |
| `--niji` | | version number | solid | The anime and illustration model. |

## Prompt syntax

- **Text in images**: put the exact words in "double quotes". **solid**
- **Image prompts**: one or more image URLs at the start of the prompt
  steer layout and content; `--iw` sets how hard. **solid**
- **Permutations**: `{a, b, c}` runs one prompt per option, for example
  `{pale grey, bone, white} page`. **solid**
- **Multi-prompts**: `::` splits a prompt into parts with weights, for
  example `steel::2 glow::1`. **check** on the current version.

## Sources consulted

- Midjourney's parameter list (docs.midjourney.com/docs/parameter-list),
  read through search snippets only.
- Midjourney updates: "V8 alpha" and "V8.1 is now the default model"
  (updates.midjourney.com), through search snippets.
- The Decoder: "Midjourney V8 rolls out with 5x faster generation but
  charges 4x more for its best features".
- Evolink's V8.2 prompt guide (third party) for ranges of `--exp`,
  `--sref` and the V8.2 notes on `--oref` and draft cost.
- Blake Crosley's Midjourney guide (third party) for V7 versus V8
  feature coverage.
