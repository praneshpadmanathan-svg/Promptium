# Claude Website Builder

**A free Claude skill that builds premium, animated websites.** 993 ready-made web effects and 12 complete animated site themes, written so Claude (or any AI) can drop them into your project.

[Live gallery](https://promptium-jet.vercel.app) · [Download the skill](https://promptium-jet.vercel.app/website-builder-skill.zip) · MIT licensed

Ask Claude for "a landing page for my bakery with a premium feel" or "add a magnetic hover to these buttons", and the skill gives it real, tested code instead of the same generic fade-in.

## What's inside

| | |
|---|---|
| **993 effects in 16 categories** | Backgrounds, WebGL shaders, particles, cursor trails, text, fonts, buttons and hover, cards, navigation and menus, page transitions, forms, image and media, charts, loaders, 3D, scroll |
| **12 whole-site themes** | A black hole observatory, an aurora retreat, a watchmaker, an AI startup, deep ocean research, an architecture studio, a music festival, a coffee roastery, a fashion lookbook, a fintech app, a gaming studio, a botanical garden |
| **Zero dependencies** | Plain HTML, CSS and JavaScript that Claude adapts to React, Next.js, Vue, Svelte, Astro or plain HTML |
| **Built well** | Respects reduced motion, caps pixel ratio, pauses when hidden, accessible text |

## Install

**Claude.ai and the Claude desktop app**
1. Download [website-builder-skill.zip](https://promptium-jet.vercel.app/website-builder-skill.zip) (or `dist/website-builder-skill.zip` in this repo).
2. Open Settings > Capabilities > Skills, choose **Upload skill**, and pick the zip.
3. Ask Claude to build or improve a website.

**Claude Code**
```
/plugin marketplace add praneshpadmanathan-svg/claude-website-builder
/plugin install website-builder@claude-website-builder
```
Or copy `skills/website-builder` into `~/.claude/skills/`.

**Any other AI**
Every effect also has an AI-readable page, for example `https://promptium-jet.vercel.app/fx/aurora.md`, and there is an index at [llms.txt](https://promptium-jet.vercel.app/llms.txt).

## Repo layout

- `skills/website-builder/` — the skill: `SKILL.md`, a catalog per category in `references/`, every effect in `effects/`, every theme in `themes/`
- `.claude-plugin/` — Claude Code plugin and marketplace files
- `site/` — the live gallery (served by Vercel)
- `src/` — the source of every effect and theme, plus `build.py`, which builds the site and the skill

Rebuild everything: `cd src && ORIGIN=https://promptium-jet.vercel.app python3 build.py ../site`

## License

MIT, free for personal and commercial use. Fonts used by the font effects are Google Fonts under the SIL Open Font License.

Made by Pranesh. If this helps you, a star helps other people find it.
