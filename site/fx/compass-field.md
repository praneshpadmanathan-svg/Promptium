# Compass Field (Cursor & Trails)

> A field of short needles that all turn to point at the pointer, growing brighter and longer as it nears.

Source: https://promptium-jet.vercel.app/fx/compass-field.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#compass-field · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, field, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `G`: needle spacing
- `420`: reach of the pointer's influence in px
- `.18`: how quickly needles turn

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
const G=30;let A=null;function onSize(){A=null}
function frame(){x.clearRect(0,0,W,H);x.lineCap='round';const cols=Math.ceil(W/G),rows=Math.ceil(H/G);if(!A||A.length!==cols*rows)A=new Float32Array(cols*rows);
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const gx=i*G+G/2,gy=j*G+G/2,dx=mx-gx,dy=my-gy,dd=Math.hypot(dx,dy),k=Math.max(0,1-dd/420),idx=j*cols+i;
  let a=Math.atan2(dy,dx),cur=A[idx],df=Math.atan2(Math.sin(a-cur),Math.cos(a-cur));cur+=df*.18;A[idx]=cur;const l=5+k*8,ca=Math.cos(cur)*l,sa=Math.sin(cur)*l;
  x.strokeStyle=`rgba(${Math.round(245-k*120)},${Math.round(245-k*60)},255,${.16+k*.75})`;x.lineWidth=1.4+k*1.2;x.beginPath();x.moveTo(gx-ca,gy-sa);x.lineTo(gx+ca,gy+sa);x.stroke()}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
