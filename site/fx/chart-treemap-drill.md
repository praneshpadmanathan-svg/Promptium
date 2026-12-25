# Zoomable Treemap (Charts & Data)

> A squarified treemap of a studio budget: choose any category and the whole map zooms so that category fills the frame, its line items growing into readable tiles, then a breadcrumb or Escape zooms back out.

Source: https://promptium-jet.vercel.app/fx/chart-treemap-drill.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-treemap-drill · Library: https://promptium-jet.vercel.app

Tags: chart, treemap, zoom, drill-down, budget

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TMD`: categories, colours and line items with values
- `zoom (.9s ease-out-expo)`: duration and curve of the drill
- `label threshold (70x34px)`: smallest tile that shows a label
- `tile gap (2px)`: space between tiles
- `shade step (14%)`: how much darker each item in a category gets

## Code

```html
<div class="cc"><header><h2>Studio budget</h2><nav class="bc" aria-label="Treemap level"><button id="up" disabled>All spending</button><span id="crumb"></span></nav></header><div class="tm" id="tm" role="group" aria-label="Budget treemap"></div><p class="sr" id="sm" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.tm{position:relative;height:clamp(120px,56vh,330px);border-radius:12px;overflow:hidden;background:#0c0f16}.lf{position:absolute;padding:8px;border:0;border-radius:6px;text-align:left;color:#0d1017;overflow:hidden;transition:left .9s cubic-bezier(.16,1,.3,1),top .9s cubic-bezier(.16,1,.3,1),width .9s cubic-bezier(.16,1,.3,1),height .9s cubic-bezier(.16,1,.3,1),opacity .6s,filter .3s}.lf:hover,.lf:focus-visible{filter:brightness(1.12)}.lf b{display:block;font:600 clamp(11px,1.9vmin,13px) -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;transition:opacity .4s}.lf.tl{padding-top:32px}.lf small{display:block;font:12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;opacity:.75;transition:opacity .4s}.lf.q b,.lf.q small{opacity:0}.cl{position:absolute;pointer-events:none;padding:6px 9px;transition:left .9s cubic-bezier(.16,1,.3,1),top .9s cubic-bezier(.16,1,.3,1),opacity .5s}.cl span{font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;text-transform:uppercase;color:#0d1017;background:#ffffffc8;padding:3px 7px;border-radius:5px}.tm.z .cl{opacity:0}.bc{display:flex;gap:6px;align-items:center;font-size:13px;color:#8b93a8}.bc button{border:0;background:none;padding:2px 0;color:#e9ecf5;text-decoration:underline;text-underline-offset:3px}.bc button[disabled]{text-decoration:none;color:#8b93a8;cursor:default}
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
const TMD=[["People", "#8fb3ff", [["Engineering", 610], ["Design", 420], ["Research", 180], ["Operations", 140]]], ["Space", "#f6c98b", [["Rent", 260], ["Utilities", 60], ["Furniture", 50]]], ["Tools", "#8fdcc1", [["Cloud", 140], ["Software", 120], ["Hardware", 90]]], ["Growth", "#f0a6ca", [["Ads", 150], ["Events", 80], ["Content", 70]]]],tm=$('#tm');let focus=-1,CR=[],LR=[];
const total=TMD.reduce((a,c)=>a+c[2].reduce((s,x)=>s+x[1],0),0);
const LF=[],CL=[];TMD.forEach(([cn,col,items],ci)=>{const c=document.createElement('div');c.className='cl';c.innerHTML=`<span>${cn}</span>`;tm.appendChild(c);CL.push(c);
 items.forEach(([n,v],k)=>{const b=document.createElement('button');b.className='lf';b.style.background=`color-mix(in srgb,${col} ${100-k*14}%,#10131b)`;b.innerHTML=`<b>${n}</b><small>$${v}k</small>`;b.setAttribute('aria-label',`${cn}, ${n}: $${v}k`);b.onclick=()=>zoom(focus===ci?-1:ci);tm.appendChild(b);LF.push({b,ci,v})})});
function squarify(items,x,y,w,h){const out=[],rest=items.slice().sort((a,b)=>b.v-a.v),tot=rest.reduce((s,i)=>s+i.v,0),sc=w*h/tot;let row=[];
 const worst=(r,len)=>{const s=r.reduce((a,i)=>a+i.v*sc,0),mx=Math.max(...r.map(i=>i.v*sc)),mn=Math.min(...r.map(i=>i.v*sc));return Math.max(len*len*mx/(s*s),s*s/(len*len*mn))};
 const lay=()=>{const s=row.reduce((a,i)=>a+i.v*sc,0);if(w>=h){const cw=s/h;let yy=y;row.forEach(i=>{const hh=i.v*sc/cw;out.push({i,x,y:yy,w:cw,h:hh});yy+=hh});x+=cw;w-=cw}else{const ch=s/w;let xx=x;row.forEach(i=>{const ww=i.v*sc/ch;out.push({i,x:xx,y,w:ww,h:ch});xx+=ww});y+=ch;h-=ch}row=[]};
 while(rest.length){const len=Math.min(w,h),it=rest[0];if(!row.length||worst(row.concat(it),len)<=worst(row,len)){row.push(it);rest.shift()}else lay()}if(row.length)lay();return out}
function layout(){const W=tm.clientWidth,H=tm.clientHeight;CR=[];LR=[];
 squarify(TMD.map((c,ci)=>({ci,v:c[2].reduce((s,x)=>s+x[1],0)})),0,0,W,H).forEach(r=>{CR[r.i.ci]=r;
  const its=LF.map((l,j)=>({j,v:l.v,ci:l.ci})).filter(l=>l.ci===r.i.ci);squarify(its,r.x,r.y,r.w,r.h).forEach(q=>LR[q.i.j]=q)});apply()}
function apply(){const W=tm.clientWidth,H=tm.clientHeight,f=focus>=0?CR[focus]:{x:0,y:0,w:W,h:H},sx=W/f.w,sy=H/f.h,M=r=>({x:(r.x-f.x)*sx,y:(r.y-f.y)*sy,w:r.w*sx,h:r.h*sy});
 LF.forEach((l,j)=>{const r=M(LR[j]),b=l.b;b.style.left=(r.x+1).toFixed(1)+'px';b.style.top=(r.y+1).toFixed(1)+'px';b.style.width=Math.max(0,r.w-2).toFixed(1)+'px';b.style.height=Math.max(0,r.h-2).toFixed(1)+'px';
  const vis=focus<0||l.ci===focus;b.style.opacity=vis?1:0;b.tabIndex=vis?0:-1;const tl=focus<0&&r.y-M(CR[l.ci]).y<4&&r.x-M(CR[l.ci]).x<4;b.classList.toggle('tl',tl);b.classList.toggle('q',r.w<70||r.h<(tl?60:34))});
 CL.forEach((c,ci)=>{const r=M(CR[ci]);c.style.left=r.x+'px';c.style.top=r.y+'px'});tm.classList.toggle('z',focus>=0);
 $('#up').disabled=focus<0;$('#crumb').textContent=focus>=0?'/ '+TMD[focus][0]:'';
 $('#sm').textContent=focus<0?'All spending, $'+total+'k: '+TMD.map(c=>c[0]+' $'+c[2].reduce((s,x)=>s+x[1],0)+'k').join(', '):TMD[focus][0]+': '+TMD[focus][2].map(x=>x[0]+' $'+x[1]+'k').join(', ')}
function zoom(ci){focus=ci;apply()}$('#up').onclick=()=>zoom(-1);addEventListener('keydown',e=>{if(e.key==='Escape')zoom(-1)});
if(RM)LF.forEach(l=>l.b.style.transition='none');layout();addEventListener('resize',layout);
const seq=[0,-1,2,-1,1,-1,3,-1];let q=0;demo(()=>zoom(seq[q++%seq.length]),2300);
</script>
```
