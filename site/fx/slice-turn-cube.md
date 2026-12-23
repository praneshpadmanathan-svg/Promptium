# Slice Turn Cube (3D)

> A 3 by 3 puzzle cube in product colours tumbles slowly while one slice at a time turns a quarter with an eased snap, drawn with a tiny 3D painter on canvas.

Source: https://promptium-jet.vercel.app/fx/slice-turn-cube.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#slice-turn-cube · Library: https://promptium-jet.vercel.app

Tags: 3d, canvas, cube, puzzle, loop

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `COL`: the six face colours
- `.75 (s)`: duration of each quarter turn
- `.46`: sticker size inside each cubie face

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07070d}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const COL=['#818cf8','#22d3ee','#f472b6','#ededf2','#4ade80','#fb923c'],DIRS=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];let Q=[],mv=null,mt=0;
const mul=(m,v)=>[m[0]*v[0]+m[1]*v[1]+m[2]*v[2],m[3]*v[0]+m[4]*v[1]+m[5]*v[2],m[6]*v[0]+m[7]*v[1]+m[8]*v[2]];
const mm=(a,b)=>{const r=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)r.push(a[i*3]*b[j]+a[i*3+1]*b[3+j]+a[i*3+2]*b[6+j]);return r};
const rot=(ax,a)=>{const c=Math.cos(a),s=Math.sin(a);return ax===0?[1,0,0,0,c,-s,0,s,c]:ax===1?[c,0,s,0,1,0,-s,0,c]:[c,-s,0,s,c,0,0,0,1]};
onsize=()=>{if(Q.length)return;for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++)Q.push({p:[i,j,k],o:[i,j,k],m:[1,0,0,0,1,0,0,0,1]})};
function frame(){x.fillStyle='#07070d';x.fillRect(0,0,w,h);
 if(!mv||T-mt>1.05){if(mv){const Rm=rot(mv.ax,mv.dir*Math.PI/2);for(const q of Q)if(Math.round(q.p[mv.ax])===mv.l){q.p=mul(Rm,q.p).map(Math.round);q.m=mm(Rm,q.m)}}mv={ax:R()*3|0,l:(R()*3|0)-1,dir:R()<.5?1:-1};mt=T}
 let e=Math.min(1,(T-mt)/.75);e=e<.5?4*e*e*e:1-Math.pow(-2*e+2,3)/2;const Ra=rot(mv.ax,mv.dir*Math.PI/2*e);
 const vy=T*.35,vx=.55+Math.sin(T*.3)*.15,V=mm(rot(0,vx),rot(1,vy)),S=Math.min(w,h)*.12,cx=w/2,cy=h/2,F=[];
 for(const q of Q){const inS=Math.round(q.p[mv.ax])===mv.l,M=inS?mm(Ra,q.m):q.m,P=inS?mul(Ra,q.p):q.p;
  DIRS.forEach((n,fi)=>{const outer=q.o[0]*n[0]+q.o[1]*n[1]+q.o[2]*n[2]===1,N=mul(V,mul(M,n));if(N[2]<=0)return;const u=[n[1],n[2],n[0]],v=[n[2],n[0],n[1]],pts=[],ss=outer?.46:.5;
   for(const [a,b] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const l=[n[0]*.5+u[0]*a*ss+v[0]*b*ss,n[1]*.5+u[1]*a*ss+v[1]*b*ss,n[2]*.5+u[2]*a*ss+v[2]*b*ss],wv=mul(V,[P[0]+mul(M,l)[0],P[1]+mul(M,l)[1],P[2]+mul(M,l)[2]]);const k=6/(8-wv[2]);pts.push([cx+wv[0]*S*k,cy-wv[1]*S*k,wv[2]])}
   F.push({pts,z:(pts[0][2]+pts[2][2])/2,c:outer?COL[fi]:'#15151f',l:N[2]})})}
 F.sort((a,b)=>a.z-b.z);for(const f of F){x.fillStyle=f.c;x.globalAlpha=1;x.beginPath();f.pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fill();x.fillStyle=`rgba(0,0,0,${(1-f.l)*.55})`;x.fill();x.strokeStyle='#07070d';x.lineWidth=1.5*d;x.stroke()}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
