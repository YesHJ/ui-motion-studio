<div align="center">

# UI Motion Studio

**An agent skill for UI motion that explains itself.**

Turn “make this feel smoother” into a concrete interaction contract, implement it in your front end, and export a high-res frame of the result.

[![X: @Ivar_Quist](https://img.shields.io/badge/X-%40Ivar__Quist-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/Ivar_Quist)
[![Live demo](https://img.shields.io/badge/Play-live%20demo-2563eb?style=for-the-badge)](https://yeshj.github.io/ui-motion-studio/)

[Live demo](https://yeshj.github.io/ui-motion-studio/) · [Skill instructions](SKILL.md) · [X: @Ivar_Quist](https://x.com/Ivar_Quist)

</div>

![UI Motion Studio — overview of the 8 motion studies](media/00-overview.png)

## What this is

`ui-motion-studio` is a self-contained Agent Skill that helps an AI agent pick the right motion for a specific UI moment, port it into your existing front end, and prove the result with a high-res still.

It ships with eight original motion studies — liquid glass, spring layout, rolling numbers, drag-to-sort, a toggle with an async save, a text reveal over a drifting background, copy feedback, and a Bézier easing editor. Every study is interactive: drag it, replay it, scrub the timeline, then export the frame you want.

Built by **IvarQuist** — new motion studies land on X first:
**[@Ivar_Quist](https://x.com/Ivar_Quist) · https://x.com/Ivar_Quist**

> The skill instructions (`SKILL.md`) and the studio UI labels are written in Chinese. The HTML, SVG and JavaScript are language-neutral, and the export script has an English CLI.

## The eight motions

| # | Motion | What the user should read from it | Reference |
| --- | --- | --- | --- |
| 01 | Liquid glass | The background bends at the lens rim | Liquid Glass React |
| 02 | Spring layout | Neighbouring cards make room when one panel expands | Motion |
| 03 | Rolling numbers | A count or progress going from A to B, digit by digit, with the unit held in place | NumberFlow |
| 04 | Drag to sort | Where the row will land before you let go | dnd kit |
| 05 | Toggle & save | Whether the option switched, and whether saving finished | Animate UI |
| 06 | Text reveal | The reading order of a headline, and the depth of motion behind it | React Bits |
| 07 | Copy feedback | Progress, then a check mark only after the copy really succeeded | Magic UI |
| 08 | Bézier easing | Where an animation speeds up and where it slows down | Bézier Easing |

“Reference” names the project each pattern is modelled after. All eight scenes here are original HTML/CSS/SVG/JavaScript; no upstream component source is bundled. See [references/integration.md](references/integration.md) for real-world integration notes and license caveats (the Animate UI and React Bits repositories include Commons Clause terms — check before redistributing).

## Try the studio

**Live:** https://yeshj.github.io/ui-motion-studio/

**Offline:** open [`assets/studio.html`](assets/studio.html) in any modern browser. It is one standalone file — no build step, no network requests, no dependencies.

- Pick an effect from the dropdown, then drag directly inside the scene (the lens, a poster, the rows, the easing handles).
- Use **Replay**, scrub the timeline, jump to the **poster frame**, or go **fullscreen**.
- Save and copy progress are **simulated** demo states. Only clicking the copy button writes to your clipboard — it copies `https://x.com/Ivar_Quist`.
- Deep links: `?id=4` opens effect 4 · `?shot` hides the controls · `?shot&id=4` renders a clean 16:10 frame for screenshots.
- Prefer watching: [`media/motion.mp4`](media/motion.mp4) — 25.6 s, silent, 1920×1200.

## Use the skill

```sh
# Claude Code (personal skills)
git clone https://github.com/YesHJ/ui-motion-studio.git ~/.claude/skills/ui-motion-studio
```

For any other agent that reads Agent Skills, copy this folder (keep the name `ui-motion-studio`) into that agent's skills directory. The skill itself needs no packages; only the export script needs Python.

Then ask, for example:

> Use the ui-motion-studio skill on this page. Pick the interaction that needs the clearest feedback, say what the user should learn from the motion, then implement it in my existing styles. Support fast reverse actions and `prefers-reduced-motion`. End with a high-res screenshot.

What the skill does with that: it picks one of the eight motions, reads the matching integration notes, reuses your existing design tokens and event wiring, keeps focus/cancel semantics intact, respects reduced-motion preferences, reports what was actually tested, and only then exports a still. Demo data is never presented as a real result.

## Export stills and video

```sh
# all eight effects + 3:4 overview + silent MP4
python3 scripts/export.py ./out --video

# one effect at 3×, paused at 56% of its timeline
python3 scripts/export.py ./one --id 4 --scale 3 --frame 0.56

# point at your own copy of studio.html
python3 scripts/export.py ./custom --source ./my/studio.html --id 6
```

Run from the repo root. Defaults: 2.4× → 2880×1800 PNG per effect and a 2592×3456 overview. Requires Python Playwright with a matching Chromium; `--video` additionally requires FFmpeg with libx264. The rendered outputs that ship with this repo are in [`media/`](media/).

## What's in the repo

```text
.
├── SKILL.md                  the skill: when to use it, how to integrate, how to export
├── index.html                redirect to the live studio (GitHub Pages)
├── assets/studio.html        the whole interactive studio in one standalone HTML file
├── references/integration.md per-effect integration notes for real projects
├── scripts/export.py         Playwright exporter: stills, contact sheet, silent MP4
├── agents/openai.yaml        interface metadata for Codex-style skill pickers
└── media/                    rendered 2880×1800 stills, overview, motion.mp4, brand SVGs
```

## Share it on X

**X: [@Ivar_Quist](https://x.com/Ivar_Quist)** — https://x.com/Ivar_Quist

Ready-to-post English copy. Every post below fits inside 280 characters (links count as 23).

### Launch post

_Attach `media/00-overview.png` or `media/motion.mp4`._

```text
I turned 8 UI interactions into one small agent skill: liquid glass, spring layout, rolling numbers, drag-sort, a switch, text reveal, copy feedback, Bézier easing.

Each one is playable in the browser, and you can export a high-res frame.

https://github.com/YesHJ/ui-motion-studio
```

### Reply 1 — effects 01–04

_Attach `media/01-glass.png`, `02-layout.png`, `03-number.png`, `04-sort.png`._

```text
1/ Liquid glass — drag the lens; the headline bends at the glass rim.
2/ Spring layout — open a poster, its neighbors slide aside.
3/ Rolling numbers — 32% → 78%, digits roll, the % holds still.
4/ Drag-sort — the empty slot shows where the row will land.
```

### Reply 2 — effects 05–08

_Attach `media/05-switch.png`, `06-text.png`, `07-copy.png`, `08-bezier.png`._

```text
5/ Switch — gentle bounce; Save: waiting → done.
6/ Text reveal — letters land one by one, background drifts.
7/ Copy feedback — check appears only after the copy succeeds.
8/ Bézier easing — drag two points; same distance, new tempo.

Save/copy are simulated in the demo.
```

### Reply 3 — the prompt

_No image needed._

```text
Agent prompt:

"Use the ui-motion-studio skill on my page. Pick the interaction that needs the clearest feedback, say what the user should learn from it, then implement it in my styles. Support reduced motion. End with a high-res screenshot."

Repo: https://github.com/YesHJ/ui-motion-studio
```

### Single-post alternative

```text
8 UI motion studies + the agent skill behind them. Drag the glass lens, sort rows, roll numbers from 32% to 78%, then export a high-res still.

Demo: https://yeshj.github.io/ui-motion-studio
Repo: https://github.com/YesHJ/ui-motion-studio

by @Ivar_Quist
```

## Credits & license

- Eight motion studies, the studio and the export script: original work by IvarQuist.
- Patterns and integration notes reference [Liquid Glass React](https://github.com/rdev/liquid-glass-react), [Motion](https://github.com/motiondivision/motion), [NumberFlow](https://github.com/barvian/number-flow), [dnd kit](https://github.com/clauderic/dnd-kit), [Animate UI](https://github.com/imskyleen/animate-ui), [React Bits](https://github.com/DavidHDev/react-bits), [Magic UI](https://github.com/magicuidesign/magicui) and [Bézier Easing](https://github.com/gre/bezier-easing). No upstream component source is redistributed here.
- No license file has been added yet. If you want to use this in a commercial project, reach out to [@Ivar_Quist on X](https://x.com/Ivar_Quist).
