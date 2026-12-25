# Settling Beeswarm (Charts & Data)

> One dot per request drops into a beeswarm and jostles into place with light collision physics, so you can see the shape of each region's response times; switch between one combined swarm and three regional rows and every dot travels to its new home.

Source: https://promptium-jet.vercel.app/fx/chart-beeswarm-settle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-beeswarm-settle · Library: https://promptium-jet.vercel.app

Tags: chart, beeswarm, distribution, physics, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `GROUPS`: region names, colours, mean and spread of the sample
- `PER (60)`: dots per region
- `pull x / y (.09 / .03)`: how hard dots chase their value and their row
- `damping (.8)`: how quickly the swarm calms
- `collision passes (2)`: how strictly dots avoid overlap

## Code

```html
<div class="cc"><header><h2>Response times</h2><div class="seg" id="sg" role="group" aria-label="Grouping"><button aria-pressed="false">Combined</button><button aria-pressed="true">By region</button></div></header><div class="bw"><canvas id="cv" role="img" aria-label="Beeswarm of response times by region, sample data"></canvas></div><div class="ft"><span id="tip">Point at a dot for its value</span><span>milliseconds · sample data</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.bw canvas{display:block;width:100%;height:clamp(120px,52vh,310px);touch-action:none}.ft{display:flex;justify-content:space-between;align-items:center;margin-top:8px;font-size:12px;color:#8b93a8}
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
const GROUPS=[['North','#8fb3ff',120,28],['Central','#8fdcc1',165,40],['South','#f0a6ca',210,55]],PER=60,cv=$('#cv'),g=cv.getContext('2d');let dpr=1,W=0,H=0,split=true,hov=-1;
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',size);
const nrm=()=>{let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
let P=[];function sample(){P=[];GROUPS.forEach(([n,c,m,s],gi)=>{for(let i=0;i<PER;i++){const v=clamp(m+nrm()*s,40,380);P.push({gi,v,x:W*(.1+Math.random()*.8),y:-20-Math.random()*H,vx:0,vy:0})}})}sample();
const L=70,X=v=>L+(v-40)/(380-40)*(W-L-14),rowY=gi=>split?24+(gi+.5)*(H-48)/3:H/2-10;
$$('#sg button').forEach((b,i)=>b.onclick=()=>{$$('#sg button').forEach((x,j)=>x.setAttribute('aria-pressed',i===j));split=!!i});
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;let b=-1,bd=196;P.forEach((p,i)=>{const d=(p.x-mx)**2+(p.y-my)**2;if(d<bd){bd=d;b=i}});hov=b});cv.addEventListener('pointerleave',()=>hov=-1);
loop(()=>{const r=clamp(W/150,2.4,4.6),D2=(r*2+1)**2;
 const iters=RM?40:1;for(let it=0;it<iters;it++){P.forEach(p=>{p.vx+=(X(p.v)-p.x)*.09;p.vy+=(rowY(p.gi)-p.y)*.03;p.vx*=.8;p.vy*=.8;p.x+=p.vx;p.y+=p.vy});
 for(let pass=0;pass<2;pass++)for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j],dx=b.x-a.x,dy=b.y-a.y,d2=dx*dx+dy*dy;if(d2<D2&&d2>1e-6){const d=Math.sqrt(d2),o=(r*2+1-d)/2,ux=dx/d,uy=dy/d;a.x-=ux*o*.3;b.x+=ux*o*.3;a.y-=uy*o;b.y+=uy*o}}}
 g.clearRect(0,0,W,H);g.font='11px ui-monospace,monospace';g.fillStyle='#6f7890';g.strokeStyle='#ffffff10';
 for(let v=50;v<=350;v+=50){const x=Math.round(X(v))+.5;g.beginPath();g.moveTo(x,8);g.lineTo(x,H-18);g.stroke();g.fillText(v,x-10,H-4)}
 g.font='12px system-ui,sans-serif';GROUPS.forEach(([n,c,m],gi)=>{const y=rowY(gi);if(split){g.fillStyle='#cfd5e4';g.fillText(n,4,y+4)}
  const vs=P.filter(p=>p.gi===gi).map(p=>p.v).sort((a,b)=>a-b),md=vs[vs.length>>1];if(split){g.strokeStyle=c;g.globalAlpha=.6;g.beginPath();g.moveTo(X(md),y-(H-48)/6+6);g.lineTo(X(md),y+(H-48)/6-6);g.stroke();g.globalAlpha=1}});
 if(!split){g.fillStyle='#cfd5e4';g.fillText('All',4,H/2-6)}
 P.forEach((p,i)=>{g.fillStyle=GROUPS[p.gi][1];g.globalAlpha=hov>=0&&i!==hov?.55:.95;g.beginPath();g.arc(p.x,p.y,i===hov?r+2:r,0,7);g.fill()});g.globalAlpha=1;
 if(hov>=0){const p=P[hov];g.strokeStyle='#fff';g.lineWidth=1.5;g.beginPath();g.arc(p.x,p.y,r+3.5,0,7);g.stroke();g.lineWidth=1;$('#tip').textContent=GROUPS[p.gi][0]+': '+Math.round(p.v)+' ms'}});
let k=0;demo(()=>{k++;if(k%3===0){$$('#sg button')[split?0:1].click()}else if(k%7===0)sample();else{hov=Math.floor(Math.random()*P.length)}},1800);_stop.push(()=>hov=-1);
</script>
```
