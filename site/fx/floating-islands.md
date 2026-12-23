# Floating Islands (3D)

> Low-poly floating islands drift and bob in a pastel sky: grassy tops with pine trees, jagged rock roots hanging below and a thin waterfall spilling off the edge, turning slowly in the light.

Source: https://promptium-jet.vercel.app/fx/floating-islands.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#floating-islands · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, low-poly, fantasy, landscape

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `island()`: radius, rock depth and tree count of each island
- `L`: light direction
- `yaw speed`: turntable rotation
- `pointer`: tilts the view

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#cfe3f0}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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

let F=[],I=[],W=[];
function island(o,R,sd,trees){const top=ring(12,R,0,.18,sd),side=ring(12,R*.96,-.14*R,.18,sd),r1=ring(12,R*.78,-.45*R,.35,sd+3),r2=ring(12,R*.45,-.85*R,.4,sd+5);
 fan(F,top,[0,.07*R,0],i=>hs(i,sd)<.5?[128,182,104]:[112,168,92],o);band(F,top,side,[86,138,72],o);band(F,side,r1,i=>hs(i,sd+1)<.5?[150,128,108]:[128,108,92],o);band(F,r1,r2,i=>hs(i,sd+2)<.5?[118,100,88]:[100,86,78],o);fan(F,r2,[0,-1.35*R,0],[84,72,66],o);
 for(let t=0;t<trees;t++){const a=hs(t,sd+7)*TAU,rr=R*(.15+hs(t,sd+8)*.5),tx=Math.cos(a)*rr,tz=Math.sin(a)*rr,s=R*(.5+hs(t,sd+4)*.35);
  const tr=ring(5,.05*s,.03*R,0,1).map(p=>[p[0]+tx,p[1],p[2]+tz]),tt=ring(5,.04*s,.3*s,0,1).map(p=>[p[0]+tx,p[1],p[2]+tz]);band(F,tr,tt,[110,80,60],o);
  for(let k=0;k<3;k++){const b=ring(7,s*(.3-k*.07),.25*s+k*.22*s,0,1).map(p=>[p[0]+tx,p[1],p[2]+tz]);fan(F,b,[tx,.25*s+k*.22*s+.42*s,tz],k%2?[64,118,74]:[52,104,66],o)}}}
onsize=()=>{F=[];I=[{o:[0,0,0],R:1,ph:0},{o:[0,0,0],R:.42,ph:2,a:0},{o:[0,0,0],R:.3,ph:4,a:3}];island(I[0].o,1,3,4);island(I[1].o,.42,11,1);island(I[2].o,.3,17,1);W=[]};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#a9cbe8');g.addColorStop(.6,'#f3d9d0');g.addColorStop(1,'#f8e7d4');x.fillStyle=g;x.fillRect(0,0,w,h);
 const cl=(cx,cy,s,a)=>{x.fillStyle=`rgba(255,255,255,${a})`;for(let k=0;k<4;k++){x.beginPath();x.ellipse(cx+(k-1.5)*s*.6,cy-(k%2)*s*.2,s*.55,s*.3,0,0,TAU);x.fill()}};
 for(let i=0;i<4;i++)cl(((hs(i,1)*w+T*8*d*(1+i*.3))%(w*1.3))-w*.15,h*(.15+hs(i,2)*.6),(40+hs(i,3)*50)*d,.55);
 I[0].o[1]=Math.sin(T*.8)*.05;I[1].a+=DT*.15;I[2].a+=DT*.11;I[1].o[0]=Math.cos(I[1].a)*1.9;I[1].o[2]=Math.sin(I[1].a)*1.9;I[1].o[1]=.55+Math.sin(T*.9+2)*.06;I[2].o[0]=Math.cos(I[2].a)*2.2;I[2].o[2]=Math.sin(I[2].a)*2.2;I[2].o[1]=-.4+Math.sin(T*.7+4)*.06;
 const yaw=T*.12+(m.x/w-.5)*.8,pit=.28+(m.y/h-.5)*.25,S=Math.min(w,h)*.3,L=[-.45,.75,-.5];render3(F,yaw,pit,w/2,h*.47,S,6,L,.45);
 if(!RM)for(let k=0;k<3;k++)W.push({p:[.98,-.02,0],v:[.01,0,0],l:1});W=W.filter(q=>(q.l-=.012)>0);x.fillStyle='rgba(225,242,255,.8)';
 for(const q of W){q.v[1]-=.0016;q.p[0]+=q.v[0];q.p[1]+=q.v[1];const o=I[0].o,v=X3([q.p[0]+o[0],q.p[1]+o[1],q.p[2]+o[2]],yaw,pit),kk=S*6/(6+v[2]);x.globalAlpha=q.l;x.fillRect(w/2+v[0]*kk,h*.47-v[1]*kk,1.6*d,3*d)}x.globalAlpha=1;
 cl(w*.18,h*.82,70*d,.7);cl(w*.86,h*.72,55*d,.6)}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
