# Map Fold (3D)

> A paper map folds up like an accordion along its creases, shading each panel, then opens flat again.

Source: https://promptium-jet.vercel.app/fx/map-fold.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#map-fold · Library: https://promptium-jet.vercel.app

Tags: css, 3d, fold, map

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--a`: fold angle, animated 0 to 72deg
- `90px panels`: panel width; keep the background offsets equal
- `map gradients`: the road, lake and park shapes

## Code

```html
<div class="sc"><div class="tl"><div class="mp"><div class="p" style="--i:0;transform:rotateY(var(--a))"><div class="p o" style="--i:1;transform:rotateY(calc(var(--a) * -2))"><div class="p" style="--i:2;transform:rotateY(calc(var(--a) * 2))"><div class="p o" style="--i:3;transform:rotateY(calc(var(--a) * -2))"></div></div></div></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#1a1d24;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}
.sc{perspective:1200px;transform:scale(var(--k,1))}.tl{transform:rotateX(16deg);transform-style:preserve-3d}
.mp{width:360px;transform-style:preserve-3d;animation:fo 5s cubic-bezier(.65,0,.35,1) infinite;transform:translateX(calc(180px * (1 - cos(var(--a)))))}
@keyframes fo{0%,15%{--a:0deg}45%,65%{--a:72deg}95%,100%{--a:0deg}}
.p{position:relative;width:90px;height:220px;transform-origin:left;transform-style:preserve-3d;
 background:linear-gradient(28deg,#0000 47%,#ff9f0a 47% 50%,#0000 50%) 0 0/360px 220px no-repeat,radial-gradient(circle at 70% 62%,#9fd3f5 0 16%,#0000 16.5%) 0 0/360px 220px no-repeat,radial-gradient(circle at 25% 30%,#c4e3b5 0 20%,#0000 20.5%) 0 0/360px 220px no-repeat,linear-gradient(#dcd6c6 1px,#0000 1px) 0 0/30px 30px,linear-gradient(90deg,#dcd6c6 1px,#0000 1px) 0 0/30px 30px,#f4f1e8;
 background-position:calc(var(--i) * -90px) 0}
.p:first-child{border-radius:6px 0 0 6px;box-shadow:0 30px 50px #0000003a}.p .p{position:absolute;left:100%;top:0}
.p::after{content:'';position:absolute;inset:0;background:#000;opacity:calc(sin(var(--a)) * .08);pointer-events:none}.p.o::after{opacity:calc(sin(var(--a)) * .32)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/420,innerHeight/300));addEventListener('resize',fit);fit();
</script>
```
