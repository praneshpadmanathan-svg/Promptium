# Sankey Flow Diagram (Charts & Data)

> A three-stage Sankey diagram of visitors flowing from traffic sources through landing pages to outcomes: ribbons draw in stage by stage, and pointing at any node or ribbon isolates its whole path while the rest recede.

Source: https://promptium-jet.vercel.app/fx/chart-sankey-flow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-sankey-flow · Library: https://promptium-jet.vercel.app

Tags: chart, sankey, flow, svg, funnel

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SK_NODES`: label, column and colour of each node
- `SK_LINKS`: source, target and value of each ribbon
- `node gap (12)`: vertical space between nodes in a column
- `curvature (.5)`: how far the ribbon control points sit between columns
- `draw-in (stagger 220ms per column)`: entrance pacing

## Code

```html
<div class="cc"><header><h2>Where visitors go</h2><span>Sessions, last 30 days · sample data</span></header><svg class="sk" id="sv" viewBox="0 0 680 320" role="img" aria-labelledby="sks"><title id="sks"></title><g id="g"></g></svg></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.sk path.l{fill:none;stroke-opacity:.34;transition:stroke-opacity .45s,opacity .45s}.sk path.l.on{stroke-opacity:.72}.sk .dim path.l:not(.on){stroke-opacity:.08}.sk rect{transition:opacity .45s}.sk .dim rect:not(.on){opacity:.3}.sk text{font:12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;fill:#dfe3ee;paint-order:stroke;stroke:#10131b;stroke-width:4px;stroke-linejoin:round}.sk text tspan{fill:#8b93a8;font-size:11px}.sk .dim text:not(.on){opacity:.35}.sk path.l{stroke-dasharray:1;stroke-dashoffset:1;animation:dr 1.1s cubic-bezier(.16,1,.3,1) forwards;animation-delay:var(--d)}@keyframes dr{to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){.sk path.l{stroke-dashoffset:0}}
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
const NODES=[["Search", 0, "#8fb3ff"], ["Paid", 0, "#f0a6ca"], ["Referral", 0, "#f6c98b"], ["Social", 0, "#8fdcc1"], ["Home", 1, "#c9ced9"], ["Pricing", 1, "#c9ced9"], ["Docs", 1, "#c9ced9"], ["Trial", 2, "#7fe0b0"], ["Signup", 2, "#9fd0ff"], ["Left", 2, "#6b7285"]],LINKS=[[0, 4, 200], [0, 6, 140], [0, 5, 80], [1, 5, 160], [1, 4, 100], [2, 4, 90], [2, 6, 70], [3, 4, 110], [3, 5, 30], [4, 7, 140], [4, 9, 360], [5, 7, 120], [5, 8, 110], [5, 9, 40], [6, 7, 60], [6, 8, 30], [6, 9, 120]];const W=680,H=320,NW=12,GAP=12,PAD=8,COLX=[110,334,558];
const nd=NODES.map(([n,c,col],i)=>({i,n,c,col,in:0,out:0,v:0}));LINKS.forEach(([s,t,v])=>{nd[s].out+=v;nd[t].in+=v});nd.forEach(d=>d.v=Math.max(d.in,d.out));
const cols=[0,1,2].map(c=>nd.filter(d=>d.c===c));const k=Math.min(...cols.map(cs=>(H-2*PAD-GAP*(cs.length-1))/cs.reduce((a,d)=>a+d.v,0)));
cols.forEach(cs=>{const tot=cs.reduce((a,d)=>a+d.v*k,0)+GAP*(cs.length-1);let y=(H-tot)/2;cs.forEach(d=>{d.x=COLX[d.c];d.y=y;d.h=d.v*k;d.so=0;d.ti=0;y+=d.h+GAP})});
const L=LINKS.map(([s,t,v])=>({s:nd[s],t:nd[t],v,w:v*k}));
L.slice().sort((a,b)=>a.t.y-b.t.y).forEach(l=>{l.y0=l.s.y+l.s.so+l.w/2;l.s.so+=l.w});L.slice().sort((a,b)=>a.s.y-b.s.y).forEach(l=>{l.y1=l.t.y+l.t.ti+l.w/2;l.t.ti+=l.w});
let h='';L.forEach((l,i)=>{const x0=l.s.x+NW,x1=l.t.x,xm=(x0+x1)/2;h+=`<path class="l" data-i="${i}" pathLength="1" style="--d:${(l.s.c*220+i*18)}ms" stroke="${l.s.c===0?l.s.col:l.t.col}" stroke-width="${l.w.toFixed(2)}" d="M${x0} ${l.y0.toFixed(1)}C${xm} ${l.y0.toFixed(1)} ${xm} ${l.y1.toFixed(1)} ${x1} ${l.y1.toFixed(1)}"><title>${l.s.n} to ${l.t.n}: ${l.v}</title></path>`});
nd.forEach(d=>{h+=`<rect data-n="${d.i}" x="${d.x}" y="${d.y.toFixed(1)}" width="${NW}" height="${d.h.toFixed(1)}" rx="3" fill="${d.col}" tabindex="0" aria-label="${d.n}: ${d.v}"/>`;
 const lx=d.c===2?d.x+NW+8:d.c===0?d.x-8:d.x+NW+8,an=d.c===0?'end':'start';h+=`<text data-t="${d.i}" x="${lx}" y="${(d.y+d.h/2+4).toFixed(1)}" text-anchor="${an}">${d.n} <tspan>${d.v}</tspan></text>`});
const g=$('#g');g.innerHTML=h;$('#sks').textContent='Sankey: '+L.map(l=>l.s.n+' to '+l.t.n+' '+l.v).join(', ');
const P=$$('path.l',g),R=$$('rect',g),T=$$('text',g);
function focusSet(links,nodes){g.classList.toggle('dim',!!links);P.forEach((p,i)=>p.classList.toggle('on',!!links&&links.has(i)));R.forEach((r,i)=>r.classList.toggle('on',!!nodes&&nodes.has(i)));T.forEach((t,i)=>t.classList.toggle('on',!!nodes&&nodes.has(i)))}
function pathOf(n){const ls=new Set(),ns=new Set([n]);const walk=(id,dir)=>L.forEach((l,i)=>{if(dir>0&&l.s.i===id){ls.add(i);ns.add(l.t.i);walk(l.t.i,1)}if(dir<0&&l.t.i===id){ls.add(i);ns.add(l.s.i);walk(l.s.i,-1)}});walk(n,1);walk(n,-1);return[ls,ns]}
function linkPath(i){const l=L[i],[a,an]=pathOf(l.s.i),[b,bn]=pathOf(l.t.i);const ls=new Set([i]),ns=new Set([l.s.i,l.t.i]);
 L.forEach((m,j)=>{if(m.t.i===l.s.i&&l.s.c===1)ls.add(j),ns.add(m.s.i);if(m.s.i===l.t.i&&l.t.c===1)ls.add(j),ns.add(m.t.i)});return[ls,ns]}
R.forEach((r,i)=>{const on=()=>focusSet(...pathOf(i));r.addEventListener('pointerenter',on);r.addEventListener('focus',on);r.addEventListener('pointerleave',()=>focusSet());r.addEventListener('blur',()=>focusSet())});
P.forEach((p,i)=>{p.addEventListener('pointerenter',()=>focusSet(...linkPath(i)));p.addEventListener('pointerleave',()=>focusSet())});
const seq=[0,1,5,7,9,2,6,3,-1];let q=0;later(()=>demo(()=>{const n=seq[q++%seq.length];n<0?focusSet():focusSet(...pathOf(n))},1700),1600);
</script>
```
