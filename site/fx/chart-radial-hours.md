# Radial Hour Chart (Charts & Data)

> Twenty-four bars arranged like a clock face show energy use through the day: they grow outward in a sweeping stagger, glow warmer as values rise, and pointing at an hour reads its value in the centre.

Source: https://promptium-jet.vercel.app/fx/chart-radial-hours.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-radial-hours · Library: https://promptium-jet.vercel.app

Tags: chart, radial, polar, clock, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `HRS_A / HRS_B`: weekday and weekend values for each hour
- `inner / outer radius (64 / 176)`: the hole and the longest bar
- `wedge (11 of 15 degrees)`: bar width per hour
- `cool / warm colours`: #4a6fd1 to #ffcf7a by value
- `sweep stagger (22ms per hour)`: entrance timing

## Code

```html
<div class="cc"><header><h2>Energy through the day</h2><div class="seg" id="sg" role="group" aria-label="Day type"><button aria-pressed="true">Weekday</button><button aria-pressed="false">Weekend</button></div></header><div class="rd"><svg id="sv" viewBox="0 0 400 400" role="img" aria-labelledby="rds"><title id="rds"></title><g id="g"></g><text class="big" id="cv" x="200" y="204"></text><text class="lab" id="cl" x="200" y="226"></text></svg></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.rd{display:grid;place-items:center}.rd svg{width:min(100%,calc(96vh - 110px));max-height:none}.rd path{transition:opacity .3s;cursor:pointer}.rd .dim path:not(.on){opacity:.35}.rd text{font:11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:#7d859b;text-anchor:middle}.rd .big{font:300 34px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#eef1f8;letter-spacing:-.03em}.rd .lab{font:11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#8b93a8}.rd circle{fill:none;stroke:#ffffff10}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const A=[14, 11, 9, 8, 8, 10, 18, 34, 42, 38, 33, 30, 31, 29, 27, 26, 30, 44, 58, 61, 52, 40, 28, 19],B=[18, 15, 12, 10, 9, 9, 11, 16, 24, 32, 38, 41, 43, 40, 37, 35, 36, 42, 50, 54, 50, 42, 33, 24],g=$('#g'),NS='http://www.w3.org/2000/svg',R0=64,R1=176,MX=64;let D=A,cur=A.map(()=>0),hov=-1;
g.innerHTML=[R0,R0+(R1-R0)/2,R1].map(r=>`<circle cx="200" cy="200" r="${r}"/>`).join('')+[0,6,12,18].map(h=>{const a=(h/24)*Math.PI*2-Math.PI/2;return `<text x="${200+Math.cos(a)*(R1+14)}" y="${200+Math.sin(a)*(R1+14)+4}">${String(h).padStart(2,'0')}</text>`}).join('');
const P=A.map((_,i)=>{const p=document.createElementNS(NS,'path');p.setAttribute('tabindex','0');g.appendChild(p);const on=()=>{hov=i;show()},off=()=>{hov=-1;show()};p.addEventListener('pointerenter',on);p.addEventListener('focus',on);p.addEventListener('pointerleave',off);p.addEventListener('blur',off);return p});
function arc(i,r){const a0=(i/24)*Math.PI*2-Math.PI/2-(5.5/360)*Math.PI*2,a1=a0+(11/360)*Math.PI*2,c=Math.cos,s=Math.sin,X=(a,rr)=>(200+c(a)*rr).toFixed(2),Y=(a,rr)=>(200+s(a)*rr).toFixed(2);
 return `M${X(a0,R0)} ${Y(a0,R0)}L${X(a0,r)} ${Y(a0,r)}A${r} ${r} 0 0 1 ${X(a1,r)} ${Y(a1,r)}L${X(a1,R0)} ${Y(a1,R0)}A${R0} ${R0} 0 0 0 ${X(a0,R0)} ${Y(a0,R0)}Z`}
const mix=k=>{const a=[74,111,209],b=[255,207,122];return 'rgb('+a.map((v,j)=>Math.round(v+(b[j]-v)*k)).join(',')+')'};
function draw(){cur.forEach((v,i)=>{const r=R0+Math.max(.5,v/MX*(R1-R0));P[i].setAttribute('d',arc(i,r));P[i].setAttribute('fill',mix(clamp(v/MX,0,1)));P[i].classList.toggle('on',i===hov)});$('#g').classList.toggle('dim',hov>=0)}
function show(){draw();const tot=D.reduce((a,b)=>a+b,0);if(hov>=0){$('#cv').textContent=D[hov]+' kWh';$('#cl').textContent='at '+String(hov).padStart(2,'0')+':00'}else{$('#cv').textContent=tot+' kWh';$('#cl').textContent='across the day'}}
function go(nd){D=nd;$('#rds').textContent='Energy by hour: '+D.map((v,i)=>i+':00 '+v).join(', ');const from=cur.slice(),t0=performance.now(),dur=RM?0:900;
 (function st(n){const t=n-t0;cur=from.map((f,i)=>{const k=dur?clamp((t-i*22)/dur,0,1):1;return f+(D[i]-f)*(1-Math.pow(1-k,4))});show();if(dur&&t<dur+24*22)requestAnimationFrame(st)})(t0);if(!dur){cur=D.slice();show()}}
$$('#sg button').forEach((b,i)=>b.onclick=()=>{$$('#sg button').forEach((x,j)=>x.setAttribute('aria-pressed',i===j));go(i?B:A)});go(A);
let k=0;demo(()=>{k++;if(k%5===0){$$('#sg button')[D===A?1:0].click();hov=-1}else{hov=(hov<0?17:hov+1)%24;show()}},1300);_stop.push(()=>{hov=-1;show()});
</script>
```
