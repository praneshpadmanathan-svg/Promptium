# Gradient Line Chart with Crosshair (Charts & Data)

> A smooth line chart that draws itself left to right over a fading gradient fill, with a crosshair that snaps to the nearest point and a tooltip card that glides along with it.

Source: https://promptium-jet.vercel.app/fx/chart-line-crosshair.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-line-crosshair · Library: https://promptium-jet.vercel.app

Tags: chart, line, crosshair, tooltip, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N (24)`: data points
- `curve`: Catmull-Rom smoothing tension
- `tooltip format`: label and value text

## Code

```html
<div class="cc"><header><h2>Weekly active users</h2><span id="tot">sample data</span></header><div class="lc" id="lc"><svg id="sv" role="img" aria-label="Line chart of weekly active users over 24 weeks"><defs><linearGradient id="lg2" x1="0" x2="1"><stop offset="0" stop-color="#62e3b5"/><stop offset="1" stop-color="#9b8cff"/></linearGradient><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9b8cff" stop-opacity=".35"/><stop offset="1" stop-color="#9b8cff" stop-opacity="0"/></linearGradient><clipPath id="cp"><rect id="cr" x="0" y="-20" width="0" height="400"/></clipPath></defs><g class="gx" id="gx"></g><g clip-path="url(#cp)"><path class="ar" id="ar"/><path class="ln" id="ln"/></g><g class="ch" id="ch"><line id="cl" y1="0"/><circle id="cc" r="6"/></g></svg><div class="tp" id="tp"><span id="tl"></span><b id="tv"></b></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0d14;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}.cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}.lc{position:relative;height:280px}.lc svg{width:100%;height:100%;overflow:visible;touch-action:none}.lc .ln{fill:none;stroke:url(#lg2);stroke-width:2.6;stroke-linecap:round}.lc .ar{fill:url(#fa)}.lc .gx line{stroke:#ffffff10}.lc .gx text{fill:#6a7390;font:11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif}.lc .ch{opacity:0;transition:opacity .2s}.lc .ch.on{opacity:1}.lc .ch line{stroke:#ffffff55;stroke-dasharray:3 4}.lc .ch circle{fill:#0b0d14;stroke:#9b8cff;stroke-width:3}.tp{position:absolute;top:0;left:0;padding:8px 12px;border-radius:10px;background:#1b2030;box-shadow:0 10px 24px -10px #000;font-size:12px;pointer-events:none;opacity:0;transition:opacity .2s,transform .15s cubic-bezier(.3,1,.4,1);white-space:nowrap}.tp.on{opacity:1}.tp b{display:block;font:700 15px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.tp span{color:#8d95ad}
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
const lc=$('#lc'),sv=$('#sv');const N=24,PAD={l:36,r:10,t:10,b:24};let D=[],W,H,X,Y,mx;
function gen(){let v=1200;D=Array.from({length:N},()=>v=Math.max(300,v+(Math.random()-.35)*320))}
function path(P){let d=`M${P[0][0]} ${P[0][1]}`;for(let i=0;i<P.length-1;i++){const p0=P[i-1]||P[i],p1=P[i],p2=P[i+1],p3=P[i+2]||p2;d+=` C${p1[0]+(p2[0]-p0[0])/6} ${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6} ${p2[1]-(p3[1]-p1[1])/6} ${p2[0]} ${p2[1]}`}return d}
function layout(){const r=lc.getBoundingClientRect();W=Math.max(200,r.width);H=Math.max(160,r.height);mx=Math.max(...D)*1.15;X=i=>PAD.l+i/(N-1)*(W-PAD.l-PAD.r);Y=v=>PAD.t+(1-v/mx)*(H-PAD.t-PAD.b);
 const P=D.map((v,i)=>[X(i),Y(v)]);const d=path(P);$('#ln').setAttribute('d',d);$('#ar').setAttribute('d',d+` L${X(N-1)} ${H-PAD.b} L${X(0)} ${H-PAD.b}Z`);
 $('#gx').innerHTML=[0,.25,.5,.75,1].map(k=>{const y=Y(mx*k);return `<line x1="${PAD.l}" x2="${W-PAD.r}" y1="${y}" y2="${y}"/><text x="0" y="${y+4}">${Math.round(mx*k/100)/10}k</text>`}).join('')+[0,6,12,18,23].map(i=>`<text x="${X(i)-8}" y="${H-6}">W${i+1}</text>`).join('');$('#cl').setAttribute('y2',H-PAD.b);$('#tot').textContent='Peak '+Math.round(Math.max(...D)).toLocaleString('en-US')}
function hover(i){if(i<0){$('#ch').classList.remove('on');$('#tp').classList.remove('on');return}const x=X(i),y=Y(D[i]);$('#ch').classList.add('on');$('#cl').setAttribute('x1',x);$('#cl').setAttribute('x2',x);$('#cc').setAttribute('cx',x);$('#cc').setAttribute('cy',y);const tp=$('#tp');$('#tl').textContent='Week '+(i+1);$('#tv').textContent=Math.round(D[i]).toLocaleString('en-US');tp.classList.add('on');tp.style.transform=`translate(${clamp(x-50,0,W-110)}px,${Math.max(0,y-64)}px)`}
sv.addEventListener('pointermove',e=>{const r=sv.getBoundingClientRect();hover(clamp(Math.round((e.clientX-r.left-PAD.l)/(W-PAD.l-PAD.r)*(N-1)),0,N-1))});sv.addEventListener('pointerleave',()=>hover(-1));
async function draw(){gen();layout();hover(-1);await tween(1400,k=>$('#cr').setAttribute('width',k*(W+20)))}
addEventListener('resize',()=>{layout();$('#cr').setAttribute('width',W+20)});draw();
let i=0,ph=0;demo(()=>{ph++;if(ph%30===0){draw();i=0;return}if(ph%30>4){hover(i);i=(i+1)%N}},160);
</script>
```
