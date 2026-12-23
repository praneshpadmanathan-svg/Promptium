# Exploded Watch View (Scroll)

> A watch seen in isometric separates into caseback, movement, dial, hands and crystal as you scroll, each layer lifting on its own axis with a label.

Source: https://promptium-jet.vercel.app/fx/exploded-watch.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#exploded-watch · Library: https://promptium-jet.vercel.app

Tags: scroll, 3d, exploded, watchmaking

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `16*vm`: maximum gap between layers
- `rotateX(58deg) rotateZ(--rz)`: isometric camera angle
- `LAY`: layer labels and their CSS classes

## Code

```html
<header class="hd"><small>Calibre 7.21</small><h1>Inside the case</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><div class="iso" id="iso"><div class="ly l0" style="--i:0"><span class="lb">Sapphire caseback</span></div><div class="ly l1" style="--i:1"><span class="lb">Automatic movement</span></div><div class="ly l2" style="--i:2"><span class="lb">Grand feu dial</span></div><div class="ly l3" style="--i:3"><span class="lb">Leaf hands</span></div><div class="ly l4" style="--i:4"><span class="lb">Domed crystal</span></div></div><p class="cap" id="cap">Five layers, assembled by one watchmaker.</p></div></div><footer class="ft">Then closed again, for a lifetime.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:320vh}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;perspective:1800px;overflow:hidden;background:radial-gradient(circle at 50% 45%,#1d2433,#080a0f 70%)}.iso{--rz:-38deg;position:relative;width:min(42vmin,280px);aspect-ratio:1;transform:rotateX(58deg) rotateZ(var(--rz));transform-style:preserve-3d}.ly{position:absolute;inset:0;border-radius:50%;transform:translateZ(calc(var(--i) * var(--g,5px)));transform-style:preserve-3d}.l0{background:radial-gradient(circle,#232832 0 36%,#9aa1ab 37% 40%,#d6dbe0 42%,#7b8089 62%,#dde1e6 72%,#5d6169);box-shadow:0 0 50px #0009}.l1{inset:6%;background:radial-gradient(circle at 50% 50%,#9b2335 0 2.4%,#0000 2.8%),radial-gradient(circle at 33% 40%,#9b2335 0 2%,#0000 2.4%),radial-gradient(circle at 33% 40%,#efd9a6 0 13%,#0000 13.5%),radial-gradient(circle at 66% 62%,#e2c58f 0 16%,#0000 16.5%),repeating-linear-gradient(115deg,#c9a35e 0 6px,#b08a47 6px 12px)}.l2{inset:5%;background:radial-gradient(circle,#fbf7ee,#e7dfcc)}.l2::before{content:'';position:absolute;inset:6%;border-radius:50%;background:repeating-conic-gradient(from -.7deg,#2a2620 0 1.4deg,#0000 1.4deg 30deg);-webkit-mask:radial-gradient(circle,#0000 0 74%,#000 75%);mask:radial-gradient(circle,#0000 0 74%,#000 75%)}.l3::before,.l3::after{content:'';position:absolute;left:calc(50% - 3px);width:6px;border-radius:3px;background:linear-gradient(#f1dca6,#a8843f);transform-origin:50% 100%}.l3::before{top:26%;height:24%;transform:rotate(-52deg)}.l3::after{top:14%;height:36%;width:4px;left:calc(50% - 2px);transform:rotate(64deg)}.l4{inset:3%;background:radial-gradient(circle at 34% 28%,#ffffff60,#ffffff12 38%,#ffffff06 70%);box-shadow:inset 0 0 0 2px #ffffff3a}.lb{position:absolute;left:96%;top:50%;margin-left:3vmin;white-space:nowrap;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#e2c58f;transform:rotateZ(calc(var(--rz) * -1)) rotateX(-58deg);transform-origin:0 50%;opacity:var(--o,0);padding-left:28px}.lb::before{content:'';position:absolute;left:0;top:50%;width:22px;height:1px;background:#e2c58f88}.cap{position:absolute;bottom:8vh;left:0;right:0;margin:0;text-align:center;font:italic 400 2.8vmin Georgia,Times New Roman,serif;color:#a99f8c}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),iso=document.getElementById('iso');
function u(){const k=prog(w),e=ez(cl(k/.8)),vm=Math.min(innerWidth,innerHeight)/100;iso.style.setProperty('--g',(5+e*16*vm).toFixed(1)+'px');iso.style.setProperty('--rz',(-38+e*20).toFixed(2)+'deg');iso.style.setProperty('--o',cl((k-.3)*3).toFixed(3))}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
