# Contributing to Promptium

Thanks for helping make websites built with AI look better. Every effect is a small, self-contained HTML file, so contributions are easy to review.

## Ways to help

- **Report a broken effect:** open an issue with the effect's name, your browser and what you see.
- **Request an effect or theme:** open an issue describing it, ideally with a reference video or GIF.
- **Add an effect:** see below.
- **Improve the skill:** better instructions in `skills/website-builder/SKILL.md` help Claude pick and adapt effects.

## Adding an effect

Effects live in `src/fx*.py` and are registered with `fx(slug, name, category, summary, tags, params, code)`.

1. Pick a unique, descriptive `slug` (kebab-case) and a name nobody else uses.
2. Keep it self-contained: plain HTML, CSS and JavaScript, no libraries, no images (use CSS, SVG, canvas or WebGL), only Google Fonts under the SIL Open Font License.
3. Respect `prefers-reduced-motion`, cap `devicePixelRatio` at 2, and never flash more than three times a second.
4. If the effect needs a cursor or scrolling, give it a short auto-demo that stops on real input, so it plays in the gallery preview.
5. Write original code. Do not copy effects from other sites or libraries, and do not use brand names or logos.
6. Build and check: `cd src && python3 build.py ../site`, then open `site/library.html` and find your effect.

## Adding a theme

Themes are whole one-page sites in `src/themes/<slug>.html`, listed in `src/themes/themes.json`. Use a fictional brand and original copy, one main animated background, and the same rules as effects.

## Pull requests

- One effect or theme per pull request is easiest to review.
- Include a short screen recording or GIF if you can.
- By contributing, you agree your work is released under the MIT License.
