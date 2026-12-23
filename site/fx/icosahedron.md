# Icosahedron (3D)

> A glowing wireframe icosahedron turns with a smaller twin spinning the other way inside it.

Source: https://promptium-jet.vercel.app/fx/icosahedron.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#icosahedron · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, wireframe, geometry

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `E (edge length test)`: which vertex pairs are joined
- `draw scale .48`: size of the inner twin
- `hues 205 / 285`: outer and inner colors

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
const PH=(1+Math.sqrt(5))/2,V0=[];[[0,1,PH],[0,-1,PH],[0,1,-PH],[0,-1,-PH],[1,PH,0],[-1,PH,0],[1,-PH,0],[-1,-PH,0],[PH,0,1],[-PH,0,1],[PH,0,-1],[-PH,0,-1]].forEach(v=>{const l=Math.hypot(...v);V0.push(v.map(z=>z/l))});
const E=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){const d=Math.hypot(V0[i][0]-V0[j][0],V0[i][1]-V0[j][1],V0[i][2]-V0[j][2]);if(d<1.1)E.push([i,j])}
function draw(sc,ay,ax,h,R){const P=V0.map(v=>{const q=rot([v[0]*sc,v[1]*sc,v[2]*sc],ay,ax);const p=proj(q,R,3.2);p.push(q[2]);return p});
 for(const [i,j] of E){const z=(P[i][3]+P[j][3])/2,f=.25+.6*(1-(z+1)/2);x.strokeStyle=`hsla(${h},90%,68%,${f})`;x.beginPath();x.moveTo(P[i][0],P[i][1]);x.lineTo(P[j][0],P[j][1]);x.stroke()}
 for(const p of P){const f=1-(p[3]+1)/2;x.fillStyle=`hsla(${h},100%,80%,${.3+f*.7})`;x.beginPath();x.arc(p[0],p[1],1.5+f*2.5,0,7);x.fill()}}
function frame(t){x.clearRect(0,0,W,H);const s=RM?.3:1,R=Math.min(W,H)*.36,px=(mx/W-.5)*1.2,py=(my/H-.5)*.8;x.lineWidth=1.4;x.globalCompositeOperation='lighter';
 draw(1,t*.0004*s+px,.4+py,205,R);draw(.48,-t*.0007*s+px,-.3+py,285,R);x.globalCompositeOperation='source-over'}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
