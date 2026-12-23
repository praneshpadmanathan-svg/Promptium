# Moonlit Swell Mesh (3D)

> An ocean drawn as a perspective mesh of fine lines rolls under a full moon; swells travel toward the viewer and the moon's path of light glitters along the crests.

Source: https://promptium-jet.vercel.app/fx/moonlit-swell-mesh.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#moonlit-swell-mesh · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, ocean, mesh, night

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NX / NZ`: mesh resolution
- `waves()`: swell directions, lengths and heights
- `moonX`: horizontal position of the moon and its path

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050913}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const NX=72,NZ=48;
function wv(X,Z,t){return Math.sin(Z*1.3-t*1.4+X*.3)*.14+Math.sin(Z*2.7+X*1.1-t*2.1)*.05+Math.sin(X*2.3-Z*.6+t*.9)*.035}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#03060f');g.addColorStop(.45,'#0d1a34');g.addColorStop(.46,'#081024');g.addColorStop(1,'#03060c');x.fillStyle=g;x.fillRect(0,0,w,h);
 const hz=h*.45,mxp=.62,mx=w*mxp,my=h*.2,mr=Math.min(w,h)*.05;const hg=x.createRadialGradient(mx,my,0,mx,my,mr*6);hg.addColorStop(0,'rgba(220,230,255,.35)');hg.addColorStop(1,'rgba(220,230,255,0)');x.fillStyle=hg;x.fillRect(0,0,w,hz);
 x.fillStyle='#eef1f6';x.beginPath();x.arc(mx,my,mr,0,TAU);x.fill();x.fillStyle='rgba(190,198,215,.5)';for(const[a,b,r]of[[-.3,-.2,.22],[.25,.15,.16],[.1,-.35,.1]]){x.beginPath();x.arc(mx+a*mr,my+b*mr,r*mr,0,TAU);x.fill()}
 x.fillStyle='rgba(230,235,255,.6)';for(let i=0;i<70;i++){x.fillRect(hs(i,21)*w,hs(i,22)*hz*.9,d,d)}
 const F=w*.55,camH=1.1,bob=Math.sin(T*.7)*.04;const prj=(X,Z,Y)=>[w/2+X/Z*F,hz-(Y-camH-bob)/Z*F];
 for(let j=NZ-1;j>=0;j--){const Z=1.2+Math.pow(j/(NZ-1),1.6)*24,al=Math.max(0,1-Z/26);x.beginPath();let prev=null;
  for(let i=0;i<NX;i++){const X=(i/(NX-1)-.5)*Z*2.4,Y=wv(X,Z,T),[sx,sy]=prj(X,Z,Y);i?x.lineTo(sx,sy):x.moveTo(sx,sy);
   const sl=wv(X,Z+.15,T)-Y,gl=Math.exp(-Math.pow((sx-mx)/(w*(.03+.12/Z*2)),2))*Math.max(0,-sl*9);if(gl>.08){x.fillStyle=`rgba(240,236,214,${Math.min(1,gl)*al})`;x.fillRect(sx-1.5*d,sy-1*d,3*d,1.6*d)}}
  x.strokeStyle=`rgba(110,150,210,${.12+al*.4})`;x.lineWidth=Math.max(.5,1.4*al)*d;x.stroke()}}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
