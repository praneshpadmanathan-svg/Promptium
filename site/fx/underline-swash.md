# Underline Swash (Text)

> A hand-drawn brush stroke draws itself beneath one key word, holds, then fades and redraws.

Source: https://promptium-jet.vercel.app/fx/underline-swash.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#underline-swash · Library: https://promptium-jet.vercel.app

Tags: text, svg, underline, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `path d`: shape of the swash
- `stroke`: color and width
- `animation duration`: draw and hold time

## Code

```html
<h1>Make it <span class="u">yours<svg viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 16 C 40 6, 90 4, 130 10 S 185 20, 196 8"/></svg></span>.</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fffaf5;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:12vmin;font-weight:700}.u{position:relative;display:inline-block;color:#ff6a3d}.u svg{position:absolute;left:-2%;width:104%;bottom:-.22em;height:.3em;overflow:visible}.u path{fill:none;stroke:#ff6a3d;stroke-width:4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:s 4.6s cubic-bezier(.65,0,.35,1) infinite}@keyframes s{0%{stroke-dashoffset:1;opacity:1}30%,82%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
