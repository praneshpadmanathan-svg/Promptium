# 3D Tilt Card (Buttons & Hover)

> A card that tilts toward the pointer in 3D, with a moving glare.

Source: https://promptium-jet.vercel.app/fx/tilt-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tilt-card · Library: https://promptium-jet.vercel.app

Tags: css, hover, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: edit the hex values in the CSS
- `:hover,.demo`: the hover state; remove the demo script in production
- `transition`: timing and easing

## Code

```html
<div class="fx card"><h2>Pro</h2><p>Hover to tilt</p><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.card{width:min(70vw,300px);height:min(60vh,190px);padding:24px;box-sizing:border-box;border-radius:22px;background:linear-gradient(135deg,#2b2b30,#121215);box-shadow:0 30px 60px #0008,inset 0 0 0 1px #ffffff14;transform-style:preserve-3d;transition:transform .15s;overflow:hidden;cursor:default}.card h2{margin:0;font-size:34px}.card p{opacity:.6;margin:6px 0 0;font-weight:400}.card i{position:absolute;inset:0;background:radial-gradient(circle at var(--gx,50%) var(--gy,50%),#ffffff30,transparent 50%);pointer-events:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const c=document.querySelector('.card');let auto=true;function tilt(px,py){c.style.transform=`perspective(700px) rotateY(${(px-.5)*24}deg) rotateX(${(.5-py)*24}deg)`;c.style.setProperty('--gx',px*100+'%');c.style.setProperty('--gy',py*100+'%')}addEventListener('pointermove',e=>{auto=false;const r=c.getBoundingClientRect();tilt((e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height)});(function l(t){if(auto){tilt(.5+Math.cos(t/800)*.5,.5+Math.sin(t/1100)*.5);requestAnimationFrame(l)}})(0);</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
