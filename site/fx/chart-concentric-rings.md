# Concentric Progress Rings (Charts & Data)

> Three nested progress rings sweep to their daily goals with rounded caps and a soft glow, overshoot into a second lap when a goal is beaten, and count their percentages alongside.

Source: https://promptium-jet.vercel.app/fx/chart-concentric-rings.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-concentric-rings · Library: https://promptium-jet.vercel.app

Tags: chart, progress, rings, svg, dashboard

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RINGS`: label, progress (0 to 1.5) and colour
- `STROKE (18)`: ring thickness
- `duration (1400ms)`: sweep time

## Code

```html
<div class="cc" style="width:min(94vw,560px)"><header><h2>Today</h2><span>Daily goals, sample data</span></header><div class="rg"><svg id="sv" viewBox="-110 -110 220 220" aria-hidden="true"></svg><ul class="ls" id="ls" aria-live="polite"></ul></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.rg{display:flex;gap:28px;align-items:center;justify-content:center;flex-wrap:wrap}.rg svg{width:220px;height:220px;transform:rotate(-90deg);overflow:visible}.rg circle{fill:none;stroke-width:18;stroke-linecap:round}.rg .bk{opacity:.16}.rg .fg{filter:drop-shadow(0 0 6px var(--c))}.ls{list-style:none;margin:0;padding:0;display:grid;gap:14px}.ls li{display:grid;grid-template-columns:12px 1fr auto;gap:10px;align-items:center;min-width:170px}.ls i{width:12px;height:12px;border-radius:50%;background:var(--c)}.ls span{font-size:13px;color:#a3abc2}.ls b{font:700 20px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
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
const RINGS=[["Move", 0.82, "#ff5a7a"], ["Focus", 0.64, "#7cf26b"], ["Rest", 0.91, "#5ad1ff"]],sv=$('#sv'),ls=$('#ls');const STROKE=18,NS='http://www.w3.org/2000/svg';
const R=RINGS.map(([n,v,c],i)=>{const r=92-i*(STROKE+4),L=2*Math.PI*r;const mk=cls=>{const e=document.createElementNS(NS,'circle');e.setAttribute('r',r);e.setAttribute('class',cls);e.setAttribute('stroke',c);e.style.setProperty('--c',c);sv.appendChild(e);return e};const bk=mk('bk'),fg=mk('fg'),lap=mk('fg');
 const li=document.createElement('li');li.style.setProperty('--c',c);li.innerHTML=`<i></i><span>${n}</span><b>0%</b>`;ls.appendChild(li);return{fg,lap,L,v,b:$('b',li)}});
function set(r,p){const a=Math.min(p,1),b=Math.max(0,p-1);r.fg.style.strokeDasharray=`${a*r.L} ${r.L}`;r.lap.style.strokeDasharray=`${b*r.L} ${r.L}`;r.lap.style.opacity=b>0?1:0;r.b.textContent=Math.round(p*100)+'%'}
function run(){R.forEach(r=>{r.v=clamp(r.v+(Math.random()-.4)*.5,.25,1.45)});tween(1400,k=>R.forEach(r=>set(r,r.v*k)))}
R.forEach(r=>set(r,0));run();demo(run,3200);
</script>
```
