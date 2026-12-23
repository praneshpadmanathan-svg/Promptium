# Slat Reveal Loader (Loaders)

> Seven narrow slats turn in sequence to assemble a gold foil emblem, hold it, then turn away the other way like louvres.

Source: https://promptium-jet.vercel.app/fx/slat-reveal-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#slat-reveal-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, 3d, louvre

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `7 slats x 14px`: count and width (background offsets follow --i)
- `.08s`: stagger
- `background`: the emblem the slats assemble

## Code

```html
<div><div class="sl"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i></div><p class="cp">Loading</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sl{display:flex;width:98px;height:120px;perspective:500px}.sl i{width:14px;height:100%;background:radial-gradient(circle at 50% 50%,#0000 0 16px,#3b2c14 16.5px 18px,#0000 18.5px),linear-gradient(115deg,#7d5f2c,#f3dca2 40%,#a8813e 58%,#f8e7b9 78%,#8a6a32);background-size:98px 120px;background-position:calc(var(--i)*-14px) 0;transform:rotateY(90deg);animation:sv 3.2s cubic-bezier(.65,0,.35,1) infinite;animation-delay:calc(var(--i)*.08s);box-shadow:inset -1px 0 0 #0002}@keyframes sv{0%{transform:rotateY(90deg)}28%,64%{transform:rotateY(0)}92%,100%{transform:rotateY(-90deg)}}.cp{margin-top:22px;font:500 10px/1 system-ui;letter-spacing:.45em;text-transform:uppercase;color:#c9a96e;text-align:center}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
