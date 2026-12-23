# Contribution Heatmap Calendar (Charts & Data)

> A year of daily activity as a grid of rounded cells that fade in along a diagonal wave, with month labels, a five-step colour legend and a tooltip that names the day and count.

Source: https://promptium-jet.vercel.app/fx/chart-heatmap-calendar.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-heatmap-calendar · Library: https://promptium-jet.vercel.app

Tags: chart, heatmap, calendar, grid, tooltip

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WEEKS (52)`: columns in the grid
- `LEVELS`: five colour steps
- `wave delay`: diagonal fade-in timing

## Code

```html
<div class="cc" style="width:min(96vw,760px)"><header><h2 id="tt">Contributions</h2><span>Sample data</span></header><div class="hm" id="hm"><div class="mo" id="mo" aria-hidden="true"></div><div class="bd"><div class="dy" aria-hidden="true"><span></span><span>Mon</span><span></span><span>Wed</span><span></span><span>Fri</span><span></span></div><div class="gr" id="gr" role="img" aria-label="Heatmap of daily activity for the past year"></div></div></div><div class="ft"><span id="sm"></span><span class="lv">Less <i style="background:#1a2030"></i><i style="background:#1f4a3a"></i><i style="background:#2a7a55"></i><i style="background:#3fb87a"></i><i style="background:#7cf2a8"></i> More</span></div></div><div class="tp" id="tp"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.hm{position:relative;overflow-x:auto;padding-bottom:6px}.hm .mo{display:grid;grid-template-columns:repeat(52,11px);gap:3px;font-size:10px;color:#6a7390;margin-left:24px;height:14px}.hm .bd{display:flex;gap:6px}.hm .dy{display:grid;grid-template-rows:repeat(7,11px);gap:3px;font-size:9px;color:#6a7390;width:18px}.hm .gr{display:grid;grid-template-rows:repeat(7,11px);grid-auto-flow:column;grid-auto-columns:11px;gap:3px}.hm .gr i{border-radius:3px;background:var(--c);opacity:0;transform:scale(.4);transition:opacity .4s,transform .4s cubic-bezier(.3,1.6,.4,1);transition-delay:var(--d)}.hm.in .gr i{opacity:1;transform:none}.hm .gr i:hover{outline:1.5px solid #fff;outline-offset:1px}.ft{display:flex;justify-content:space-between;align-items:center;margin-top:10px;font-size:11px;color:#6a7390}.ft .lv{display:flex;gap:3px;align-items:center}.ft .lv i{width:11px;height:11px;border-radius:3px}.tp{position:fixed;z-index:5;padding:6px 10px;border-radius:8px;background:#1b2030;font-size:12px;pointer-events:none;opacity:0;transform:translate(-50%,-130%);transition:opacity .15s;white-space:nowrap}.tp.on{opacity:1}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,3);function tween(dur,f){return new Promise(r=>{if(RM){f(1);r();return}const t0=performance.now();(function st(n){const k=Math.min(1,(n-t0)/dur);f(ease(k));k<1?requestAnimationFrame(st):r()})(t0);setTimeout(()=>{f(1);r()},dur+150)})}
const hm=$('#hm'),gr=$('#gr'),tp=$('#tp');const WEEKS=52,LEVELS=['#1a2030','#1f4a3a','#2a7a55','#3fb87a','#7cf2a8'],MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];const start=new Date(2026,0,4);
for(let w=0;w<WEEKS;w++)for(let d=0;d<7;d++){const i=document.createElement('i');i.style.setProperty('--d',((w+d)*9)+'ms');i.dataset.w=w;i.dataset.d=d;gr.appendChild(i)}const C=$$('i',gr);
$('#mo').innerHTML=Array.from({length:WEEKS},(_,w)=>{const dt=new Date(start.getTime()+w*7*864e5);return dt.getDate()<=7?`<span>${MN[dt.getMonth()]}</span>`:'<span></span>'}).join('');
function gen(){let tot=0;C.forEach(c=>{const w=+c.dataset.w,d=+c.dataset.d,base=(Math.sin(w*.3)+1)*.5*(d>0&&d<6?1:.4),n=Math.random()<.18?0:Math.round(base*9*Math.random()+Math.random()*3);tot+=n;c.dataset.n=n;c.style.setProperty('--c',LEVELS[n===0?0:Math.min(4,1+Math.floor(n/3))])});$('#sm').textContent=tot.toLocaleString('en-US')+' contributions in the last year';$('#tt').textContent='Contributions'}
function show(){hm.classList.remove('in');gen();void hm.offsetWidth;requestAnimationFrame(()=>hm.classList.add('in'))}
gr.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('i');if(!c||!gr.contains(c)){tp.classList.remove('on');return}const dt=new Date(start.getTime()+(+c.dataset.w*7+ +c.dataset.d)*864e5);const r=c.getBoundingClientRect();tp.textContent=`${c.dataset.n} on ${MN[dt.getMonth()]} ${dt.getDate()}`;tp.style.left=r.left+r.width/2+'px';tp.style.top=r.top+'px';tp.classList.add('on')});gr.addEventListener('pointerleave',()=>tp.classList.remove('on'));
if(RM)C.forEach(c=>c.style.transition='none');show();demo(show,5200);
</script>
```
