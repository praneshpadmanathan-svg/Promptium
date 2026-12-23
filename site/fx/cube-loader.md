# Spinning Cube (Loaders)

> A small 3D cube tumbling in place.

Source: https://promptium-jet.vercel.app/fx/cube-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cube-loader · Library: https://promptium-jet.vercel.app

Tags: css, loader, ui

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
<div class="sc"><div class="cube"><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:400px}.cube{width:50px;height:50px;position:relative;transform-style:preserve-3d;animation:r 3s linear infinite}.cube i{position:absolute;inset:0;border:2px solid #64d2ff;background:#64d2ff22}.cube i:nth-child(1){transform:translateZ(25px)}.cube i:nth-child(2){transform:rotateY(180deg) translateZ(25px)}.cube i:nth-child(3){transform:rotateY(90deg) translateZ(25px)}.cube i:nth-child(4){transform:rotateY(-90deg) translateZ(25px)}.cube i:nth-child(5){transform:rotateX(90deg) translateZ(25px)}.cube i:nth-child(6){transform:rotateX(-90deg) translateZ(25px)}@keyframes r{to{transform:rotateX(1turn) rotateY(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
