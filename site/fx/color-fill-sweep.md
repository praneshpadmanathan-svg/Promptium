# Color Fill (Text)

> A gray headline fills with a vivid gradient from left to right, holds, then fades back to gray.

Source: https://promptium-jet.vercel.app/fx/color-fill-sweep.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#color-fill-sweep · Library: https://promptium-jet.vercel.app

Tags: text, gradient, clip-path, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `gradient`: fill colors on .top
- `base color`: #2c2c2e resting gray
- `animation duration`: fill and hold time

## Code

```html
<div class="f"><h1>Make it vivid</h1><h1 class="top" aria-hidden="true">Make it vivid</h1></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#000;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.f{display:grid}h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}.f h1{grid-area:1/1;font-size:11vmin;font-weight:800;color:#2c2c2e}.f .top{background:linear-gradient(90deg,#ff375f,#ff9f0a 35%,#30d158 65%,#0a84ff);-webkit-background-clip:text;background-clip:text;color:transparent;clip-path:inset(-20% 100% -20% -2%);animation:f 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes f{0%{clip-path:inset(-20% 100% -20% -2%);opacity:1}48%,82%{clip-path:inset(-20% -2% -20% -2%);opacity:1}100%{clip-path:inset(-20% -2% -20% -2%);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
