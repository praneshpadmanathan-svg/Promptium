# Sunrise to Night Sky (Scroll)

> A single landscape lives through a whole day as you scroll: the sun rises at dawn, crosses a bright noon sky and sets in a blaze, then the moon and stars take over, with the time of day shown in the corner.

Source: https://promptium-jet.vercel.app/fx/scroll-sunrise-to-night.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-sunrise-to-night · Library: https://promptium-jet.vercel.app

Tags: scroll, sky, day-night, landscape, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `section heights`: scroll distance for each stage
- `progress()`: 0..1 progress through the pinned section
- `auto-scroll`: demo only; it stops on wheel, touch or key and can be deleted
- `SKY`: sky top, sky bottom and land colour at each point of the day
- `sun / moon arcs`: paths of the sun and moon across the sky

## Code

```html
<div class="w" id="w"><div class="pin" id="pin"><div class="st"></div><i class="sun" id="sun"></i><i class="moon" id="moon"></i><svg class="ld" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path d="M-20 420 L0 105 C50 105 50 110 100 110 C150 110 150 163 200 163 C250 163 250 179 300 179 C350 179 350 170 400 170 C450 170 450 165 500 165 C550 165 550 164 600 164 C650 164 650 183 700 183 C750 183 750 130 800 130 C850 130 850 101 900 101 C950 101 950 101 1000 101 C1050 101 1050 131 1100 131 C1150 131 1150 143 1200 143 L1220 420 Z"/><path class="f" d="M-20 420 L0 237 C50 237 50 275 100 275 C150 275 150 283 200 283 C250 283 250 280 300 280 C350 280 350 267 400 267 C450 267 450 259 500 259 C550 259 550 279 600 279 C650 279 650 236 700 236 C750 236 750 219 800 219 C850 219 850 214 900 214 C950 214 950 245 1000 245 C1050 245 1050 266 1100 266 C1150 266 1150 258 1200 258 L1220 420 Z"/></svg><div class="tm"><span id="tm">05:00</span><small id="ph">Before dawn</small></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}.w{height:500vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;background:linear-gradient(var(--t),var(--b))}.sun,.moon{position:absolute;left:0;top:0;width:12vmin;height:12vmin;margin:-6vmin;border-radius:50%}.sun{background:radial-gradient(#fff6d8,#ffd46b 60%);box-shadow:0 0 60px #ffd46baa}.moon{background:#eef1f6;box-shadow:0 0 40px #dfe6ff66,inset -2vmin -1vmin 0 #c9d0dd}.st{position:absolute;inset:0 0 40% 0;background-image:radial-gradient(1.5px 1.5px at 84.4% 49.8%,#fff,transparent),radial-gradient(1.5px 1.5px at 13.4% 24.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 95.6% 97.8%,#fff,transparent),radial-gradient(1.5px 1.5px at 23.8% 61.7%,#fff,transparent),radial-gradient(1.5px 1.5px at 23.6% 91.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 62.3% 9.0%,#fff,transparent),radial-gradient(1.5px 1.5px at 79.3% 96.6%,#fff,transparent),radial-gradient(1.5px 1.5px at 32.4% 4.3%,#fff,transparent),radial-gradient(1.5px 1.5px at 22.7% 58.1%,#fff,transparent),radial-gradient(1.5px 1.5px at 46.3% 22.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 57.1% 30.8%,#fff,transparent),radial-gradient(1.5px 1.5px at 45.2% 49.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 47.5% 92.8%,#fff,transparent),radial-gradient(1.5px 1.5px at 25.9% 44.5%,#fff,transparent),radial-gradient(1.5px 1.5px at 10.7% 47.6%,#fff,transparent),radial-gradient(1.5px 1.5px at 96.5% 41.5%,#fff,transparent),radial-gradient(1.5px 1.5px at 36.2% 7.1%,#fff,transparent),radial-gradient(1.5px 1.5px at 52.2% 7.5%,#fff,transparent),radial-gradient(1.5px 1.5px at 18.1% 74.2%,#fff,transparent),radial-gradient(1.5px 1.5px at 67.7% 68.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 90.6% 91.0%,#fff,transparent),radial-gradient(1.5px 1.5px at 16.5% 32.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 95.8% 7.3%,#fff,transparent),radial-gradient(1.5px 1.5px at 92.5% 28.0%,#fff,transparent),radial-gradient(1.5px 1.5px at 71.2% 86.0%,#fff,transparent),radial-gradient(1.5px 1.5px at 37.7% 45.1%,#fff,transparent),radial-gradient(1.5px 1.5px at 74.7% 37.1%,#fff,transparent),radial-gradient(1.5px 1.5px at 64.8% 79.9%,#fff,transparent),radial-gradient(1.5px 1.5px at 11.3% 81.4%,#fff,transparent),radial-gradient(1.5px 1.5px at 54.8% 14.5%,#fff,transparent),radial-gradient(1.5px 1.5px at 53.9% 27.1%,#fff,transparent),radial-gradient(1.5px 1.5px at 1.2% 50.6%,#fff,transparent),radial-gradient(1.5px 1.5px at 7.7% 14.5%,#fff,transparent),radial-gradient(1.5px 1.5px at 57.0% 49.6%,#fff,transparent),radial-gradient(1.5px 1.5px at 52.9% 73.2%,#fff,transparent),radial-gradient(1.5px 1.5px at 54.9% 20.0%,#fff,transparent),radial-gradient(1.5px 1.5px at 32.9% 79.2%,#fff,transparent),radial-gradient(1.5px 1.5px at 68.2% 14.6%,#fff,transparent),radial-gradient(1.5px 1.5px at 63.9% 39.7%,#fff,transparent),radial-gradient(1.5px 1.5px at 21.0% 8.1%,#fff,transparent);opacity:var(--so)}.ld{position:absolute;left:0;right:0;bottom:0;width:100%;height:42%}.ld path{fill:var(--l)}.ld .f{fill:color-mix(in srgb,var(--l) 70%,#000)}.tm{position:absolute;right:5vmin;top:5vmin;font:300 5vmin/1 Georgia,serif;color:#fff;text-shadow:0 2px 10px #0004}.tm small{display:block;font:500 1.3vmin system-ui;letter-spacing:.3em;text-transform:uppercase;opacity:.8;margin-top:1vmin}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const SKY=[[0, "#0b1430", "#1d2a52", "#2a3550"], [0.18, "#f2a07b", "#f9d3a6", "#5b4a5e"], [0.4, "#7fb6e6", "#d8ecf7", "#6d8f6a"], [0.62, "#8fbbe0", "#f6e2b8", "#7a8f5f"], [0.8, "#3b2a5c", "#f08a5d", "#3d3048"], [1, "#060a1c", "#141c3a", "#151826"]];const W=document.getElementById('w'),pin=document.getElementById('pin'),sun=document.getElementById('sun'),moon=document.getElementById('moon'),tm=document.getElementById('tm'),ph=document.getElementById('ph');
const hx=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),mix=(a,b,k)=>'rgb('+hx(a).map((v,i)=>Math.round(v+(hx(b)[i]-v)*k)).join(',')+')';
function upd(){const p=progress(W);let i=0;while(i<SKY.length-2&&p>SKY[i+1][0])i++;const A=SKY[i],B=SKY[i+1],k=cl((p-A[0])/(B[0]-A[0]),0,1);
 pin.style.setProperty('--t',mix(A[1],B[1],k));pin.style.setProperty('--b',mix(A[2],B[2],k));pin.style.setProperty('--l',mix(A[3],B[3],k));
 const W2=innerWidth,H=innerHeight,sp=cl((p-.1)/.72,0,1),sa=Math.PI*(1-sp);sun.style.transform=`translate(${W2/2+Math.cos(sa)*W2*.42}px,${H*.62-Math.sin(sa)*H*.5}px)`;sun.style.opacity=sp>0&&sp<1?1:0;
 const mp=cl((p-.72)/.28,0,1),ma=Math.PI*(1-mp*.6);moon.style.transform=`translate(${W2/2+Math.cos(ma)*W2*.4}px,${H*.62-Math.sin(ma)*H*.48}px)`;moon.style.opacity=mp>0?1:0;
 pin.style.setProperty('--so',(cl(1-p/.14,0,1)+cl((p-.82)/.12,0,1)).toFixed(2));const hr=5+p*18,hh=Math.floor(hr)%24,mm=Math.floor((hr%1)*60);tm.textContent=String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0');
 ph.textContent=p<.12?'Before dawn':p<.26?'Sunrise':p<.55?'Morning light':p<.7?'Afternoon':p<.84?'Sunset':'Night'}
addEventListener('scroll',upd);addEventListener('resize',upd);upd();
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
