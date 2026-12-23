# Collection Hover Preview (Buttons & Hover)

> A list of collection names where hovering a row dims the rest and a tilted color swatch card follows the pointer with a soft, lagging glide.

Source: https://promptium-jet.vercel.app/fx/collection-hover-preview.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#collection-hover-preview · Library: https://promptium-jet.vercel.app

Tags: hover, js, list, preview, navigation

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `data-c`: two swatch colors per row (or swap in an image)
- `K = .12`: how loosely the card follows
- `rotate clamp`: max tilt while moving (8deg)

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Jost:wght@400&display=swap" rel="stylesheet">

<ul class="cl" id="cl"><li data-c="#1b2a4a,#6b7fa8" data-n="Nocturne"><span>Nocturne</span><small>12 pieces</small></li><li data-c="#7a4a1c,#e9c98a" data-n="Solstice"><span>Solstice</span><small>9 pieces</small></li><li data-c="#6e2a3a,#e8b4b8" data-n="Rosewater"><span>Rosewater</span><small>14 pieces</small></li><li data-c="#16352c,#8fb39a" data-n="Verdant"><span>Verdant</span><small>7 pieces</small></li></ul><div class="pv" id="pv"><i class="sw"></i><b id="pn"></b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cl{list-style:none;margin:0;padding:0;width:min(70vw,560px)}
.cl li{display:flex;justify-content:space-between;align-items:baseline;padding:1.6vmin 0;border-bottom:1px solid #ffffff1a;cursor:pointer;transition:opacity .5s,padding .6s cubic-bezier(.16,1,.3,1)}
.cl li:first-child{border-top:1px solid #ffffff1a}
.cl span{font:300 min(8vmin,48px)/1.1 'Cormorant Garamond',serif;color:#efe6d6}
.cl small{font:400 11px 'Jost',sans-serif;letter-spacing:.24em;text-transform:uppercase;color:#a89a80}
.cl.dim li{opacity:.3}
.cl li.on{opacity:1;padding-left:2vmin}
.cl li.on span{font-style:italic;color:#e6cf9e}
.pv{position:fixed;left:0;top:0;width:min(24vmin,170px);aspect-ratio:3/4;pointer-events:none;opacity:0;scale:.85;transition:opacity .4s,scale .5s cubic-bezier(.2,.8,.2,1);z-index:2}
.pv.show{opacity:1;scale:1}
.pv .sw{position:absolute;inset:0;border-radius:2px;box-shadow:0 24px 48px #000b,inset 0 0 0 1px #ffffff22;transition:background .4s}
.pv b{position:absolute;left:10px;bottom:10px;font:400 10px 'Jost',sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#fffd}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=document.getElementById('cl'),pv=document.getElementById('pv'),sw=pv.querySelector('.sw'),pn=document.getElementById('pn'),I=[...cl.children];
let tx=innerWidth/2,ty=innerHeight/2,x=tx,y=ty,act=null,auto=true;const K=RM?1:.12;
function sel(li){if(li===act)return;act=li;I.forEach(i=>i.classList.toggle('on',i===li));cl.classList.toggle('dim',!!li);pv.classList.toggle('show',!!li);
 if(li){const[c1,c2]=li.dataset.c.split(',');sw.style.background=`linear-gradient(150deg,${c1},${c2})`;pn.textContent=li.dataset.n}}
cl.addEventListener('pointermove',e=>{auto=false;tx=e.clientX;ty=e.clientY;sel(e.target.closest('li'))});
cl.addEventListener('pointerleave',()=>sel(null));addEventListener('pointermove',()=>{auto=false},{once:true});
function f(t){if(auto){const li=I[Math.floor(t/1400)%(I.length+1)]||null;sel(li);if(li){const r=li.getBoundingClientRect();tx=r.left+r.width*(.55+.22*Math.sin(t/700));ty=r.top+r.height/2}}
 x+=(tx-x)*K;y+=(ty-y)*K;pv.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%) rotate(${Math.max(-8,Math.min(8,(tx-x)*.05)).toFixed(2)}deg)`;requestAnimationFrame(f)}
requestAnimationFrame(f);
</script>
```
