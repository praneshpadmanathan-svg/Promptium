# Ink Pool Fill (Buttons & Hover)

> A square ivory button where a pool of black ink spreads out from exactly where the pointer enters and drains back toward where it leaves.

Source: https://promptium-jet.vercel.app/fx/ink-pool-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-pool-button · Library: https://promptium-jet.vercel.app

Tags: css, js, hover, button, fill

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#1b1813`: ink color
- `width:260%`: how far the ink spreads
- `auto-demo interval`: 1500 ms; stops on the first pointer move

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@500&display=swap" rel="stylesheet">
<button class="fx"><span>Book an appointment</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4efe6;color:#1b1813;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:500 14px/1 'Jost',sans-serif;letter-spacing:.2em;text-transform:uppercase;padding:22px 40px;color:#1b1813;background:transparent;box-shadow:inset 0 0 0 1px #1b1813;overflow:hidden;border-radius:0;--x:50%;--y:50%}
.fx::before{content:'';position:absolute;left:var(--x);top:var(--y);width:0;aspect-ratio:1;border-radius:50%;background:#1b1813;transform:translate(-50%,-50%);transition:width .75s cubic-bezier(.2,.8,.2,1)}
.fx span{position:relative;transition:color .45s}
.fx.on::before{width:260%}
.fx.on span{color:#f4efe6}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.querySelector('.fx');function at(e){const r=b.getBoundingClientRect();b.style.setProperty('--x',e.clientX-r.left+'px');b.style.setProperty('--y',e.clientY-r.top+'px')}
b.addEventListener('pointerenter',e=>{at(e);b.classList.add('on')});b.addEventListener('pointerleave',e=>{at(e);b.classList.remove('on')});
let on=false;const it=matchMedia('(prefers-reduced-motion: reduce)').matches?0:setInterval(()=>{const r=b.getBoundingClientRect();at({clientX:r.left+(Math.random()<.5?0:r.width),clientY:r.top+Math.random()*r.height});on=!on;b.classList.toggle('on',on)},1500);
addEventListener('pointermove',()=>{clearInterval(it);b.classList.toggle('on',b.matches(':hover'))},{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
