# Embedding Space (Particles)

> A rotating 3D cloud of six coloured clusters where a pulsing query point jumps around every few seconds and links to its six nearest neighbours.

Source: https://promptium-jet.vercel.app/fx/embedding-space.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#embedding-space · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, 3d, ai, vectors

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `K = 6`: neighbours linked to the query
- `3 (s)`: time before the query moves
- `80 per cluster`: points in each cluster

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050509}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],q=0,qt=-99,NB=[];const HUE=[250,190,320,150,35,210];
onsize=()=>{P=[];for(let c=0;c<6;c++){const a=R()*6.283,b=Math.acos(2*R()-1),cx=Math.sin(b)*Math.cos(a)*.62,cy=Math.cos(b)*.62,cz=Math.sin(b)*Math.sin(a)*.62;
 for(let i=0;i<80;i++){const g=()=>(R()+R()+R()-1.5)*.2;P.push({p:[cx+g(),cy+g(),cz+g()],c})}}qt=-99};
function pick(){q=R()*P.length|0;const Q=P[q].p;NB=P.map((o,i)=>[i,Math.hypot(o.p[0]-Q[0],o.p[1]-Q[1],o.p[2]-Q[2])]).filter(v=>v[0]!==q).sort((a,b)=>a[1]-b[1]).slice(0,6)}
function frame(){if(T-qt>3){qt=T;pick()}x.fillStyle='#050509';x.fillRect(0,0,w,h);const ay=T*.22,ax=.38,ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax),S=Math.min(w,h)*.42,cx=w/2,cy=h/2;
 const pr=v=>{let X=v[0]*ca-v[2]*sa,Z=v[0]*sa+v[2]*ca,Y=v[1]*cb-Z*sb;Z=v[1]*sb+Z*cb;const k=2.6/(3.2-Z);return[cx+X*S*k,cy+Y*S*k,Z]};
 const V=P.map(o=>pr(o.p)),ord=V.map((v,i)=>i).sort((a,b)=>V[a][2]-V[b][2]);
 for(const i of ord){const v=V[i],z=(v[2]+1)/2;x.fillStyle=`hsla(${HUE[P[i].c]},85%,${45+z*30}%,${.35+z*.6})`;x.beginPath();x.arc(v[0],v[1],(1+z*1.8)*d,0,7);x.fill()}
 const Qv=V[q],e=Math.min(1,(T-qt)*2);x.font=`500 ${Math.round(10*d)}px ui-monospace,Menlo,monospace`;x.textAlign='center';
 NB.forEach(([i,dist],k)=>{const v=V[i],u=Math.min(1,Math.max(0,e*1.6-k*.12));const ex=Qv[0]+(v[0]-Qv[0])*u,ey=Qv[1]+(v[1]-Qv[1])*u;x.strokeStyle=`rgba(200,210,255,${.55})`;x.lineWidth=d;x.beginPath();x.moveTo(Qv[0],Qv[1]);x.lineTo(ex,ey);x.stroke();
  if(u>=1){x.strokeStyle='#fff';x.beginPath();x.arc(v[0],v[1],4*d,0,7);x.stroke();x.fillStyle='rgba(220,225,255,.85)';x.fillText((1-dist*dist/2).toFixed(2),(Qv[0]+v[0])/2,(Qv[1]+v[1])/2-4*d)}});
 const pu=(T*1.2)%1;x.strokeStyle=`rgba(255,255,255,${1-pu})`;x.lineWidth=1.5*d;x.beginPath();x.arc(Qv[0],Qv[1],(5+pu*18)*d,0,7);x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(Qv[0],Qv[1],4*d,0,7);x.fill();
 x.textAlign='left';x.fillStyle='rgba(170,170,200,.7)';x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.fillText('query \u2192 top 6 by similarity',20*d,28*d)}
function still(){for(let i=0;i<30;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
