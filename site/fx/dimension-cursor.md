# Dimension Lines Cursor (Cursor & Trails)

> On an architect's floor plan the pointer becomes a drafting crosshair that measures to the walls of whichever room it is in, with ticked dimension lines and live millimetre labels.

Source: https://promptium-jet.vercel.app/fx/dimension-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dimension-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, architecture, measure

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RO`: rooms as fractions of the viewport plus a label
- `*10`: pixels to millimetres scale
- `#a87b35`: dimension line color

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:linear-gradient(#0000 calc(100% - 1px),#2a272312 0) 0 0/24px 24px,linear-gradient(90deg,#0000 calc(100% - 1px),#2a272312 0) 0 0/24px 24px,#f1ece2}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const RO=[[.07,.1,.38,.48,'Salon'],[.38,.1,.93,.42,'Gallery'],[.38,.42,.66,.9,'Atelier'],[.66,.42,.93,.9,'Library'],[.07,.48,.38,.9,'Garden room']];let px=mx,py=my;
function dim(x1,y1,x2,y2,hz){const L2=Math.round(Math.hypot(x2-x1,y2-y1)*10);if(L2<120)return;x.strokeStyle='#a87b35';x.lineWidth=1;x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);
 [[x1,y1],[x2,y2]].forEach(p=>{x.moveTo(p[0]-4,p[1]+4);x.lineTo(p[0]+4,p[1]-4)});x.stroke();const t=L2.toLocaleString('en-US')+' mm',mxx=(x1+x2)/2,myy=(y1+y2)/2;
 x.font='10px ui-monospace,Menlo,monospace';const w=x.measureText(t).width+8;x.fillStyle='#f1ece2';x.fillRect(mxx-w/2,myy-7,w,14);x.fillStyle='#a87b35';x.textAlign='center';x.textBaseline='middle';x.fillText(t,mxx,myy+.5)}
function frame(){px+=(mx-px)*.25;py+=(my-py)*.25;x.clearRect(0,0,W,H);let cur=null;
 RO.forEach(r=>{const a=r[0]*W,b=r[1]*H,c=r[2]*W,e=r[3]*H,inn=px>a&&px<c&&py>b&&py<e;if(inn)cur=[a,b,c,e];x.fillStyle=inn?'rgba(168,123,53,.07)':'rgba(0,0,0,0)';x.fillRect(a,b,c-a,e-b);
  x.strokeStyle='#2a2723';x.lineWidth=2.5;x.strokeRect(a,b,c-a,e-b);x.fillStyle='#6d665c';x.font='italic 13px Georgia,serif';x.textAlign='left';x.textBaseline='top';x.fillText(r[4],a+10,b+10)});
 const [a,b,c,e]=cur||[0,0,W,H];dim(a+2,py,px-10,py);dim(px+10,py,c-2,py);dim(px,b+2,px,py-10);dim(px,py+10,px,e-2);
 x.strokeStyle='#2a2723';x.lineWidth=1;x.beginPath();x.arc(px,py,6,0,7);x.moveTo(px-12,py);x.lineTo(px+12,py);x.moveTo(px,py-12);x.lineTo(px,py+12);x.stroke()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
