# Promptium

A minimal library of copy-ready web effects (backgrounds, shaders, particles, cursor trails, text, fonts, buttons and hover, loaders, 3D, scroll). Every effect has a plain-text spec page an AI can read and implement.

- `src/` — effect definitions (`fx*.py`), page template and `build.py`
- `site/` — the built static site (served by Vercel)

Rebuild: `cd src && ORIGIN=https://your-domain python3 build.py ../site`

License: MIT (see LICENSE). Fonts in the Fonts section load from Google Fonts under their own open licenses.
