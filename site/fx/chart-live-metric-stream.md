# Live Metric Stream (Charts & Data)

> A streaming line chart for a server metric that scrolls continuously as new samples arrive, with a glowing head dot, a value flag pinned to the right edge and a threshold band that tints breaches.

Source: https://promptium-jet.vercel.app/fx/chart-live-metric-stream.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-live-metric-stream · Library: https://promptium-jet.vercel.app

Tags: chart, realtime, streaming, canvas, monitoring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WINDOW (120)`: samples visible
- `RATE (8/s)`: new samples per second
- `THRESH (780)`: alert line value

## Code

```html
<div class="cc"><header><h2>Requests per second</h2><span><i style="display:inline-block;width:8px;height:8px;border-radius:50%;background:#62e3b5;margin-right:6px;animation:none"></i>Live, simulated</span></header><div class="lv" id="lv"><canvas id="cv" aria-hidden="true"></canvas><span class="fl" id="fl">0</span></div><div class="st"><div>Now<b id="sn" aria-live="off">0</b></div><div>Average<b id="sa">0</b></div><div>Peak<b id="sp">0</b></div></div><p class="sr" id="sr" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.lv{position:relative;height:260px;border-radius:14px;overflow:hidden;background:linear-gradient(#0f1320,#0c0f18)}.lv canvas{width:100%;height:100%;display:block}.fl{position:absolute;right:8px;padding:4px 8px;border-radius:6px;background:#62e3b5;color:#08110d;font:700 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;transform:translateY(-50%);transition:background .3s}.fl.hot{background:#ff6b81;color:#fff}.st{display:flex;gap:18px;margin-top:12px;font-size:12px;color:#8d95ad}.st b{display:block;font:700 16px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#eef0f6}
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
const lv=$('#lv'),cv=$('#cv'),g=cv.getContext('2d'),fl=$('#fl');const WINDOW=120,RATE=8,THRESH=780,MAX=1000;let W,H,dpr,S=[],v=520,acc=0,last=0,off=0,peak=0,tick=0;
for(let i=0;i<WINDOW;i++){v=clamp(v+(Math.random()-.5)*60,200,950);S.push(v)}
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=lv.getBoundingClientRect();W=cv.width=Math.max(1,r.width*dpr);H=cv.height=Math.max(1,r.height*dpr)}size();addEventListener('resize',size);
const yv=x=>H-(x/MAX)*H*.9-H*.05;
function draw(){g.clearRect(0,0,W,H);const ty=yv(THRESH);g.fillStyle='rgba(255,107,129,.06)';g.fillRect(0,0,W,ty);g.strokeStyle='rgba(255,107,129,.45)';g.setLineDash([4*dpr,5*dpr]);g.lineWidth=dpr;g.beginPath();g.moveTo(0,ty);g.lineTo(W,ty);g.stroke();g.setLineDash([]);
 g.strokeStyle='rgba(255,255,255,.05)';for(let i=1;i<4;i++){g.beginPath();g.moveTo(0,H*i/4);g.lineTo(W,H*i/4);g.stroke()}
 const step=(W-60*dpr)/(WINDOW-1),x0=-off*step;const pts=S.map((s,i)=>[x0+i*step,yv(s)]);
 const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(98,227,181,.28)');gr.addColorStop(1,'rgba(98,227,181,0)');g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.lineTo(pts[pts.length-1][0],H);g.lineTo(pts[0][0],H);g.fillStyle=gr;g.fill();
 g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.strokeStyle='#62e3b5';g.lineWidth=2*dpr;g.lineJoin='round';g.stroke();
 const [hx,hy]=pts[pts.length-1];const hot=S[S.length-1]>THRESH;g.fillStyle=hot?'#ff6b81':'#62e3b5';g.shadowColor=g.fillStyle;g.shadowBlur=14*dpr;g.beginPath();g.arc(hx,hy,4.5*dpr,0,7);g.fill();g.shadowBlur=0;fl.style.top=hy/dpr+'px';fl.textContent=Math.round(S[S.length-1]);fl.classList.toggle('hot',hot)}
function push(){v=clamp(v+(Math.random()-.5)*90+(Math.random()<.03?240:0),150,980);S.push(v);S.shift();peak=Math.max(peak,v);$('#sn').textContent=Math.round(v);$('#sa').textContent=Math.round(S.reduce((a,b)=>a+b,0)/S.length);$('#sp').textContent=Math.round(peak);if(++tick%40===0)$('#sr').textContent='Current '+Math.round(v)+' requests per second'}
function loop(n){const dt=Math.min(.2,(n-(last||n))/1000);last=n;if(!RM){acc+=dt*RATE;while(acc>=1){acc--;push()}off=acc}else{acc+=dt*RATE;if(acc>=4){acc=0;push()}off=0}draw();requestAnimationFrame(loop)}requestAnimationFrame(loop);
</script>
```
