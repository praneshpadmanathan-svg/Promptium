# Bubble Scatter Plot (Charts & Data)

> A scatter plot of fictional teams where bubble size is headcount; bubbles float into position with springy easing, glide to new coordinates when the metric changes and lift with a tooltip on hover.

Source: https://promptium-jet.vercel.app/fx/chart-bubble-scatter.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-bubble-scatter · Library: https://promptium-jet.vercel.app

Tags: chart, scatter, bubble, svg, tooltip

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N (14)`: number of bubbles
- `METRICS`: x-axis options you can switch between
- `radius scale`: sqrt of headcount

## Code

```html
<div class="cc"><header><h2>Team health</h2><span>Satisfaction vs. metric, sample data</span></header><div class="bs" id="bs"><svg id="sv" viewBox="0 0 640 290" role="img" aria-label="Bubble chart of teams"><g class="ax" id="ax"></g><g id="bb"></g></svg><div class="tp" id="tp"></div></div><div class="sw" id="sw" role="group" aria-label="X axis metric"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.bs{position:relative}.bs svg{width:100%;height:290px;overflow:visible}.bs .ax line{stroke:#ffffff14}.bs .ax text{fill:#6a7390;font:11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif}.bs circle{fill-opacity:.7;stroke-width:1.5;transition:fill-opacity .2s;cursor:pointer}.bs circle:hover,.bs circle.on{fill-opacity:1}.tp{position:absolute;padding:8px 10px;border-radius:10px;background:#1b2030;font-size:12px;pointer-events:none;opacity:0;transform:translate(-50%,-120%);transition:opacity .15s;white-space:nowrap}.tp.on{opacity:1}.tp b{display:block;font-size:13px}.sw{display:flex;gap:6px;margin-top:6px}.sw button{border:0;border-radius:99px;padding:7px 12px;background:#ffffff0a;color:#cfd6ea;font-size:12px}.sw button[aria-pressed=true]{background:#eef0f6;color:#11141d}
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
const NS='http://www.w3.org/2000/svg',tp=$('#tp');const N=14,METRICS=['Velocity','Tenure','Meetings'],COL=['#7c9cff','#62e3b5','#ffc26b','#ff8fb1','#b38cff'];const PAD=40,W=640,H=290;let m=0;
const T=Array.from({length:N},(_,i)=>({n:['Atlas','Beacon','Cinder','Delta','Ember','Fable','Grove','Harbor','Iris','Juniper','Kite','Lumen','Moss','Nova'][i],hc:4+Math.round(Math.random()*36),y:30+Math.random()*65,x:METRICS.map(()=>10+Math.random()*85),c:COL[i%COL.length],cx:W/2,cy:H/2,r:0}));
$('#ax').innerHTML=[0,25,50,75,100].map(v=>{const y=H-PAD-v/100*(H-PAD*1.6);return `<line x1="${PAD}" x2="${W-10}" y1="${y}" y2="${y}"/><text x="4" y="${y+4}">${v}</text>`}).join('')+'<text id="xl" x="'+(W/2)+'" y="'+(H-6)+'" text-anchor="middle"></text>';
const C=T.map((t,i)=>{const c=document.createElementNS(NS,'circle');c.setAttribute('fill',t.c);c.setAttribute('stroke',t.c);c.setAttribute('tabindex','0');c.setAttribute('aria-label',`${t.n}: ${t.hc} people`);$('#bb').appendChild(c);const sh=()=>{tp.innerHTML=`<b>${t.n}</b>${t.hc} people · ${Math.round(t.y)} satisfaction`;const r=$('#sv').getBoundingClientRect();tp.style.left=(t.cx/W*r.width)+'px';tp.style.top=((t.cy-t.r)/H*r.height)+'px';tp.classList.add('on');c.classList.add('on')},hd=()=>{tp.classList.remove('on');c.classList.remove('on')};c.addEventListener('mouseenter',sh);c.addEventListener('focus',sh);c.addEventListener('mouseleave',hd);c.addEventListener('blur',hd);t.sh=sh;t.hd=hd;return c});
function render(){T.forEach((t,i)=>{C[i].setAttribute('cx',t.cx.toFixed(1));C[i].setAttribute('cy',t.cy.toFixed(1));C[i].setAttribute('r',Math.max(0,t.r).toFixed(1))})}
function go(k){m=k;$('#xl').textContent=METRICS[m]+' (index)';$$('button',$('#sw')).forEach((b,j)=>b.setAttribute('aria-pressed',j===m));const from=T.map(t=>[t.cx,t.cy,t.r]);tween(1000,e=>{T.forEach((t,i)=>{const tx=PAD+t.x[m]/100*(W-PAD-20),ty=H-PAD-t.y/100*(H-PAD*1.6),tr=Math.sqrt(t.hc)*3.2;const s=e+Math.sin(e*Math.PI)*.08;t.cx=lerp(from[i][0],tx,s);t.cy=lerp(from[i][1],ty,s);t.r=lerp(from[i][2],tr,e)});render()})}
METRICS.forEach((n,i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>go(i);$('#sw').appendChild(b)});go(0);
let k=0;demo(()=>{const s=k++%4;if(s===3){T.forEach(t=>t.hd());go((m+1)%METRICS.length)}else{T.forEach(t=>t.hd());T[Math.floor(Math.random()*N)].sh()}},1400);
</script>
```
