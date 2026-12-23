# Starling Murmuration (Particles)

> Hundreds of starlings wheel above a reed bed at dusk, the flock folding and stretching into shifting ribbons as it follows a wandering lead and splits around the pointer like a hawk.

Source: https://promptium-jet.vercel.app/fx/starling-murmuration.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#starling-murmuration · Library: https://promptium-jet.vercel.app

Tags: canvas, flocking, birds, dusk, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: flock size (default 420)
- `coh / ali / sep`: the three flocking weights
- `140 (px)`: hawk (pointer) fear radius

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e8a07a}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const N=420;let B=[],reeds;
onsize=()=>{B=Array.from({length:N},()=>({x:w/2+(R()-.5)*w*.3,y:h*.4+(R()-.5)*h*.2,vx:(R()-.5)*4*d,vy:(R()-.5)*4*d}));reeds=document.createElement('canvas');reeds.width=w;reeds.height=h;const g=reeds.getContext('2d');g.strokeStyle='#1d1a22';
 for(let i=0;i<w/(3*d);i++){const X=R()*w,H=(40+R()*110)*d,l=(R()-.4)*H*.3;g.lineWidth=(1+R()*1.5)*d;g.beginPath();g.moveTo(X,h);g.quadraticCurveTo(X+l*.2,h-H*.6,X+l,h-H);g.stroke();if(R()<.3){g.fillStyle='#2a2328';g.beginPath();g.ellipse(X+l,h-H,2*d,7*d,l*.01,0,TAU);g.fill()}}};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#2d3a5c');g.addColorStop(.55,'#c98a86');g.addColorStop(.85,'#f0b48a');g.addColorStop(1,'#f6cfa0');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sg=x.createRadialGradient(w*.3,h*.86,0,w*.3,h*.86,h*.4);sg.addColorStop(0,'rgba(255,230,180,.8)');sg.addColorStop(1,'rgba(255,230,180,0)');x.fillStyle=sg;x.fillRect(0,0,w,h);
 const Ax=w*(.5+.3*Math.sin(T*.13)+.08*Math.sin(T*.41)),Ay=h*(.38+.14*Math.sin(T*.21+1)),cell=46*d,G=new Map();
 for(const b of B){const k=(b.x/cell|0)*4096+(b.y/cell|0);let a=G.get(k);if(!a)G.set(k,a=[]);a.push(b)}
 const r2=(40*d)**2,mn=2*d,mx=4.2*d;
 for(const b of B){let cx=0,cy=0,ax=0,ay=0,sx=0,sy=0,n=0;const gx=b.x/cell|0,gy=b.y/cell|0;
  for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const a=G.get((gx+i)*4096+gy+j);if(!a)continue;for(const o of a){if(o===b)continue;const dx=o.x-b.x,dy=o.y-b.y,dd=dx*dx+dy*dy;if(dd>r2)continue;n++;cx+=o.x;cy+=o.y;ax+=o.vx;ay+=o.vy;if(dd<(12*d)**2){sx-=dx/(dd+1);sy-=dy/(dd+1)}}}
  if(n){b.vx+=(cx/n-b.x)*.003+(ax/n-b.vx)*.06+sx*12*d;b.vy+=(cy/n-b.y)*.003+(ay/n-b.vy)*.06+sy*12*d}
  b.vx+=(Ax-b.x)*.00025;b.vy+=(Ay-b.y)*.00025;const hx=b.x-m.x,hy=b.y-m.y,hd=Math.hypot(hx,hy);if(hd<140*d){b.vx+=hx/hd*.6*d;b.vy+=hy/hd*.6*d}
  if(b.y>h*.78)b.vy-=.3*d;const s=Math.hypot(b.vx,b.vy)||1,cl=clamp(s,mn,mx);b.vx*=cl/s;b.vy*=cl/s;b.x+=b.vx;b.y+=b.vy}
 x.strokeStyle='#1c1820';x.lineWidth=1.7*d;x.lineCap='round';x.beginPath();for(const b of B){x.moveTo(b.x-b.vx*.9,b.y-b.vy*.9);x.lineTo(b.x+b.vx*.9,b.y+b.vy*.9)}x.stroke();x.drawImage(reeds,0,0)}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<120;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
