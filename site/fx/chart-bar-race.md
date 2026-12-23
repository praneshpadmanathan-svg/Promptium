# Bar Chart Race (Charts & Data)

> Horizontal bars for seven fictional towns grow year by year and overtake each other, sliding smoothly into their new rank while values count up and a large year label ticks behind them.

Source: https://promptium-jet.vercel.app/fx/chart-bar-race.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-bar-race · Library: https://promptium-jet.vercel.app

Tags: chart, bar-race, ranking, animation, data

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RACE`: series names and colours
- `STEP (1400ms)`: time per year
- `TOP (6)`: bars shown at once

## Code

```html
<div class="cc"><header><h2>Population by town</h2><span>Thousands, sample data</span></header><div class="rc" id="rc"><span class="yr" id="yr" aria-hidden="true"></span></div><p class="sr" id="sm" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.rc{position:relative;height:300px}.br{position:absolute;left:0;right:0;height:38px;display:flex;align-items:center;transition:transform .9s cubic-bezier(.4,0,.2,1),opacity .6s}.br .lb{width:110px;flex:none;font-size:13px;color:#cfd6ea;text-align:right;padding-right:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.br .tr{flex:1;position:relative;height:28px}.br i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:linear-gradient(90deg,var(--c),color-mix(in srgb,var(--c) 70%,#fff));transition:width .9s cubic-bezier(.4,0,.2,1)}.br b{position:absolute;top:5px;font:600 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#eef0f6;transition:left .9s cubic-bezier(.4,0,.2,1);padding-left:8px}.yr{position:absolute;right:6px;bottom:0;font:800 64px/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#ffffff10;letter-spacing:-.04em}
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
const RACE=[["Port Ellis", "#7c9cff"], ["Marrowvale", "#ff8fb1"], ["Kestrel Bay", "#ffc26b"], ["Underhill", "#62e3b5"], ["Saltmere", "#b38cff"], ["Brightwater", "#7fe0ff"], ["Ashby Cross", "#ff9a5a"]],rc=$('#rc'),yr=$('#yr');const STEP=1400,TOP=6;let year=1990,V=RACE.map(()=>20+Math.random()*30),shown=V.slice();
const B=RACE.map(([n,c])=>{const e=document.createElement('div');e.className='br';e.style.setProperty('--c',c);e.innerHTML=`<span class="lb">${n}</span><span class="tr"><i></i><b></b></span>`;rc.appendChild(e);return e});
function draw(){const ord=V.map((v,i)=>[v,i]).sort((a,b)=>b[0]-a[0]);const mx=ord[0][0];ord.forEach(([v,i],r)=>{const e=B[i];e.style.transform=`translateY(${r*44}px)`;e.style.opacity=r<TOP?1:0;const w=v/mx*80;$('i',e).style.width=w+'%';$('b',e).style.left=w+'%'});yr.textContent=year;
 const from=shown.slice();tween(900,k=>{shown=from.map((f,i)=>lerp(f,V[i],k));B.forEach((e,i)=>$('b',e).textContent=shown[i].toFixed(0))});$('#sm').textContent=year+': '+ord.slice(0,3).map(([v,i])=>RACE[i][0]+' '+v.toFixed(0)).join(', ')}
function step(){year=year>=2030?1990:year+5;if(year===1990)V=RACE.map(()=>20+Math.random()*30);else V=V.map(v=>v*(1+(Math.random()*.45-.05)));draw()}
if(RM)B.forEach(e=>{e.style.transition='none';$('i',e).style.transition='none'});draw();demo(step,STEP);
</script>
```
