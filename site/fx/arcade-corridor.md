# Arcade Corridor (3D)

> An endless arcade of stone arches with gilt edges glides toward you down a long corridor, a warm light glowing at its far end.

Source: https://promptium-jet.vercel.app/fx/arcade-corridor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#arcade-corridor · Library: https://promptium-jet.vercel.app

Tags: css, 3d, perspective, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `13s / -1.3s`: travel time per arch and spacing between arches
- `-3200px to 560px`: depth range each arch travels
- `box-shadow rings`: arch moulding and wall

## Code

```html
<div class="co"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i><b class="lt"></b><b class="fl"></b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.co{position:fixed;inset:0;perspective:600px;perspective-origin:50% 42%;overflow:hidden;background:radial-gradient(circle at 50% 42%,#f6dea8 0,#8a6638 4%,#2a1e14 22%,#0b0907 60%)}
.co i{position:absolute;left:50%;top:42%;width:60vmin;height:84vmin;margin:-44vmin 0 0 -30vmin;border-radius:30vmin 30vmin 0 0;box-shadow:0 0 0 2.4vmin #3b2d20,0 0 0 2.8vmin #c9a96e66,0 0 0 9vmin #1a130d;animation:go 13s linear infinite;animation-delay:calc(var(--i) * -1.3s);will-change:transform,opacity}
@keyframes go{0%{transform:translateZ(-3200px);opacity:0}14%{opacity:1}88%{opacity:1}100%{transform:translateZ(560px);opacity:0}}
.lt{position:absolute;left:50%;top:42%;width:24vmin;height:24vmin;margin:-12vmin;border-radius:50%;background:radial-gradient(#fff4d6,#f1cf8a55 40%,#0000 70%);animation:br 6s ease-in-out infinite alternate}@keyframes br{to{transform:scale(1.15);opacity:.8}}
.fl{position:absolute;left:-50%;right:-50%;top:70%;height:120vh;transform-origin:50% 0;transform:rotateX(78deg);background:repeating-linear-gradient(#0000 0 8vh,#c9a96e1c 8vh 8.3vh),linear-gradient(#2a2016,#0b0907);background-size:100% 8.3vh,100% 100%;animation:fw 1.3s linear infinite}@keyframes fw{to{background-position:0 8.3vh,0 0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
