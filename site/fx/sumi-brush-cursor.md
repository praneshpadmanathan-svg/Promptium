# Sumi Brush Cursor (Cursor & Trails)

> A loaded ink brush follows the pointer: slow strokes swell wide and wet, fast flicks thin out into dry, broken bristle marks with the odd splatter, and the paper slowly reclaims old strokes.

Source: https://promptium-jet.vercel.app/fx/sumi-brush-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sumi-brush-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, ink, calligraphy, art

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `26 (px)`: maximum brush width
- `BR`: number of bristles
- `fade .012`: how quickly old strokes fade
- `40 (px/frame)`: flick speed that splatters ink

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f1ebdf}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const BR=14;let bx=0,by=0,wd=10,pts=null,init=false,lift=false;
onsize=()=>{x.fillStyle='#f1ebdf';x.fillRect(0,0,w,h);pts=null;init=false};
function frame(){x.fillStyle='rgba(241,235,223,.012)';x.fillRect(0,0,w,h);
 if(!init){bx=m.x;by=m.y;init=true}const nx=bx+(m.x-bx)*.4,ny=by+(m.y-by)*.4,dx=nx-bx,dy=ny-by,sp=Math.hypot(dx,dy);
 const down=m.auto?Math.sin(T*.9)>-.35:true;if(!down){lift=true;bx=nx;by=ny;pts=null;return}
 wd+=(clamp(26*d-sp*1.1,2.5*d,26*d)-wd)*.25;const nxp=sp?-dy/sp:0,nyp=sp?dx/sp:1;
 const np=[];for(let k=0;k<BR;k++){const o=(k/(BR-1)-.5)*wd;np.push([nx+nxp*o,ny+nyp*o])}
 if(pts&&sp>.3){x.lineCap='round';for(let k=0;k<BR;k++){const dry=sp>18*d&&hs(k,(T*30)|0)<.35;if(dry)continue;const a=(.35+.5*hs(k,3))*(lift?1:.9);x.strokeStyle=`rgba(18,18,24,${a})`;x.lineWidth=Math.max(1,wd/BR*1.9);x.beginPath();x.moveTo(pts[k][0],pts[k][1]);x.lineTo(np[k][0],np[k][1]);x.stroke()}
  if(sp>40*d){x.fillStyle='rgba(18,18,24,.8)';for(let i=0;i<4;i++){const r=(1+R()*3)*d,f=1+R()*2;x.beginPath();x.arc(nx+dx*f+(R()-.5)*20*d,ny+dy*f+(R()-.5)*20*d,r,0,TAU);x.fill()}}}
 lift=false;pts=np;bx=nx;by=ny}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<200;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
