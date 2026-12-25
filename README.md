<p align="center"><img src="docs/banner.png" alt="Promptium: premium web effects for Claude" width="100%"></p>

<h1 align="center">Promptium · Claude Website Builder skill</h1>

<p align="center"><b>A free Claude skill that makes every website Claude builds look premium.</b><br>1,035 tested web effects, 12 complete animated site themes, and a design guide that teaches Claude to pick only what looks best.</p>

<p align="center">
<a href="https://promptium-jet.vercel.app"><img alt="Live gallery" src="https://img.shields.io/badge/live%20gallery-promptium-d4a85a?style=flat-square"></a>
<img alt="Effects" src="https://img.shields.io/badge/effects-1035-111?style=flat-square">
<img alt="Themes" src="https://img.shields.io/badge/themes-12-111?style=flat-square">
<a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square"></a>
<a href="https://github.com/praneshpadmanathan-svg/promptium-claude-skill/actions/workflows/check.yml"><img alt="Check" src="https://img.shields.io/github/actions/workflow/status/praneshpadmanathan-svg/promptium-claude-skill/check.yml?branch=main&style=flat-square&label=check"></a>
<img alt="Claude skill" src="https://img.shields.io/badge/Claude-skill%20%2B%20plugin-c96442?style=flat-square">
<img alt="No dependencies" src="https://img.shields.io/badge/dependencies-0-111?style=flat-square">
</p>

<p align="center"><a href="https://promptium-jet.vercel.app">Live gallery</a> · <a href="https://promptium-jet.vercel.app/website-builder-skill.zip">Download the skill</a> · <a href="#install">Install</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

<p align="center"><img src="docs/demo.gif" alt="Promptium effects playing" width="300"> &nbsp; <img src="docs/ai-link.gif" alt="Copying an AI link for an effect" width="300"></p>

Ask Claude for "a landing page for my bakery" and, with this skill installed, it picks a fitting theme or a signature effect, a matching headline style, one consistent button hover and scroll reveal, and leaves out the rest. No more generic fade-ins.

## How Claude uses it

1. Reads your brief and picks a mood (luxury, tech, playful, editorial, calm, utility).
2. Starts from a matching theme, or chooses 4 to 6 effects that work together, using the built-in design guide.
3. Rebuilds them in your stack (React, Next.js, Vue, Svelte, Astro or plain HTML) with your colours and content.
4. Tells you what it used and offers alternatives.

## What's inside

| | |
|---|---|
| **1,035 effects in 16 categories** | Backgrounds, WebGL shaders, particles, cursor trails, text, fonts, buttons and hover, cards, navigation and menus, page transitions, forms, image and media, charts, loaders, 3D, scroll |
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
/plugin marketplace add praneshpadmanathan-svg/promptium-claude-skill
/plugin install website-builder@promptium
```
Or copy `skills/website-builder` into `~/.claude/skills/`.

**Any other AI**
Every effect also has an AI-readable page, for example `https://promptium-jet.vercel.app/fx/aurora.md`, and there is an index at [llms.txt](https://promptium-jet.vercel.app/llms.txt).

## Repo layout

- `skills/website-builder/` — the skill: `SKILL.md`, the design guide and a catalog per category in `references/`, every effect in `effects/`, every theme in `themes/`
- `.claude-plugin/` — Claude Code plugin and marketplace files
- `site/` — the live gallery (served by Vercel)
- `community/` — effects from contributors, one file each
- `src/` — the source of every effect and theme, plus `build.py`, which builds the site and the skill

Rebuild everything: `cd src && ORIGIN=https://promptium-jet.vercel.app python3 build.py ../site`

## Contributing

**Add an effect in one file:** copy `community/_template.html`, write your effect, run `python3 src/check.py`, open a pull request. You get credited on its page. New themes and fixes are welcome too. See [CONTRIBUTING.md](CONTRIBUTING.md), the [code of conduct](CODE_OF_CONDUCT.md) and the [accessibility statement](ACCESSIBILITY.md). Changes are in the [changelog](CHANGELOG.md).

## License

MIT, free for personal and commercial use. Fonts used by the font effects are Google Fonts under the SIL Open Font License. The gallery's own fonts, Geist and Instrument Serif, are under the same license, with the texts in `src/fonts/`.

Made by Pranesh. If this helps you, a star helps other people find it.
