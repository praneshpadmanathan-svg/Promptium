# Gradient Border Card (Buttons & Hover)

> A card whose border lights up with a gradient that follows the pointer.

Source: https://promptium-jet.vercel.app/fx/card-border-gradient.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-border-gradient · Library: https://promptium-jet.vercel.app

Tags: css, hover, ui, button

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
<div class="fx gc" id="c"><b>Performance</b><small>Up to 2x faster.</small></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.gc{width:min(70vw,280px);padding:26px;border-radius:22px;background:#111;display:grid;gap:6px;isolation:isolate}.gc::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1.5px;background:radial-gradient(180px circle at var(--x,50%) var(--y,0),#64d2ff,#bf5af2 40%,#ffffff14 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}.gc small{opacity:.6;font-weight:400}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const c=document.getElementById('c');let auto=true;function at(px,py){c.style.setProperty('--x',px+'px');c.style.setProperty('--y',py+'px')}addEventListener('pointermove',e=>{auto=false;const r=c.getBoundingClientRect();at(e.clientX-r.left,e.clientY-r.top)});(function l(t){if(auto){const r=c.getBoundingClientRect();at(r.width/2+Math.cos(t/700)*r.width*.6,r.height/2+Math.sin(t/700)*r.height*.8);requestAnimationFrame(l)}})(0);</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
