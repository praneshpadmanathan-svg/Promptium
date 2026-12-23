# Honeycomb (Loaders)

> Seven hexagons pop into a honeycomb cluster one by one with a springy scale, then shrink away.

Source: https://promptium-jet.vercel.app/fx/honeycomb.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#honeycomb · Library: https://promptium-jet.vercel.app

Tags: loader, hexagon, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--c`: hexagon color
- `width/height`: hexagon size; move --x/--y with it
- `delay step`: .12s between cells

## Code

```html
<div class="h"><i style="--x:0px;--y:0px;--k:0"></i><i style="--x:25.0px;--y:0.0px;--k:1"></i><i style="--x:12.5px;--y:21.7px;--k:2"></i><i style="--x:-12.5px;--y:21.7px;--k:3"></i><i style="--x:-25.0px;--y:0.0px;--k:4"></i><i style="--x:-12.5px;--y:-21.7px;--k:5"></i><i style="--x:12.5px;--y:-21.7px;--k:6"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.h{--c:#ff9f0a;position:relative;width:90px;height:90px}.h i{position:absolute;left:50%;top:50%;width:22px;height:25.4px;margin:-12.7px -11px;background:var(--c);clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);transform:translate(var(--x),var(--y));animation:h 2.8s infinite backwards;animation-delay:calc(var(--k)*.12s)}.h i:first-child{background:#ffd60a}@keyframes h{0%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0;animation-timing-function:cubic-bezier(.34,1.56,.64,1)}20%,60%{transform:translate(var(--x),var(--y)) scale(1);opacity:1;animation-timing-function:cubic-bezier(.55,0,1,.45)}80%,100%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
