# Morphing Point Cloud (3D)

> Thousands of points flow between a sphere, a cube, a torus and a spiral galaxy, rotating in 3D with depth-shaded size.

Source: https://promptium-jet.vercel.app/fx/morph-point-cloud.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#morph-point-cloud · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, particles, morph

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: point count
- `SH`: shape generators (each returns x, y, z in -1..1)
- `4 (seconds)`: hold plus morph time per shape

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0b0b0d}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
const N=2200,G=Math.PI*(3-Math.sqrt(5)),r2=[.7548776662,.5698402910];
function mk(f){const a=new Float32Array(N*3);for(let i=0;i<N;i++){const p=f(i);a.set(p,i*3)}return a}
const SH=[mk(i=>{const y=1-2*(i+.5)/N,r=Math.sqrt(1-y*y),f=i*G;return[Math.cos(f)*r,y,Math.sin(f)*r]}),
 mk(i=>{const j=Math.floor(i/6),u=((j*r2[0])%1)*2-1,v=((j*r2[1])%1)*2-1;return[[1,u,v],[-1,u,v],[u,1,v],[u,-1,v],[u,v,1],[u,v,-1]][i%6].map(z=>z*.72)}),
 mk(i=>{const u=((i*r2[0])%1)*6.2832,v=((i*r2[1])%1)*6.2832;return[(.72+.3*Math.cos(v))*Math.cos(u),.3*Math.sin(v),(.72+.3*Math.cos(v))*Math.sin(u)]}),
 mk(i=>{const r=Math.sqrt(i/N)*1.05,a=r*7+(i%3)*2.094+Math.sin(i*12.9898)*.25;return[Math.cos(a)*r,Math.sin(i*78.233)*.06*(1.2-r),Math.sin(a)*r]})];
const cur=new Float32Array(SH[0]),ST=[];for(let k=0;k<10;k++)ST.push(`hsla(${205+k*6},90%,${55+k*3}%,${.25+k*.075})`);let si=0,t0=0;
const ease=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;
function frame(t){const sp=RM?.3:1,ph=((t-t0)/1000)*sp;if(ph>4){t0=t;si=(si+1)%SH.length}
 const A=SH[si],B=SH[(si+1)%SH.length],m=Math.max(0,(ph-2.5)/1.5);
 x.fillStyle='rgba(11,11,13,.4)';x.fillRect(0,0,W,H);const ay=t*.00025*sp+(mx/W-.5)*1.4,ax=.35+(my/H-.5)*.9,R=Math.min(W,H)*.34;
 for(let i=0;i<N;i++){const o=i*3,dl=(A[o+1]+1)*.2,e=ease(Math.min(1,Math.max(0,(m-dl)/.6)));
  for(let k=0;k<3;k++)cur[o+k]=A[o+k]+(B[o+k]-A[o+k])*e;
  const q=rot([cur[o],cur[o+1],cur[o+2]],ay,ax),p=proj(q,R,3),b=Math.max(0,Math.min(9,Math.round((1-q[2])*4.5))),sz=p[2]*1.8;x.fillStyle=ST[b];x.fillRect(p[0]-sz/2,p[1]-sz/2,sz,sz)}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
