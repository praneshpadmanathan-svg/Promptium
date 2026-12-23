# Pixel Trail (Cursor & Trails)

> Grid cells light up in cool blues wherever the pointer passes, then fade away like a slow afterimage.

Source: https://promptium-jet.vercel.app/fx/pixel-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pixel-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, grid, trail

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `S`: cell size
- `.955`: fade speed per frame
- `hsla hue range`: 200 to 250, cool blues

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
const S=26;let cols,rows,Lf,lx=null,ly=null;
function onSize(){cols=Math.ceil(W/S);rows=Math.ceil(H/S);Lf=new Float32Array(cols*rows)}
function hit(px,py){const i=Math.floor(px/S),j=Math.floor(py/S);if(i>=0&&j>=0&&i<cols&&j<rows)Lf[j*cols+i]=1}
function frame(){if(lx===null){lx=mx;ly=my}const n=Math.ceil(Math.hypot(mx-lx,my-ly)/(S/3))+1;for(let k=0;k<=n;k++)hit(lx+(mx-lx)*k/n,ly+(my-ly)*k/n);lx=mx;ly=my;
 x.clearRect(0,0,W,H);for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const k=j*cols+i,v=Lf[k];if(v<.01)continue;Lf[k]=v*.955;
  x.fillStyle=`hsla(${200+v*50},90%,${52+v*20}%,${v})`;x.beginPath();x.roundRect?x.roundRect(i*S+2,j*S+2,S-4,S-4,5):x.rect(i*S+2,j*S+2,S-4,S-4);x.fill()}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
