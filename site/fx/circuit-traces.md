# Circuit Traces (Backgrounds)

> Glowing circuit traces grow across a dark board, ending in pads, then slowly fade.

Source: https://promptium-jet.vercel.app/fx/circuit-traces.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#circuit-traces · Library: https://promptium-jet.vercel.app

Tags: canvas, background, tech, generative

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06140f}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let A=[],g=14,fr=0;const DIRS=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]];
onsize=()=>{g=14*d;x.fillStyle='#06140f';x.fillRect(0,0,w,h);A=[]};
function frame(){if(++fr%3)return;x.fillStyle='rgba(6,20,15,.02)';x.fillRect(0,0,w,h);
 if(A.length<26&&R()<.6){const k=(R()*4|0)*2,sx=Math.round(R()*w/g)*g,sy=Math.round(R()*h/g)*g;A.push({x:sx,y:sy,k,life:20+R()*60|0});x.fillStyle='rgba(120,255,190,.8)';x.fillRect(sx-2*d,sy-2*d,4*d,4*d)}
 x.lineWidth=2*d;x.lineCap='round';x.strokeStyle='rgba(80,220,160,.75)';
 for(let i=A.length-1;i>=0;i--){const a=A[i];if(R()<.12)a.k=(a.k+(R()<.5?1:7))%8;const D=DIRS[a.k],nx=a.x+D[0]*g,ny=a.y+D[1]*g;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(nx,ny);x.stroke();a.x=nx;a.y=ny;
  if(--a.life<0||nx<0||ny<0||nx>w||ny>h){x.fillStyle='#06140f';x.beginPath();x.arc(nx,ny,3.5*d,0,7);x.fill();x.strokeStyle='rgba(120,255,190,.9)';x.stroke();x.strokeStyle='rgba(80,220,160,.75)';A.splice(i,1)}}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
