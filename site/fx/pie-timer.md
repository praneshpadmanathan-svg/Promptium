# Pie Timer (Loaders)

> A pie wedge sweeps around a circle like a countdown timer, fades out, and starts again.

Source: https://promptium-jet.vercel.app/fx/pie-timer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pie-timer · Library: https://promptium-jet.vercel.app

Tags: loader, timer, conic, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `--c`: accent color
- `animation duration`: speed

## Code

```html
<div class="p"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.p{--s:64px;--c:#ffd60a;width:var(--s);height:var(--s);border-radius:50%;background:conic-gradient(var(--c) var(--a),#ffffff12 0);box-shadow:0 0 0 3px #0b0b0d,0 0 0 4.5px #ffffff26;animation:t 2.6s cubic-bezier(.65,0,.35,1) infinite}@keyframes t{0%{--a:0deg;opacity:1}80%{--a:360deg;opacity:1}100%{--a:360deg;opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
