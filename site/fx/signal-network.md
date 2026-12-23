# Signal Network (Particles)

> A quiet network of nodes where pulses of light hop from link to link.

Source: https://promptium-jet.vercel.app/fx/signal-network.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#signal-network · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, network, tech

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07090d}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let N=[],E=[],Q=[],last=0;
onsize=()=>{N=[];E=[];Q=[];const n=Math.round(Math.max(14,Math.min(46,innerWidth*innerHeight/26000)));for(let i=0;i<n;i++)N.push({bx:R()*w,by:R()*h,x:0,y:0,ph:R()*6,g:0});
 for(let i=0;i<n;i++){const ds=N.map((q,j)=>[Math.hypot(q.bx-N[i].bx,q.by-N[i].by),j]).sort((a,b)=>a[0]-b[0]);for(let k=1;k<=2;k++){const j=ds[k][1];if(!E.some(e=>(e[0]===i&&e[1]===j)||(e[0]===j&&e[1]===i)))E.push([i,j])}}};
function frame(){x.clearRect(0,0,w,h);for(const q of N){q.x=q.bx+Math.sin(T*.3+q.ph)*10*d;q.y=q.by+Math.cos(T*.25+q.ph)*10*d;q.g*=.95}
 if(T-last>.35&&E.length&&Q.length<60){last=T;const e=E[R()*E.length|0];Q.push({a:e[0],b:e[1],u:0,hops:3})}
 x.strokeStyle='rgba(255,255,255,.08)';x.lineWidth=d;x.beginPath();for(const e of E){x.moveTo(N[e[0]].x,N[e[0]].y);x.lineTo(N[e[1]].x,N[e[1]].y)}x.stroke();
 for(let i=Q.length-1;i>=0;i--){const p=Q[i],A=N[p.a],B=N[p.b];p.u+=.012;const u0=Math.max(0,p.u-.18),u1=Math.min(1,p.u);const g=x.createLinearGradient(A.x+(B.x-A.x)*u0,A.y+(B.y-A.y)*u0,A.x+(B.x-A.x)*u1,A.y+(B.y-A.y)*u1);g.addColorStop(0,'rgba(124,196,255,0)');g.addColorStop(1,'rgba(124,196,255,.95)');x.strokeStyle=g;x.lineWidth=2*d;x.beginPath();x.moveTo(A.x+(B.x-A.x)*u0,A.y+(B.y-A.y)*u0);x.lineTo(A.x+(B.x-A.x)*u1,A.y+(B.y-A.y)*u1);x.stroke();
  if(p.u>=1){B.g=1;Q.splice(i,1);if(p.hops>0){const o=E.filter(e=>e[0]===p.b||e[1]===p.b).map(e=>e[0]===p.b?e[1]:e[0]).filter(j=>j!==p.a);if(o.length)Q.push({a:p.b,b:o[R()*o.length|0],u:0,hops:p.hops-1})}}}
 for(const q of N){x.fillStyle=`rgba(200,225,255,${.3+q.g*.65})`;x.beginPath();x.arc(q.x,q.y,(2+q.g*2.5)*d,0,7);x.fill()}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
