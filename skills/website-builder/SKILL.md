---
name: website-builder
description: Build premium, animated websites. Use when the user asks to build or redesign a website, landing page, portfolio or web app UI, or to add animations, backgrounds, WebGL shaders, particles, cursor trails, text effects, fonts, buttons and hover effects, cards, menus, page transitions, forms, media galleries, charts, loaders, 3D or scroll effects. Contains 993 ready, dependency-free effects and 12 complete animated site themes with full source code.
---

# Website Builder

A library of 993 production-ready web effects and 12 complete animated website themes. Every file is plain HTML, CSS and JavaScript with no dependencies, so it works in any stack. Browse them live at https://promptium-jet.vercel.app.

## When to use this

- The user wants a new site, landing page or portfolio that looks premium: start from a **theme**.
- The user wants a specific visual effect (an animated background, a hover effect, a loader, a scroll animation): pick an **effect**.
- The user says a site looks plain or generic: suggest two or three effects that fit its style, then add the one they pick.

## How to use it

1. Find candidates. Open `references/index.md` to see the categories, then open the one category file that fits (for example `references/buttons-hover.md`). Each line gives the effect's file, name, one-line description and tags. For whole sites, open `references/themes.md`.
2. Read the effect or theme file itself: `effects/<slug>.html` or `themes/<slug>.html`. It is a complete working demo.
3. Rebuild it in the user's stack (plain HTML, React, Next.js, Vue, Svelte, Astro, Tailwind):
   - Keep the look and the motion. Rename classes to fit the project and avoid collisions.
   - Demos fill the whole viewport. Scope the effect to the element the user wants (size canvases from the container with a ResizeObserver, not `innerWidth`).
   - Many demos include an auto-demo (a fake cursor or auto-scroll) so they animate in previews. Remove it unless the user wants it.
   - In React and similar frameworks, run canvas and WebGL code in an effect with cleanup: cancel `requestAnimationFrame`, remove listeners, lose the WebGL context on unmount.
   - Keep the `prefers-reduced-motion` handling and the devicePixelRatio cap.
4. For a theme, replace the fictional brand, copy and sections with the user's own content, but keep the structure, spacing, type scale and animations.
5. Check contrast and keyboard focus after changing colours or copy.

## Quality rules

- Prefer one strong signature effect per page over many competing ones.
- Pause animation loops when off screen or when the tab is hidden.
- Never let motion block content: text must be readable on first paint and with animations off.
- Fonts used by the Fonts effects are Google Fonts under the SIL Open Font License; self-host them for production if the user wants.

## License

MIT. Free for personal and commercial use. Source and updates: https://github.com/praneshpadmanathan-svg/claude-website-builder
