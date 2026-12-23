# Pollen in a Sunbeam (Particles)

> A slanting shaft of afternoon light crosses a dim greenhouse and reveals drifting pollen and dust that glitter only inside the beam; moving the pointer stirs the air.

Source: https://promptium-jet.vercel.app/fx/pollen-in-a-sunbeam.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pollen-in-a-sunbeam · Library: https://promptium-jet.vercel.app

Tags: canvas, light, dust, atmosphere, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of motes (default 420)
- `beam()`: beam origin, angle and spread
- `pointer`: stirs the motes with its velocity

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#17120d}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const N=420;let P=[];const ax=()=>w*.82,ay=()=>-h*.15,DX=-.55,DY=.835;
onsize=()=>{P=Array.from({length:N},()=>({x:R()*w,y:R()*h,z:.3+R()*.7,ph:R()*99,vx:0,vy:0}))};
function beam(px,py){const rx=px-ax(),ry=py-ay(),al=rx*DX+ry*DY,pe=Math.abs(rx*DY-ry*DX),wd=h*.1+al*.32;return al<0?0:Math.max(0,1-pe/wd)*clamp(al/(h*.35),0,1)}
function frame(){const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#2a1f14');g.addColorStop(1,'#0e0b08');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(255,230,190,.05)';x.lineWidth=3*d;for(let i=1;i<6;i++){x.beginPath();x.moveTo(w*i/6,0);x.lineTo(w*i/6-h*.2,h);x.stroke()}
 const A=[ax(),ay()],L=h*1.9,w0=h*.1,w1=w0+L*.32,px=DY,py=-DX;x.globalCompositeOperation='screen';
 for(const k of[1,1.35]){x.beginPath();x.moveTo(A[0]+px*w0*k,A[1]+py*w0*k);x.lineTo(A[0]-px*w0*k,A[1]-py*w0*k);x.lineTo(A[0]+DX*L-px*w1*k,A[1]+DY*L-py*w1*k);x.lineTo(A[0]+DX*L+px*w1*k,A[1]+DY*L+py*w1*k);x.closePath();
  const bg=x.createLinearGradient(A[0],A[1],A[0]+DX*L,A[1]+DY*L);bg.addColorStop(0,`rgba(255,226,170,${.16/k})`);bg.addColorStop(.7,`rgba(255,210,150,${.05/k})`);bg.addColorStop(1,'rgba(255,200,140,0)');x.fillStyle=bg;x.fill()}
 for(const p of P){p.vx+=(vn(p.ph+T*.2,p.y*.002/d)-.5)*.04*d;p.vy+=(vn(p.ph+40,T*.2)-.5)*.04*d-.0015*d;const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy);if(dd<130*d){const f=1-dd/(130*d);p.vx+=m.vx*.015*f;p.vy+=m.vy*.015*f}
  p.vx*=.97;p.vy*=.97;p.x+=p.vx*p.z;p.y+=p.vy*p.z;if(p.x<0)p.x+=w;if(p.x>w)p.x-=w;if(p.y<0)p.y+=h;if(p.y>h)p.y-=h;
  const b=beam(p.x,p.y),tw=.55+.45*Math.sin(T*2+p.ph);const a=.04+b*tw*.95;x.fillStyle=`rgba(255,${226+p.z*20|0},${180+p.z*40|0},${a})`;const r=(.5+p.z*1.4)*d*(1+b*.6);x.beginPath();x.arc(p.x,p.y,r,0,TAU);x.fill()}
 x.globalCompositeOperation='source-over'}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
