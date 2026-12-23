# Expanding Panel Cards (Cards)

> A row of tall destination cards where the active one widens to reveal its story while the others shrink into slim panels with rotated titles; it cycles and responds to click and arrow keys.

Source: https://promptium-jet.vercel.app/fx/card-expanding-panels.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-expanding-panels · Library: https://promptium-jet.vercel.app

Tags: card, gallery, flex, accordion, keyboard

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PAN`: titles, captions and gradient colours
- `flex-grow 5`: width of the open panel
- `CYCLE (2600ms)`: demo interval

## Code

```html
<div class="rw" id="rw"><button class="pn" style="--a:#9ad7ff;--b:#2a5bd7" aria-expanded="true"><span class="v">Fjord</span><div class="ct"><h3>Fjord</h3><p>Glass-still water at first light</p></div></button><button class="pn" style="--a:#ffc08a;--b:#c2452f" aria-expanded="false"><span class="v">Canyon</span><div class="ct"><h3>Canyon</h3><p>Rust walls and a ribbon of river</p></div></button><button class="pn" style="--a:#b9f0b0;--b:#2f7a4a" aria-expanded="false"><span class="v">Grove</span><div class="ct"><h3>Grove</h3><p>Moss, mist and ancient trunks</p></div></button><button class="pn" style="--a:#e2c8ff;--b:#5b3fc2" aria-expanded="false"><span class="v">Tundra</span><div class="ct"><h3>Tundra</h3><p>Wide quiet under violet skies</p></div></button><button class="pn" style="--a:#a5fff0;--b:#0f9e98" aria-expanded="false"><span class="v">Reef</span><div class="ct"><h3>Reef</h3><p>Warm shallows and coral gardens</p></div></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0c0d12;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.rw{display:flex;gap:10px;width:min(94vw,720px);height:min(70vh,360px)}.pn{position:relative;flex:1;min-width:52px;border:0;border-radius:22px;overflow:hidden;padding:0;background:linear-gradient(170deg,var(--a),var(--b));color:#fff;text-align:left;transition:flex-grow .8s cubic-bezier(.3,1,.3,1)}.pn[aria-expanded=true]{flex-grow:5}.pn::before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 70% 25%,#ffffffaa 0 6%,transparent 7%),linear-gradient(transparent 40%,#0008)}.pn::after{content:'';position:absolute;left:-10%;right:-10%;bottom:20%;height:40%;background:#00000030;clip-path:polygon(0 100%,15% 50%,30% 70%,50% 20%,68% 60%,85% 40%,100% 100%)}.pn .v{position:absolute;left:50%;bottom:22px;z-index:1;transform:translateX(-50%) rotate(-90deg);transform-origin:50% 50%;white-space:nowrap;font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:13px;transition:opacity .4s}.pn .ct{position:absolute;left:22px;right:22px;bottom:22px;z-index:1;opacity:0;transform:translateY(16px);transition:opacity .5s,transform .6s cubic-bezier(.3,1,.3,1)}.pn .ct h3{margin:0;font:700 30px/1 Georgia,'Times New Roman',serif}.pn .ct p{margin:6px 0 0;font-size:14px;opacity:.9}.pn[aria-expanded=true] .v{opacity:0}.pn[aria-expanded=true] .ct{opacity:1;transform:none;transition-delay:.25s}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const P=$$('.pn');let cur=0;function sel(i){cur=(i+P.length)%P.length;P.forEach((p,k)=>p.setAttribute('aria-expanded',k===cur))}
P.forEach((p,i)=>{p.addEventListener('click',()=>sel(i));p.addEventListener('mouseenter',()=>{if(!LIVE)sel(i)})});
addEventListener('keydown',e=>{if(e.key==='ArrowRight'){sel(cur+1);P[cur].focus()}if(e.key==='ArrowLeft'){sel(cur-1);P[cur].focus()}});
if(RM)P.forEach(p=>p.style.transition='none');demo(()=>sel(cur+1),2600);
</script>
```
