# Vendored skills

Eight of the skills in this folder are not ours. Seven come from one
upstream bundle and one, `scroll-craft`, from another. Both are committed
whole so a session on this repo has them without a network fetch.

| | |
|---|---|
| Source | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| Plugin | `ui-ux-pro-max` 2.13.0 |
| Commit | `477bcb28c9812b385cb51a4605ddf30d7b2266e2`, 3 October 2026 |
| Licence | MIT |
| Installed | 4 October 2026 |
| Size | 11 MB, most of it the font and icon catalogues |

Vendored: `banner-design`, `brand`, `design`, `design-system`, `slides`,
`ui-styling`, `ui-ux-pro-max`.

Ours, and unrelated to either bundle: `audit`, `brand-book`,
`eu-tender-documents`, `midjourney`, `plan`, `profile`, `research`,
`taste-skill`.

## To update

Clone the repo at a new tag and copy `.claude/skills/*` over the seven names
above. Do not copy the repo's own `src/` or root `scripts/` — those are its
maintenance tooling, not skills, and the root `scripts/refresh-*.py` reach out
to Google Fonts and Phosphor to rebuild catalogues. Nothing under the seven
installed skills makes a network request.

## What was checked before installing

Every script under the seven skills was scanned for outbound requests, for
reads of environment variables, credentials, `~/.ssh` or `~/.netrc`, and for
destructive file operations. There are none. The `subprocess` calls are the
bundle's own tests, its token validators, and `ui-styling/scripts/shadcn_add.py`,
which shells out to `npx shadcn add` — **that one installs npm packages, so
read what it is adding before running it in a repo that has no build step.**

## scroll-craft

| | |
|---|---|
| Source | https://github.com/nateherkai/scroll-craft |
| Plugin | `nateherk-design` 0.3.1, skill `scroll-craft` |
| Commit | `75d81f74e83692add18cd7a8a8e078b8a887a579`, 30 September 2026 |
| Licence | MIT, copied in as `scroll-craft/LICENSE` |
| Installed | 12 December 2026, at the owner's word |
| Size | 440 KB, 25 files |

Found with `npx skills find scroll-craft`: 2.6K installs, the only match
past 300. Only the skill folder was copied, from
`plugins/nateherk-design/skills/scroll-craft/`. The repo's `media/`
(showcase screenshots), its README and its plugin manifests were left out.

**Its workspace is `_scrollcraft/`, behind the underscore**, set by
`.scrollcraft.json` at the repo root. Without that file the skill writes
to `scrollcraft/`, which has no underscore and would publish. `pages.yml`
deletes `.scrollcraft.json` before the upload, beside `.claude`.

**What was checked before installing.** Every script was read for
outbound requests, credential reads and destructive file operations.
- `scripts/kie.mjs` is the only network code. It calls `api.kie.ai` and
  `kieai.redpandaai.co` to generate images and video, and only when
  `KIE_AI_API_KEY` is set. No key is set here, and CLAUDE.md bars
  generated imagery of a client's work in any case.
- `scripts/doctor.mjs` runs `ffmpeg`, Chrome and node to read their
  versions, and calls `kie.mjs probe` only when the key is set.
- `scripts/shoot.mjs` drives Chrome through Playwright and runs `ffmpeg`
  to tile a contact sheet. `serve.mjs` is a local static server; its
  `--lan` flag exposes the root to the local network, so leave it off.
- `engine/scrollcraft.js` fetches only the page's own video files.

**Preflight on install**, `node .claude/skills/scroll-craft/scripts/doctor.mjs`:
node, a full ffmpeg and Chrome are present. `playwright-core` is not
installed (the container's own Playwright is), and `KIE_AI_API_KEY` is
not set, which is intended. Both are optional.

**One local change, 12 December, at the owner's word.** Upstream asks the
eight Step 0 questions in one pass. This copy asks them one at a time and
waits for each answer, offers questions 6 and 7 as choices, and authors
whatever is left if the owner delegates partway through. It is one
paragraph in `SKILL.md`, under *Step 0*.

**To update**: clone the repo at a new commit, read the diff of
`scripts/` and `engine/`, and copy the skill folder over this one. Then
put the one-at-a-time paragraph back, because the copy overwrites it.
