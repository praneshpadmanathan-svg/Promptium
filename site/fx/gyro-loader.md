# Gyro Loader (Loaders)

> Three open rings spin on different 3D axes around a bright core, like a tiny gyroscope.

Source: https://promptium-jet.vercel.app/fx/gyro-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gyro-loader · Library: https://promptium-jet.vercel.app

Tags: loader, 3d, css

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
<div class="g"><i></i><i></i><i></i><b></b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.g{--s:90px;--c:#bf5af2;position:relative;width:var(--s);height:var(--s);perspective:400px;transform-style:preserve-3d}.g i{position:absolute;inset:0;border-radius:50%;border:2px solid var(--c);border-left-color:transparent}.g i:nth-child(1){animation:x 3s linear infinite}.g i:nth-child(2){inset:13%;border-color:#64d2ff;border-bottom-color:transparent;animation:y 2.4s linear infinite}.g i:nth-child(3){inset:26%;border-color:#ff9f0a;border-top-color:transparent;animation:z 4s linear infinite}.g b{position:absolute;left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#fff;box-shadow:0 0 14px #fff}@keyframes x{from{transform:rotateX(60deg) rotateZ(0)}to{transform:rotateX(60deg) rotateZ(1turn)}}@keyframes y{from{transform:rotateY(0) rotateX(20deg)}to{transform:rotateY(1turn) rotateX(20deg)}}@keyframes z{from{transform:rotateX(1turn) rotateY(45deg)}to{transform:rotateX(0) rotateY(45deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
