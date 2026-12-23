# Swipe to Confirm (Buttons & Hover)

> A slider you drag all the way across to confirm, with a shimmering hint.

Source: https://promptium-jet.vercel.app/fx/swipe-to-confirm.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#swipe-to-confirm · Library: https://promptium-jet.vercel.app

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
<div class="fx sl" id="t"><span>swipe to confirm</span><i id="k">&rarr;</i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.sl{width:min(80vw,300px);height:60px;padding:0;background:#1c1c1e;overflow:hidden}.sl span{position:absolute;inset:0;display:grid;place-items:center;font-weight:500;color:transparent;background:linear-gradient(90deg,#555 40%,#fff 50%,#555 60%) 0 0/200% 100%;-webkit-background-clip:text;background-clip:text;animation:sh 2.5s linear infinite}.sl i{position:absolute;left:4px;top:4px;width:52px;height:52px;border-radius:50%;background:#fff;color:#000;display:grid;place-items:center;font-style:normal;font-size:20px;cursor:grab;touch-action:none}@keyframes sh{from{background-position:100% 0}to{background-position:-100% 0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const t=document.getElementById('t'),k=document.getElementById('k');let dr=false,sx=0,x=0,auto=true;const max=()=>t.offsetWidth-60;function set(v){x=Math.max(0,Math.min(max(),v));k.style.transform=`translateX(${x}px)`}k.onpointerdown=e=>{auto=false;dr=true;sx=e.clientX-x;k.setPointerCapture(e.pointerId)};k.onpointermove=e=>{if(dr)set(e.clientX-sx)};k.onpointerup=()=>{dr=false;k.style.transition='transform .3s';set(x>max()*.9?max():0);setTimeout(()=>k.style.transition='',300)};(function l(t0){if(auto){set((Math.sin(t0/700)*.5+.5)*max());requestAnimationFrame(l)}})(0);</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
