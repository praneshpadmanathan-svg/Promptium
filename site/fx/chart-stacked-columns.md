# Stacked Column Chart (Charts & Data)

> Quarterly stacked columns rise segment by segment from the baseline; toggling a series in the legend collapses or restores its layer and every column re-stacks smoothly around the change.

Source: https://promptium-jet.vercel.app/fx/chart-stacked-columns.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-stacked-columns · Library: https://promptium-jet.vercel.app

Tags: chart, stacked-bar, legend, toggle, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STK`: series names and colours
- `Q (8)`: number of columns
- `stagger (40ms)`: delay between columns

## Code

```html
<div class="cc"><header><h2>Revenue by stream</h2><span>$k per quarter, sample data</span></header><div class="sk" id="sk"></div><div class="lg" id="lg" role="group" aria-label="Series"></div><p class="sr" id="sm" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.sk{height:260px;display:flex;align-items:flex-end;gap:10px;padding:0 4px;border-bottom:1px solid #ffffff14;position:relative}.col{flex:1;display:flex;flex-direction:column-reverse;height:100%;position:relative}.col .sg{width:100%;background:var(--c);transition:height .7s cubic-bezier(.3,1,.3,1);transition-delay:var(--d)}.col .sg:first-child{border-radius:0 0 4px 4px}.col .sg.top{border-radius:6px 6px 0 0}.col span{position:absolute;bottom:-22px;left:0;right:0;text-align:center;font-size:11px;color:#6a7390}.col b{position:absolute;left:0;right:0;text-align:center;font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#cfd6ea;transition:bottom .7s cubic-bezier(.3,1,.3,1);transition-delay:var(--d)}.lg{display:flex;gap:8px;margin-top:34px;flex-wrap:wrap}.lg button{display:flex;align-items:center;gap:8px;border:0;border-radius:99px;padding:7px 12px;background:#ffffff0a;color:#cfd6ea;font-size:12px}.lg button i{width:10px;height:10px;border-radius:3px;background:var(--c);transition:transform .3s}.lg button[aria-pressed=false]{opacity:.45}.lg button[aria-pressed=false] i{transform:scale(.5)}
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
const STK=[["Product", "#7c9cff"], ["Services", "#62e3b5"], ["Licensing", "#ffc26b"]],sk=$('#sk'),lg=$('#lg');const Q=8;let D=[],on=STK.map(()=>true);
const cols=Array.from({length:Q},(_,q)=>{const c=document.createElement('div');c.className='col';c.style.setProperty('--d',q*40+'ms');c.innerHTML=STK.map(([n,col])=>`<i class="sg" style="--c:${col};height:0"></i>`).join('')+`<b></b><span>Q${q%4+1} '${26+Math.floor(q/4)}</span>`;sk.appendChild(c);return c});
STK.forEach(([n,c],i)=>{const b=document.createElement('button');b.style.setProperty('--c',c);b.setAttribute('aria-pressed','true');b.innerHTML=`<i></i>${n}`;b.onclick=()=>{on[i]=!on[i];b.setAttribute('aria-pressed',on[i]);draw()};lg.appendChild(b)});
function gen(){D=Array.from({length:Q},(_,q)=>STK.map((_,s)=>Math.round((40+q*8)*(1-s*.3)*(.7+Math.random()*.5))))}
function draw(){const tot=D.map(r=>r.reduce((a,v,s)=>a+(on[s]?v:0),0)),mx=Math.max(1,...D.map(r=>r.reduce((a,v)=>a+v,0)));cols.forEach((c,q)=>{const S=$$('.sg',c);let last=-1;S.forEach((e,s)=>{const h=on[s]?D[q][s]/mx*88:0;e.style.height=h+'%';e.classList.remove('top');if(h>0)last=s});if(last>=0)S[last].classList.add('top');$('b',c).style.bottom=(tot[q]/mx*88+2)+'%';$('b',c).textContent=tot[q]});$('#sm').textContent='Totals: '+tot.join(', ')}
function reset(){cols.forEach(c=>$$('.sg',c).forEach(e=>e.style.height=0));cols.forEach(c=>$('b',c).style.bottom='0');gen();setTimeout(draw,RM?0:60)}
reset();let k=0;demo(()=>{const s=k++%5;if(s<3){const i=s%STK.length;$$('button',lg)[i].click()}else if(s===3){on=on.map(()=>true);$$('button',lg).forEach(b=>b.setAttribute('aria-pressed','true'));draw()}else reset()},1500);
</script>
```
