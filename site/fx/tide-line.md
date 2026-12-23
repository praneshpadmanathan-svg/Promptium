# Tide Line (Backgrounds)

> A top-down shoreline where each swash slides up the sand in a ruffle of foam, leaves a band of darkened wet sand and lace, then drains back to the sea.

Source: https://promptium-jet.vercel.app/fx/tide-line.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tide-line · Library: https://promptium-jet.vercel.app

Tags: canvas, ocean, beach, aerial, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `base / reach`: resting waterline and how far each swash climbs
- `period 7.5s`: time for one swash
- `lace`: foam density left on the sand

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e8d5b0}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let d=Math.min(devicePixelRatio||1,2),w=0,h=0,T=0,DT=1/60,onsize=()=>{};
const m={x:0,y:0,px:0,py:0,vx:0,vy:0,auto:true,down:false};
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize()}
addEventListener('pointermove',e=>{m.auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
addEventListener('pointerdown',e=>{m.auto=false;m.down=true;m.x=e.clientX*d;m.y=e.clientY*d});
addEventListener('pointerup',()=>m.down=false);
function autoPath(t){if(!m.auto)return;m.x=w/2+Math.sin(t*1.1)*w*.32+Math.sin(t*2.9)*w*.05;m.y=h/2+Math.sin(t*1.7+1)*h*.28}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,TAU=Math.PI*2;
function hs(i,j){let n=(Math.imul(i,374761393)+Math.imul(j,668265263))|0;n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296}
function vn(px,py){const i=Math.floor(px),j=Math.floor(py),fx=px-i,fy=py-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=hs(i,j),b=hs(i+1,j),e=hs(i,j+1),f=hs(i+1,j+1);return a+(b-a)*u+(e-a)*v+(a-b-e+f)*u*v}
function fb(px,py){return vn(px,py)*.5+vn(px*2.03+5.1,py*2.03+1.7)*.3+vn(px*4.1+9.2,py*4.1+3.3)*.2}
let N=0,E=[],Wt=[],peb=[],grain;
onsize=()=>{N=Math.ceil(w/(6*d))+2;E=new Float32Array(N);Wt=new Float32Array(N).fill(0);peb=Array.from({length:60},()=>({x:R()*w,y:h*(.45+R()*.55),r:(1.5+R()*4)*d,c:`hsl(${25+R()*20},${15+R()*20}%,${45+R()*30}%)`}));
 grain=document.createElement('canvas');grain.width=256;grain.height=256;const g=grain.getContext('2d');for(let i=0;i<5000;i++){g.fillStyle=`rgba(${R()<.5?90:255},${R()<.5?70:240},${R()<.5?40:210},${R()*.25})`;g.fillRect(R()*256,R()*256,1,1)}};
function edge(i,t){const X=i/N;const cyc=(t/7.5+X*.08)%1,s=cyc<.42?Math.sin(cyc/.42*Math.PI/2):Math.cos((cyc-.42)/.58*Math.PI/2);
 return h*(.3+.17*Math.pow(s,1.3))+(vn(X*6,t*.25)-.5)*h*.07+(vn(X*19,t*.6)-.5)*h*.015}
function frame(){const sx=6*d;
 x.fillStyle='#e8d5b0';x.fillRect(0,0,w,h);x.fillStyle=x.createPattern(grain,'repeat');x.fillRect(0,0,w,h);
 for(const p of peb){x.fillStyle=p.c;x.beginPath();x.ellipse(p.x,p.y,p.r,p.r*.7,p.x,0,TAU);x.fill()}
 for(let i=0;i<N;i++){E[i]=edge(i,T);Wt[i]=Math.max(Wt[i]-h*.0006,E[i])}
 const band=(arr,off)=>{x.beginPath();x.moveTo(0,0);for(let i=0;i<N;i++)x.lineTo(i*sx,arr[i]+off);x.lineTo(w,0);x.closePath()};
 band(Wt,0);x.fillStyle='rgba(120,88,52,.28)';x.fill();band(Wt,-4*d);x.fillStyle='rgba(110,80,48,.12)';x.fill();
 x.fillStyle='rgba(255,255,255,.55)';x.beginPath();for(let i=0;i<N;i+=1)for(let k=0;k<5;k++){const yy=E[i]+(k+1)*7*d;if(yy<Wt[i]&&vn(i*.45,yy*.03/d+T*.1)>.62)x.rect(i*sx+R()*sx,yy,1.6*d,1.6*d)}x.fill();
 band(E,0);const g=x.createLinearGradient(0,0,0,h*.55);g.addColorStop(0,'#1f5c6e');g.addColorStop(.6,'#2f8c96');g.addColorStop(1,'#7cc9c0');x.fillStyle=g;x.globalAlpha=.92;x.fill();x.globalAlpha=1;
 x.lineCap='round';for(let L=0;L<4;L++){x.beginPath();for(let i=0;i<N;i++){const yy=E[i]-L*h*.05-(vn(i*.1,T*.3+L)*h*.02);i?x.lineTo(i*sx,yy):x.moveTo(0,yy)}x.strokeStyle=`rgba(255,255,255,${.1-L*.02})`;x.lineWidth=(2.5-L*.4)*d;x.stroke()}
 for(let L=0;L<3;L++){x.beginPath();for(let i=0;i<N;i++){const yy=E[i]-L*3*d+(vn(i*.3+L*7,T*.8)-.5)*5*d;i?x.lineTo(i*sx,yy):x.moveTo(0,yy)}x.strokeStyle=`rgba(255,255,255,${.85-L*.25})`;x.lineWidth=(5-L*1.3)*d;x.stroke()}}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<240;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
