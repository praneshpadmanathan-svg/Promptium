# Number Stepper (Buttons & Hover)

> Plus and minus buttons where the number rolls up or down as it changes.

Source: https://promptium-jet.vercel.app/fx/stepper.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stepper · Library: https://promptium-jet.vercel.app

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
<div class="fx st"><button id="m">&minus;</button><b id="n">1</b><button id="p">+</button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.st{padding:6px;background:#1c1c1e;display:flex;align-items:center;gap:6px}.st button{width:44px;height:44px;border-radius:50%;border:0;background:#2c2c2e;color:#fff;font-size:22px;cursor:pointer}.st b{width:48px;text-align:center;font-size:22px;font-variant-numeric:tabular-nums}.st b.u{animation:u .3s}.st b.d{animation:dn .3s}@keyframes u{from{transform:translateY(12px);opacity:0}}@keyframes dn{from{transform:translateY(-12px);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const n=document.getElementById('n');let v=1;function ch(d){v=Math.max(0,v+d);n.textContent=v;n.className='';void n.offsetWidth;n.className=d>0?'u':'d'}document.getElementById('p').onclick=()=>{clearInterval(it);ch(1)};document.getElementById('m').onclick=()=>{clearInterval(it);ch(-1)};let k=0;const it=setInterval(()=>ch(k++%6<3?1:-1),700);</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
