# Moon Phase (Loaders)

> A watch moon-phase complication: two gilt moons on a starry navy disc turn slowly through the aperture, waxing and waning behind its curved shoulders.

Source: https://promptium-jet.vercel.app/fx/moon-phase-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#moon-phase-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, watchmaking, moon

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `9s`: one full disc turn (two lunations)
- `hump size / position`: how much of the moon is hidden
- `stars`: radial-gradient dots on the disc

## Code

```html
<div><div class="mp"><div class="disc"><i class="m a"></i><i class="m b"></i></div><i class="hm l"></i><i class="hm r"></i></div><p class="cp">Waxing</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.mp{position:relative;width:160px;height:80px;border-radius:80px 80px 0 0;overflow:hidden;background:#0c1424;box-shadow:0 0 0 3px #c9a96e,0 0 0 9px #efe6d4,0 0 0 10px #c9a96e66}.disc{position:absolute;left:0;top:0;width:160px;height:160px;border-radius:50%;background:radial-gradient(circle at 18% 30%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 30% 70%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 44% 14%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 60% 84%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 72% 40%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 84% 66%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 12% 52%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 56% 46%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 88% 22%,#e9d6a8 0 .8px,#0000 1.2px),radial-gradient(circle at 38% 90%,#e9d6a8 0 .8px,#0000 1.2px),#0c1424;animation:mr 9s linear infinite}.m{position:absolute;left:50%;width:56px;height:56px;margin-left:-28px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#fff3cf,#e2c07c 55%,#a7823f)}.m.a{top:4px}.m.b{bottom:4px}.hm{position:absolute;bottom:-30px;width:60px;height:60px;border-radius:50%;background:#efe6d4;box-shadow:inset 0 0 0 1px #c9a96e55}.hm.l{left:-8px}.hm.r{right:-8px}@keyframes mr{to{transform:rotate(360deg)}}.cp{margin-top:22px;font:500 10px/1 system-ui;letter-spacing:.45em;text-transform:uppercase;color:#c9a96e;text-align:center}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
