# Live Candlestick Chart (Charts & Data)

> A canvas candlestick chart that ticks in real time: the newest candle breathes as the price moves, a fresh one opens every few seconds, the scale glides to fit and a crosshair reads out open, high, low and close.

Source: https://promptium-jet.vercel.app/fx/chart-candlestick-live.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-candlestick-live · Library: https://promptium-jet.vercel.app

Tags: chart, candlestick, finance, canvas, realtime

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N (42)`: candles on screen
- `TICK (240ms) / PER (14 ticks)`: update rate and ticks per candle
- `vol (.9)`: size of each random step
- `up / down colours`: #4fd1a5 and #ff7a8a
- `scale glide (.08)`: how quickly the y-axis follows the range

## Code

```html
<div class="cc"><header><div><h2>Index NX-40</h2><span class="px" id="px"></span></div><span>Sample feed · 5s candles</span></header><div class="wrap"><canvas id="cv" role="img" aria-label="Live candlestick chart of sample prices"></canvas></div><div class="ohlc" id="oh" aria-live="off"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.wrap{position:relative}.wrap canvas{display:block;width:100%;height:clamp(120px,52vh,320px);touch-action:none;cursor:crosshair}.ohlc{display:flex;gap:12px;font:12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#8b93a8;margin-top:8px;flex-wrap:wrap}.ohlc b{color:#e9ecf5;font-weight:500}.px{font:500 clamp(18px,4vmin,26px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:-.02em}.px small{font-size:.5em;margin-left:8px}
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
const cv=$('#cv'),g=cv.getContext('2d'),N=42,PER=14;let dpr=1,W=0,H=0;
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',size);
let price=1840,C=[],tick=0;function rnd(){return(Math.random()+Math.random()+Math.random()-1.5)}
for(let i=0;i<N;i++){const o=price;let h=o,l=o;for(let j=0;j<PER;j++){price+=rnd()*.9*3+(Math.sin(i/7)*.4);h=Math.max(h,price);l=Math.min(l,price)}C.push({o,h,l,c:price,v:20+Math.random()*60})}
let lo=Math.min(...C.map(c=>c.l)),hi=Math.max(...C.map(c=>c.h)),hov=-1;
function step(){const c=C[C.length-1];price+=rnd()*.9*3;c.c=price;c.h=Math.max(c.h,price);c.l=Math.min(c.l,price);c.v+=Math.random()*4;if(++tick%PER===0){C.push({o:price,h:price,l:price,c:price,v:4});if(C.length>N)C.shift()}}
setInterval(()=>{if(!document.hidden)step()},240);
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();hov=clamp(Math.floor((e.clientX-r.left)/(r.width-56)*N),0,C.length-1)});cv.addEventListener('pointerleave',()=>hov=-1);
const UP='#4fd1a5',DN='#ff7a8a';let shown=-2;
loop(()=>{const tl=Math.min(...C.map(c=>c.l)),th=Math.max(...C.map(c=>c.h)),pad=(th-tl)*.12+1;lo=lerp(lo,tl-pad,RM?1:.08);hi=lerp(hi,th+pad,RM?1:.08);
 const PW=W-56,VH=H*.16,CH=H-VH-6,Y=v=>(hi-v)/(hi-lo)*CH,bw=PW/N;g.clearRect(0,0,W,H);
 g.strokeStyle='#ffffff0d';g.fillStyle='#6f7890';g.font='11px ui-monospace,monospace';g.lineWidth=1;const raw=(hi-lo)/4,mag=Math.pow(10,Math.floor(Math.log10(raw))),nn=raw/mag,stp=(nn<1.5?1:nn<3.5?2:nn<7.5?5:10)*mag;
 for(let v=Math.ceil(lo/stp)*stp;v<hi;v+=stp){const y=Math.round(Y(v))+.5;g.beginPath();g.moveTo(0,y);g.lineTo(PW,y);g.stroke();g.fillText(v.toFixed(0),PW+8,y+4)}
 const vm=Math.max(...C.map(c=>c.v));C.forEach((c,i)=>{const x=i*bw+bw/2,up=c.c>=c.o;g.fillStyle=up?UP:DN;g.strokeStyle=g.fillStyle;g.globalAlpha=hov>=0&&hov!==i?.45:1;
  g.beginPath();g.moveTo(Math.round(x)+.5,Y(c.h));g.lineTo(Math.round(x)+.5,Y(c.l));g.stroke();const y0=Y(Math.max(c.o,c.c)),y1=Y(Math.min(c.o,c.c));g.fillRect(x-bw*.32,y0,bw*.64,Math.max(1,y1-y0));
  g.globalAlpha=(hov>=0&&hov!==i?.2:.35);g.fillRect(x-bw*.32,H-c.v/vm*VH,bw*.64,c.v/vm*VH)});g.globalAlpha=1;
 const last=C[C.length-1],ly=Y(last.c);g.setLineDash([3,4]);g.strokeStyle='#ffffff55';g.beginPath();g.moveTo(0,ly);g.lineTo(PW,ly);g.stroke();g.setLineDash([]);
 g.fillStyle=last.c>=last.o?UP:DN;g.beginPath();g.roundRect?g.roundRect(PW+2,ly-10,54,20,5):g.rect(PW+2,ly-10,54,20);g.fill();g.fillStyle='#0b0d12';g.fillText(last.c.toFixed(1),PW+7,ly+4);
 if(hov>=0){const x=hov*bw+bw/2;g.strokeStyle='#ffffff40';g.beginPath();g.moveTo(Math.round(x)+.5,0);g.lineTo(Math.round(x)+.5,H);g.stroke()}
 const sel=hov>=0?hov:C.length-1;if(sel!==shown||tick%4===0){shown=sel;const c=C[sel],f=v=>v.toFixed(1);$('#oh').innerHTML=`O <b>${f(c.o)}</b> H <b>${f(c.h)}</b> L <b>${f(c.l)}</b> C <b>${f(c.c)}</b>`;
  const ch=last.c-C[0].o;$('#px').innerHTML=`${f(last.c)}<small style="color:${ch>=0?UP:DN}">${ch>=0?'+':''}${(ch/C[0].o*100).toFixed(2)}%</small>`}});
let d=0;demo(()=>{d=(d+1)%60;hov=d<20?-1:Math.round(N*.25+(d-20)/40*N*.7)%C.length},120);_stop.push(()=>hov=-1);
</script>
```
