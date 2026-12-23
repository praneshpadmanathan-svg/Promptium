# Brass Inlay (Backgrounds)

> Dark walnut set with a grid of fine brass inlay, small glints of light travelling along the metal lines.

Source: https://promptium-jet.vercel.app/fx/brass-inlay.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#brass-inlay · Library: https://promptium-jet.vercel.app

Tags: css, background, gold, pattern, interior

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `12vmin`: grid size
- `#b08d57`: brass colour
- `h / v durations`: glint speed

## Code

```html
<i class="gh"></i><i class="gv"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#b08d5770 0 1px,#0000 1px) 0 0/12vmin 12vmin,linear-gradient(90deg,#b08d5770 0 1px,#0000 1px) 0 0/12vmin 12vmin,repeating-linear-gradient(91deg,#ffffff05 0 2px,#0000 2px 9px,#00000014 9px 11px,#0000 11px 17px),linear-gradient(160deg,#1c1510,#0f0b08)}.gh{position:fixed;inset:0;background:linear-gradient(90deg,#0000 45%,#ffe7b0 50%,#0000 55%) 0 0/60vmin 24vmin,linear-gradient(90deg,#0000 46%,#ffd890 50%,#0000 54%) 20vmin 12vmin/84vmin 36vmin;-webkit-mask:linear-gradient(#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;mask:linear-gradient(#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;animation:h 11s linear infinite}.gv{position:fixed;inset:0;background:linear-gradient(#0000 45%,#ffe7b0 50%,#0000 55%) 0 0/24vmin 60vmin,linear-gradient(#0000 46%,#ffd890 50%,#0000 54%) 12vmin 20vmin/36vmin 84vmin;-webkit-mask:linear-gradient(90deg,#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;mask:linear-gradient(90deg,#000 0 1px,#0000 1px) 0 0/12vmin 12vmin;animation:v 15s linear infinite}@keyframes h{to{background-position:60vmin 0,104vmin 12vmin}}@keyframes v{to{background-position:0 60vmin,12vmin 104vmin}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
