# Cursor Preview Index (Navigation & Menus)

> A typographic project index where hovering a title dims the rest and a framed artwork follows the cursor, tilting with its speed and wiping up to the next piece as you move between rows.

Source: https://promptium-jet.vercel.app/fx/nav-cursor-preview-index.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-cursor-preview-index · Library: https://promptium-jet.vercel.app

Tags: navigation, index, hover-preview, editorial, portfolio

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PRJ`: titles, discipline, year and artwork colours
- `follow (0.12)`: how quickly the preview chases the cursor
- `tilt (0.06, max 10deg)`: rotation from cursor speed
- `wipe (.75s)`: clip-path reveal between artworks

## Code

```html
<main class="ix"><header class="hd"><span>Ostrom Studio</span><span>Selected work 2023&ndash;2026</span></header><ul class="ls"><li><a href="#" class="row" data-i="0"><span class="no">01</span><span class="tt">Saltmarsh Pavilion</span><span class="mt">Architecture &middot; 2026</span></a></li><li><a href="#" class="row" data-i="1"><span class="no">02</span><span class="tt">Field Notes</span><span class="mt">Editorial &middot; 2025</span></a></li><li><a href="#" class="row" data-i="2"><span class="no">03</span><span class="tt">Low Tide Hotel</span><span class="mt">Interiors &middot; 2025</span></a></li><li><a href="#" class="row" data-i="3"><span class="no">04</span><span class="tt">Kiln and Ash</span><span class="mt">Identity &middot; 2024</span></a></li><li><a href="#" class="row" data-i="4"><span class="no">05</span><span class="tt">North Light</span><span class="mt">Photography &middot; 2023</span></a></li></ul></main><div class="pv" id="pv" aria-hidden="true"><div class="sc"><div class="pa"><i class="v0 " style="--a:#ecd9bd;--b:#a6532f;--c:#f7efe2"></i></div><div class="pa"><i class="v1 " style="--a:#d4dccf;--b:#36533f;--c:#eef2e9"></i></div><div class="pa"><i class="v2 " style="--a:#d8d2e8;--b:#4a4272;--c:#f3f0f8"></i></div><div class="pa"><i class="v3 " style="--a:#f0d3c3;--b:#86372a;--c:#fbf2ea"></i></div><div class="pa"><i class="v4 " style="--a:#cfdbe6;--b:#2d4a69;--c:#eef4f9"></i></div><span class="cap" id="cap"></span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#efebe4;color:#151310;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.v0{background:radial-gradient(circle at 66% 30%,var(--c) 0 9%,transparent 9.5%),radial-gradient(130% 55% at 18% 100%,var(--b) 0 49.5%,transparent 50%),radial-gradient(110% 46% at 88% 100%,#0000002e 0 49.5%,transparent 50%),linear-gradient(180deg,var(--a),var(--c))}.v1{background:repeating-linear-gradient(180deg,transparent 0 17px,#0000000f 17px 18px),radial-gradient(46% 34% at 50% 58%,var(--b) 0 99%,transparent 100%),linear-gradient(var(--c),var(--a))}.v2{background:radial-gradient(22% 15% at 50% 42%,var(--c) 99%,transparent 100%),linear-gradient(var(--c),var(--c)) 50% 100%/44% 58% no-repeat,linear-gradient(160deg,var(--a),var(--b))}.v3{background:radial-gradient(circle at 50% 56%,var(--c) 0 11%,var(--b) 11.5% 21%,var(--a) 21.5% 29%,var(--b) 29.5% 33%,transparent 33.5%),linear-gradient(200deg,var(--a),var(--c))}.v4{background:linear-gradient(112deg,transparent 0 40%,#ffffff5c 40% 53%,transparent 53.5%),linear-gradient(var(--c),var(--c)) 0 62%/100% 2px no-repeat,linear-gradient(180deg,var(--b) 0 62%,var(--a) 62%)}.ix{position:fixed;inset:0;display:flex;flex-direction:column;justify-content:center;padding:4vh 6vw}.hd{display:flex;justify-content:space-between;gap:12px;font:500 11px/1.4 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:#6d665c;padding-bottom:1.6vh;border-bottom:1px solid #15131026}.ls{list-style:none;margin:0;padding:0}.row{display:grid;grid-template-columns:3em 1fr auto;align-items:baseline;gap:2vw;padding:.9vh 0;border-bottom:1px solid #1513101c;color:inherit;text-decoration:none;transition:opacity .6s cubic-bezier(.16,1,.3,1)}.tt{font:400 min(7.2vw,9.4vh)/1.06 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;letter-spacing:-.025em;transition:transform .8s cubic-bezier(.16,1,.3,1)}.no,.mt{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.08em;color:#7a7268}.hov .row{opacity:.24}.hov .row.on{opacity:1}.row.on .tt{transform:translateX(1.4vw);font-style:italic}.row:focus-visible{outline-offset:-2px}.pv{position:fixed;left:0;top:0;width:min(28vw,250px,36vh);aspect-ratio:4/5;pointer-events:none;z-index:5;opacity:0;transition:opacity .45s}.pv.show{opacity:1}.sc{position:absolute;inset:0;overflow:hidden;border-radius:3px;transform:scale(.82);transition:transform .7s cubic-bezier(.16,1,.3,1);box-shadow:0 30px 60px -24px #3a2a1a66}.pv.show .sc{transform:scale(1)}.pa{position:absolute;inset:0;clip-path:inset(100% 0 0 0)}.pa.on{clip-path:inset(0);transition:clip-path .75s cubic-bezier(.16,1,.3,1)}.pa i{position:absolute;inset:0;transform:scale(1.28);transition:transform 1.2s cubic-bezier(.16,1,.3,1)}.pa.on i{transform:scale(1)}.pa::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");opacity:.35;mix-blend-mode:multiply}.cap{position:absolute;left:10px;bottom:9px;z-index:2;font:500 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.12em;text-transform:uppercase;color:#fff;mix-blend-mode:difference}@media (max-width:520px){.mt{display:none}.row{grid-template-columns:2.4em 1fr}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const rows=$$('.row'),pv=$('#pv'),A=$$('.pa',pv),cap=$('#cap'),T=["Architecture", "Editorial", "Interiors", "Identity", "Photography"];let act=-1,Z=1,tx=innerWidth*.62,ty=innerHeight/2,x=tx,y=ty,raf=0;
function set(i){if(i===act)return;act=i;document.body.classList.toggle('hov',i>=0);rows.forEach((r,k)=>r.classList.toggle('on',k===i));pv.classList.toggle('show',i>=0);
 if(i>=0){const a=A[i];a.classList.remove('on');void a.offsetWidth;a.style.zIndex=++Z;a.classList.add('on');cap.textContent=T[i]}}
function loop(){raf=requestAnimationFrame(loop);const k=RM?1:.12;x=lerp(x,tx,k);y=lerp(y,ty,k);const r=RM?0:clamp((tx-x)*.06,-10,10);pv.style.transform=`translate3d(${x}px,${y}px,0) translate(-50%,-50%) rotate(${r}deg)`}
loop();document.addEventListener('visibilitychange',()=>{cancelAnimationFrame(raf);if(!document.hidden)loop()});
addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY});
rows.forEach((r,k)=>{r.addEventListener('pointerenter',()=>set(k));r.addEventListener('click',e=>e.preventDefault());
 r.addEventListener('focus',()=>{const b=r.getBoundingClientRect();tx=Math.min(innerWidth-pv.offsetWidth*.6,b.left+b.width*.7);ty=b.top+b.height/2;set(k)});
 r.addEventListener('blur',()=>setTimeout(()=>{if(!rows.includes(document.activeElement))set(-1)},0))});
$('.ls').addEventListener('pointerleave',()=>set(-1));
let d=-1;function step(){d=(d+1)%6;if(d===5){set(-1);tx=innerWidth*.85;return}const b=rows[d].getBoundingClientRect();tx=b.left+b.width*(.45+Math.random()*.3);ty=b.top+b.height/2;set(d)}
later(step,500);demo(step,1500);
</script>
```
