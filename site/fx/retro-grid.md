# Horizon Grid (Backgrounds)

> An endless perspective grid rolling toward a glowing horizon. Pure CSS.

Source: https://promptium-jet.vercel.app/fx/retro-grid.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#retro-grid · Library: https://promptium-jet.vercel.app

Tags: css-only, 3d, synthwave, grid

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--line`: grid line color
- `background-size`: cell size
- `animation duration`: scroll speed

## Code

```html
<div class="sky"></div><div class="floor"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#07030f;perspective:320px}
.sky{position:fixed;inset:0 0 50% 0;background:radial-gradient(ellipse at 50% 100%,#ff3d9a55,transparent 60%)}
.floor{--line:#ff4fd8;position:fixed;left:-50%;right:-50%;top:50%;height:120%;transform-origin:top;transform:rotateX(75deg);
background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);
background-size:48px 48px;animation:roll 1.4s linear infinite;
-webkit-mask-image:linear-gradient(to bottom,transparent,#000 30%);mask-image:linear-gradient(to bottom,transparent,#000 30%)}
@keyframes roll{to{background-position:0 48px}}
@media (prefers-reduced-motion:reduce){.floor{animation:none}}
</style>
```
