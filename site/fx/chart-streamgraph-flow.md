# Streamgraph Flow (Charts & Data)

> Five content categories flow as a centred streamgraph of smooth, organic layers; every few seconds the data shifts and each layer morphs into its new shape, and hovering a layer names it.

Source: https://promptium-jet.vercel.app/fx/chart-streamgraph-flow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-streamgraph-flow · Library: https://promptium-jet.vercel.app

Tags: chart, streamgraph, area, svg, morph

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STR`: series names and colours
- `N (20)`: time steps across
- `wiggle`: baseline offset that centres the stream

## Code

```html
<div class="cc"><header><h2>Time spent by format</h2><span>Hours per week, sample data</span></header><div class="sg" id="sg"><svg id="sv" viewBox="0 0 600 260" preserveAspectRatio="none" role="img" aria-label="Streamgraph of time spent by content format"></svg><span class="lb" id="lb" aria-live="polite"></span></div><div class="lg" id="lg"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.sg{position:relative;height:260px}.sg svg{width:100%;height:100%;overflow:visible}.sg path{transition:opacity .3s;stroke:#0b0d14;stroke-width:1;cursor:pointer}.sg svg.hv path:not(.on){opacity:.3}.lb{position:absolute;left:12px;top:8px;font-size:13px;color:#cfd6ea;padding:6px 10px;border-radius:8px;background:#ffffff0d;opacity:0;transition:opacity .2s}.lb.on{opacity:1}.lg{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px;font-size:12px;color:#a3abc2}.lg span{display:flex;align-items:center;gap:6px}.lg i{width:10px;height:10px;border-radius:3px;background:var(--c)}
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
const STR=[["Video", "#7c9cff"], ["Audio", "#ff8fb1"], ["Articles", "#ffc26b"], ["Courses", "#62e3b5"], ["Events", "#b38cff"]],sv=$('#sv'),lb=$('#lb');const N=20,NS='http://www.w3.org/2000/svg';let cur=null;
const P=STR.map(([n,c],i)=>{const p=document.createElementNS(NS,'path');p.setAttribute('fill',c);sv.appendChild(p);p.addEventListener('mouseenter',()=>hl(i));p.addEventListener('mouseleave',()=>hl(-1));$('#lg').insertAdjacentHTML('beforeend',`<span style="--c:${c}"><i></i>${n}</span>`);return p});
function hl(i){sv.classList.toggle('hv',i>=0);P.forEach((p,k)=>p.classList.toggle('on',k===i));lb.classList.toggle('on',i>=0);if(i>=0)lb.textContent=STR[i][0]}
function gen(){const ph=Math.random()*9;return STR.map((_,s)=>Array.from({length:N},(_,t)=>Math.max(.2,2+Math.sin(t*.45+s*1.3+ph)*1.6+Math.sin(t*.17+s+ph*2)*1.1+Math.random()*.6)))}
function shape(D){const tot=Array.from({length:N},(_,t)=>D.reduce((a,s)=>a+s[t],0)),mx=Math.max(...tot);const X=t=>t/(N-1)*600,K=240/mx;let base=tot.map(v=>130-v*K/2);return D.map(s=>{const lo=base.slice(),hi=base.map((b,t)=>b+s[t]*K);base=hi;return [lo,hi]})}
function curve(pts){let d='';pts.forEach(([x,y],i)=>{if(!i){d+=`M${x} ${y}`;return}const [px,py]=pts[i-1],mx=(px+x)/2;d+=` C${mx} ${py} ${mx} ${y} ${x} ${y}`});return d}
function render(S){S.forEach(([lo,hi],i)=>{const top=hi.map((y,t)=>[t/(N-1)*600,y]),bot=lo.map((y,t)=>[t/(N-1)*600,y]).reverse();P[i].setAttribute('d',curve(top)+' L'+curve(bot).slice(1)+'Z')})}
function next(){const D=gen(),to=shape(D),from=cur||to.map(([lo,hi])=>[lo.map(()=>130),hi.map(()=>130)]);tween(1400,k=>render(to.map(([lo,hi],i)=>[lo.map((y,t)=>lerp(from[i][0][t],y,k)),hi.map((y,t)=>lerp(from[i][1][t],y,k))])));cur=to}
next();let k=0;demo(()=>{if(k++%3===2){hl(-1);next()}else hl(Math.floor(Math.random()*STR.length))},1500);
</script>
```
