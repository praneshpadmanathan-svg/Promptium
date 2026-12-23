# Meadow in the Wind (Particles)

> Thousands of grass blades and wildflowers lean as gusts roll across a golden-hour meadow in visible waves, parting softly around the pointer.

Source: https://promptium-jet.vercel.app/fx/meadow-in-the-wind.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#meadow-in-the-wind · Library: https://promptium-jet.vercel.app

Tags: canvas, grass, wind, nature, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `density`: blades per pixel of width
- `gust field`: speed and scale of the travelling wind waves
- `flower chance`: share of blades topped with a flower

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f2c98d}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
let G=[];
onsize=()=>{G=[];const n=Math.min(2600,innerWidth*2.2|0);for(let i=0;i<n;i++){const z=Math.pow(R(),.7);const by=h*(.55+z*.47);G.push({x:R()*w*1.06-w*.03,y:by,z,H:(18+z*80)*d*(.7+R()*.6),W:(1+z*2.6)*d,c:`hsl(${70+R()*40},${35+R()*25}%,${18+z*24+R()*10}%)`,ph:R()*6,f:R()<.06?(R()<.5?'#fff6e6':'#e2553f'):0,bend:0})}G.sort((a,b)=>a.y-b.y)};
function frame(){const g=x.createLinearGradient(0,0,0,h*.62);g.addColorStop(0,'#8fb3d9');g.addColorStop(.6,'#f6d7a3');g.addColorStop(1,'#f2b77a');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='#7a8a64';x.beginPath();x.moveTo(0,h*.58);for(let X=0;X<=w;X+=12*d)x.lineTo(X,h*.56-vn(X*.004/d,1)*h*.08);x.lineTo(w,h);x.lineTo(0,h);x.fill();
 x.fillStyle='#b5a46a';x.fillRect(0,h*.6,w,h*.4);
 for(const b of G){const wind=(vn(b.x*.0018/d-T*.5,b.z*3)-.45)*1.5+Math.sin(T*1.7+b.ph)*.12;const dx=b.x-m.x,dy=b.y-b.H*.5-m.y,dd=Math.hypot(dx,dy),pu=Math.max(0,1-dd/(130*d))*Math.sign(dx)*1.1;
  b.bend+=(wind*(.5+b.z*.6)+pu-b.bend)*.12;const a=clamp(b.bend,-1.3,1.3),tx=b.x+Math.sin(a)*b.H,ty=b.y-Math.cos(a)*b.H,cx=b.x+Math.sin(a)*b.H*.3,cy=b.y-b.H*.62;
  x.beginPath();x.moveTo(b.x-b.W,b.y);x.quadraticCurveTo(cx-b.W*.4,cy,tx,ty);x.quadraticCurveTo(cx+b.W*.4,cy,b.x+b.W,b.y);x.fillStyle=b.c;x.fill();
  if(b.f){x.fillStyle=b.f;const r=(1.5+b.z*3)*d;for(let q=0;q<5;q++){x.beginPath();x.arc(tx+Math.cos(q*1.256)*r,ty+Math.sin(q*1.256)*r,r*.7,0,TAU);x.fill()}x.fillStyle='#f3c03a';x.beginPath();x.arc(tx,ty,r*.55,0,TAU);x.fill()}}
 const v=x.createLinearGradient(0,h*.5,0,h);v.addColorStop(0,'rgba(255,214,150,.18)');v.addColorStop(1,'rgba(60,40,20,.18)');x.fillStyle=v;x.fillRect(0,h*.5,w,h*.5)}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
