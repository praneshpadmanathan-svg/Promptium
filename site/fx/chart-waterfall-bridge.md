# Waterfall Bridge Chart (Charts & Data)

> A waterfall chart that walks from an opening total to a closing total: each change drops in from its predecessor's level as a green rise or red fall, joined by dashed connector lines.

Source: https://promptium-jet.vercel.app/fx/chart-waterfall-bridge.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-waterfall-bridge · Library: https://promptium-jet.vercel.app

Tags: chart, waterfall, finance, svg, sequence

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WAT`: label, change and type (total or delta)
- `stagger (260ms)`: time between bars
- `colours`: rise, fall and total fills

## Code

```html
<div class="cc"><header><h2>Recurring revenue bridge</h2><span>$k, sample data</span></header><div class="wf"><svg id="sv" viewBox="0 0 640 280" role="img" aria-labelledby="wsum"><title id="wsum"></title><g id="g"></g></svg></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.wf svg{width:100%;height:auto;overflow:visible}.wf text{font:11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#8d95ad;text-anchor:middle}.wf .vl{font:700 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:#eef0f6}.wf .cn{stroke:#ffffff40;stroke-dasharray:3 3}.wf .ax{stroke:#ffffff14}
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
const WAT=[["Opening", 120, "t"], ["New sales", 64, "d"], ["Upgrades", 28, "d"], ["Refunds", -18, "d"], ["Churn", -36, "d"], ["Expansion", 22, "d"], ["Closing", 0, "t"]],g=$('#g');const W=640,H=280,PAD=30,BW=(W-PAD)/WAT.length;let D=WAT.map(w=>w.slice());
async function run(){g.innerHTML=`<line class="ax" x1="${PAD}" x2="${W}" y1="${H-40}" y2="${H-40}"/>`;let acc=0;const steps=D.map(([n,v,t])=>{let a,b;if(t==='t'){if(n==='Closing')v=acc;a=0;b=v;acc=v}else{a=acc;b=acc+v;acc=b}return{n,v,t,a,b}});
 const mx=Math.max(...steps.map(s=>Math.max(s.a,s.b)))*1.12,Y=v=>H-40-v/mx*(H-70);$('#wsum').textContent=steps.map(s=>s.n+' '+(s.t==='t'?s.b:(s.v>0?'+':'')+s.v)).join(', ');
 for(let i=0;i<steps.length;i++){const s=steps[i],x=PAD+i*BW+BW*.18,w=BW*.64,col=s.t==='t'?'#7c9cff':s.v>=0?'#62e3b5':'#ff6b81';const top=Y(Math.max(s.a,s.b)),bot=Y(Math.min(s.a,s.b));
  g.insertAdjacentHTML('beforeend',`<text x="${x+w/2}" y="${H-22}">${s.n}</text>`);const r=document.createElementNS('http://www.w3.org/2000/svg','rect');r.setAttribute('x',x);r.setAttribute('width',w);r.setAttribute('rx',4);r.setAttribute('fill',col);g.appendChild(r);
  const lab=document.createElementNS('http://www.w3.org/2000/svg','text');lab.setAttribute('class','vl');lab.setAttribute('x',x+w/2);lab.setAttribute('y',top-8);lab.textContent=s.t==='t'?s.b:(s.v>0?'+':'')+s.v;lab.style.opacity=0;g.appendChild(lab);
  const start=s.t==='t'?Y(0):Y(s.a);await tween(RM?0:340,k=>{const y0=lerp(start,top,k),y1=lerp(start,bot,k);r.setAttribute('y',Math.min(y0,y1));r.setAttribute('height',Math.max(.5,Math.abs(y1-y0)));lab.style.opacity=k});
  if(i<steps.length-1)g.insertAdjacentHTML('beforeend',`<line class="cn" x1="${x+w}" x2="${x+BW}" y1="${Y(s.b)}" y2="${Y(s.b)}"/>`)}}
run();demo(()=>{D=WAT.map(([n,v,t])=>[n,t==='t'?Math.round(v*(.85+Math.random()*.3)):Math.round(v*(.5+Math.random()))||5,t]);run()},4800);
</script>
```
