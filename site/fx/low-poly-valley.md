# Low-poly Valley (3D)

> A faceted low-poly landscape turns on a slow turntable: a river winds through a green valley between forested slopes, rocky ridges and snow-capped peaks, its water gently shimmering.

Source: https://promptium-jet.vercel.app/fx/low-poly-valley.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#low-poly-valley · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, low-poly, terrain, landscape

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `G`: grid resolution (default 26)
- `heights`: noise scale and valley shape
- `BANDS`: colour by altitude: water, sand, grass, forest, rock, snow

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e9e3d6}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
function X3(p,yaw,pit){let c=Math.cos(yaw),s=Math.sin(yaw);const x1=p[0]*c+p[2]*s,z1=-p[0]*s+p[2]*c;c=Math.cos(pit);s=Math.sin(pit);return[x1,p[1]*c-z1*s,p[1]*s+z1*c]}
function render3(F,yaw,pit,cx,cy,S,D,L,amb){const out=[];
 for(const f of F){const o=f.o||[0,0,0],q=f.p.map(p=>X3([p[0]+o[0],p[1]+o[1],p[2]+o[2]],yaw,pit));let z=0;for(const v of q)z+=v[2];z/=q.length;
  const a=[q[1][0]-q[0][0],q[1][1]-q[0][1],q[1][2]-q[0][2]],b=[q[2][0]-q[0][0],q[2][1]-q[0][1],q[2][2]-q[0][2]];let n=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];const l=Math.hypot(n[0],n[1],n[2])||1;n=[n[0]/l,n[1]/l,n[2]/l];if(n[2]>0)n=[-n[0],-n[1],-n[2]];
  const df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),k=amb+df*(1-amb);out.push({z,q,col:`rgb(${f.c[0]*k|0},${f.c[1]*k|0},${f.c[2]*k|0})`})}
 out.sort((u,v)=>v.z-u.z);x.lineJoin='round';
 for(const f of out){x.beginPath();f.q.forEach((v,i)=>{const kk=S*D/(D+v[2]),X=cx+v[0]*kk,Y=cy-v[1]*kk;i?x.lineTo(X,Y):x.moveTo(X,Y)});x.closePath();x.fillStyle=f.col;x.fill();x.strokeStyle=f.col;x.lineWidth=.8*d;x.stroke()}}
function ring(n,r,y,j,sd){const a=[];for(let i=0;i<n;i++){const t=i/n*TAU,rr=r*(1+(hs(i,sd)-.5)*j);a.push([Math.cos(t)*rr,y+(hs(i,sd+9)-.5)*j*r*.3,Math.sin(t)*rr])}return a}
function band(F,A,B,c,o){const n=A.length;for(let i=0;i<n;i++){const k=(i+1)%n;F.push({p:[A[i],A[k],B[k],B[i]],c:typeof c=='function'?c(i):c,o})}}
function fan(F,A,P,c,o){const n=A.length;for(let i=0;i<n;i++)F.push({p:[A[i],A[(i+1)%n],P],c:typeof c=='function'?c(i):c,o})}

const G=26;let F=[],P=[],WV=[];
function band2(y){return y<.001?[70,140,170]:y<.04?[214,196,150]:y<.25?[120,170,90]:y<.48?[70,120,72]:y<.7?[130,120,112]:[240,242,246]}
onsize=()=>{P=[];WV=[];for(let j=0;j<=G;j++){P.push([]);for(let i=0;i<=G;i++){const u=i/G*2-1,v=j/G*2-1,rv=Math.abs(v-.25*Math.sin(u*3.2));let y=Math.pow(fb(u*1.6+4,v*1.6+2),1.8)*1.9*Math.min(1,Math.pow(rv/.55,1.6))-.06;const edge=Math.max(Math.abs(u),Math.abs(v));y*=1-Math.pow(edge,8)*.2;const p=[u*1.7,Math.max(0,y),v*1.7];if(y<=0)WV.push([p,i,j]);P[j].push(p)}}
 F=[];for(let j=0;j<G;j++)for(let i=0;i<G;i++){const a=P[j][i],b=P[j][i+1],c2=P[j+1][i+1],e=P[j+1][i];for(const tri of(hs(i,j)<.5?[[a,b,c2],[a,c2,e]]:[[a,b,e],[b,c2,e]])){const y=(tri[0][1]+tri[1][1]+tri[2][1])/3,c=band2(y),jt=.92+hs(i*7+j,tri.length+i)*.16;F.push({p:tri,c:c.map(v=>Math.min(255,v*jt))})}}
 const S=1.7,bot=-.25,sides=[];for(let i=0;i<G;i++){sides.push([P[0][i],P[0][i+1],[P[0][i+1][0],bot,-S],[P[0][i][0],bot,-S]],[P[G][i+1],P[G][i],[P[G][i][0],bot,S],[P[G][i+1][0],bot,S]],[P[i+1][0],P[i][0],[-S,bot,P[i][0][2]],[-S,bot,P[i+1][0][2]]],[P[i][G],P[i+1][G],[S,bot,P[i+1][G][2]],[S,bot,P[i][G][2]]])}
 for(const s of sides)F.push({p:s,c:[120,96,74]})};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#d6e6ee');g.addColorStop(1,'#f1e9da');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const[p,i,j]of WV)p[1]=Math.sin(T*1.6+i*.8+j*.6)*.012;
 x.fillStyle='rgba(60,50,40,.12)';x.beginPath();x.ellipse(w/2,h*.72,Math.min(w,h)*.5,Math.min(w,h)*.12,0,0,TAU);x.fill();
 render3(F,T*.12+(m.x/w-.5)*.6,.6+(m.y/h-.5)*.2,w/2,h*.52,Math.min(w,h)*.27,5,[-.4,.8,-.45],.5)}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
