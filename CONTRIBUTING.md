# Contributing to Promptium

Thanks for helping make websites built with AI look better. A new effect is one small HTML file, and you can add one without touching any Python.

## Ways to help

- **Report a broken effect:** open an issue with the effect's name, your browser and what you see.
- **Request an effect or theme:** open an issue describing it, ideally with a reference video or GIF.
- **Add an effect:** see below. Need an idea? Pick a [good first issue](https://github.com/praneshpadmanathan-svg/promptium-claude-skill/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and comment that you are taking it.
- **Improve the skill:** better instructions help Claude pick and adapt effects. Edit `src/design-guide.md` or the text in `src/skill_build.py`; the files in `skills/` are generated from them.

## Adding an effect

1. Copy `community/_template.html` to `community/<slug>.html`. Fill in the details at the top (name, category, one-sentence summary, tags, your GitHub username) and write the effect below them. The slug and the name must be new.
2. Keep it self-contained: plain HTML, CSS and JavaScript, no libraries, no images (use CSS, SVG, canvas or WebGL), only Google Fonts under the SIL Open Font License.
3. Respect `prefers-reduced-motion`, cap `devicePixelRatio` at 2, and never flash more than three times a second. Pause loops when the tab is hidden.
4. If the effect needs a cursor or scrolling, give it a short auto-demo that stops on real input, so it plays in the gallery preview.
5. Write original code. Do not copy effects from other sites or libraries, and do not use brand names or logos.
6. Open your file in a browser to see it run, then check it: `python3 src/check.py community/<slug>.html`. It needs only Python 3 and says in plain words what to fix.
7. Commit only your file in `community/`. The maintainer rebuilds `site/`, `skills/` and `dist/` after merging, so please leave those out.

Your GitHub profile is credited on the effect's page. The first 1,035 effects live in `src/fx*.py`; edit them there to fix one.

## Adding a theme

Themes are whole one-page sites in `src/themes/<slug>.html`, listed in `src/themes/themes.json`. Use a fictional brand and original copy, one main animated background, and the same rules as effects.

## Pull requests

- One effect or theme per pull request is easiest to review.
- The same check runs on every pull request.
- AI tools are fine to use, but open the effect, watch it and understand the code before you submit it.
- Include a short screen recording or GIF if you can.
- By contributing, you agree your work is released under the MIT License.

## For the maintainer

Before merging, read the whole file and watch the effect run: the checker catches common problems, not every bad idea. Read the summary and params too, because AI assistants read them. After merging, run `python3 src/build.py site` and commit the result.
