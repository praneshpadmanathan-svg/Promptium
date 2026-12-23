# Reserve Morph (Buttons & Hover)

> A champagne Reserve button that, when clicked, folds into a circle with a fine spinning arc and then confirms with a drawn check on deep green.

Source: https://promptium-jet.vercel.app/fx/reserve-morph-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#reserve-morph-button · Library: https://promptium-jet.vercel.app

Tags: css, js, button, loading, state

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `1600 / 3400 ms`: loading and confirmed durations; replace with your real request
- `#1f3b2d`: confirmed color
- `width`: 220px button, 58px circle

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400&display=swap" rel="stylesheet">
<button class="fx rv" id="rv"><span class="lb">Reserve</span><svg class="sp" viewBox="0 0 50 50" aria-hidden="true"><circle cx="25" cy="25" r="20"/></svg><svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" pathLength="1"/></svg></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.rv{font:400 14px/1 'Jost',sans-serif;letter-spacing:.28em;text-transform:uppercase;width:220px;height:58px;padding:0;color:#141210;background:#d6b98c;border-radius:999px;overflow:hidden;transition:width .6s cubic-bezier(.76,0,.24,1),background .5s,box-shadow .5s;box-shadow:0 10px 30px #d6b98c26}
.rv .lb{display:inline-block;padding-left:.28em;transition:opacity .3s}
.rv svg{position:absolute;left:50%;top:50%;width:30px;height:30px;margin:-15px;fill:none;stroke-linecap:round;opacity:0;transition:opacity .3s}
.rv .sp circle{stroke:#141210;stroke-width:2;stroke-dasharray:30 100}
.rv.ld,.rv.ok{width:58px}
.rv.ld .lb,.rv.ok .lb{opacity:0}
.rv.ld .sp{opacity:1;animation:spin .9s linear infinite}
.rv.ok{background:#1f3b2d;box-shadow:0 10px 30px #1f3b2d55}
.rv.ok .ck{opacity:1}
.rv .ck path{stroke:#e9d8b0;stroke-width:2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .5s .25s}
.rv.ok .ck path{stroke-dashoffset:0}
@keyframes spin{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.getElementById('rv');let busy=false;
function run(){if(busy)return;busy=true;b.className='fx rv ld';setTimeout(()=>b.className='fx rv ok',1600);setTimeout(()=>{b.className='fx rv';busy=false},3400)}
b.addEventListener('click',run);const rm=matchMedia('(prefers-reduced-motion: reduce)').matches,it=rm?0:setInterval(run,4400);if(!rm)setTimeout(run,700);addEventListener('pointermove',()=>clearInterval(it),{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
