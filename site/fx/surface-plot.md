# Surface Plot (3D)

> A rotating 3D surface chart of a rippling function, filled in an indigo-to-amber height ramp inside a wireframe axis box with tick labels.

Source: https://promptium-jet.vercel.app/fx/surface-plot.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#surface-plot · Library: https://promptium-jet.vercel.app

Tags: 3d, canvas, chart, data, surface

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N = 34`: grid resolution
- `f()`: the plotted function of x, y and time
- `ramp()`: height colour ramp

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06060c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const N=34;const f=(u,v,t)=>Math.sin(Math.hypot(u,v)*4.2-t*1.6)*Math.exp(-Math.hypot(u,v)*1.1)*.55+Math.sin(u*2.3+t*.6)*Math.cos(v*2.1-t*.4)*.12;
const ramp=z=>{const k=Math.max(0,Math.min(1,(z+.45)/.9));return`hsl(${250-k*215},${80}%,${28+k*42}%)`};
function frame(){x.fillStyle='#06060c';x.fillRect(0,0,w,h);const ay=T*.2+.6,ax=.62,ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax),S=Math.min(w,h)*.3,cx=w/2,cy=h*.52;
 const pr=(X,Y,Z)=>{const X1=X*ca-Z*sa,Z1=X*sa+Z*ca,Y1=Y*cb-Z1*sb,Z2=Y*sb+Z1*cb;const k=4/(5.2-Z2);return[cx+X1*S*k,cy-Y1*S*k,Z2]};
 const G=[];for(let j=0;j<=N;j++){G.push([]);for(let i=0;i<=N;i++){const u=i/N*2-1,v=j/N*2-1,z=f(u,v,T);G[j].push([u,z,v,z])}}
 x.strokeStyle='rgba(165,170,220,.22)';x.lineWidth=d;const box=[[-1,-.6,-1],[1,-.6,-1],[1,-.6,1],[-1,-.6,1]];x.beginPath();box.forEach((p,i)=>{const q=pr(...p);i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1])});x.closePath();x.stroke();
 for(const p of box){const a=pr(...p),b=pr(p[0],.7,p[2]);x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
 x.fillStyle='rgba(170,170,200,.6)';x.font=`500 ${Math.round(10*d)}px ui-monospace,Menlo,monospace`;x.textAlign='center';for(let k=-1;k<=1;k+=.5){const a=pr(k,-.6,1.12);x.fillText(k.toFixed(1),a[0],a[1]);const b=pr(1.12,-.6,k);x.fillText(k.toFixed(1),b[0],b[1])}
 const Qd=[];for(let j=0;j<N;j++)for(let i=0;i<N;i++){const c=[G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]],P=c.map(p=>pr(p[0],p[1],p[2]));Qd.push({P,z:(P[0][2]+P[1][2]+P[2][2]+P[3][2])/4,h:(c[0][3]+c[2][3])/2})}
 Qd.sort((a,b)=>a.z-b.z);for(const q of Qd){x.fillStyle=ramp(q.h);x.beginPath();q.P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fill();x.strokeStyle='rgba(6,6,12,.35)';x.lineWidth=.6*d;x.stroke()}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
