# Grid Cursor Glow (Cursor & Trails)

> Grid lines brighten in a soft indigo radius around the pointer, intersections sprout plus marks and the hovered cell snaps a highlight with live coordinates.

Source: https://promptium-jet.vercel.app/fx/grid-cursor-glow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#grid-cursor-glow · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, grid, glow, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `G`: grid cell size
- `RR`: glow radius around the pointer
- `.3`: how quickly the cell highlight snaps

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07070b}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const G=40;let hx=0,hy=0;
function lines(){x.beginPath();for(let gx=.5;gx<W;gx+=G){x.moveTo(gx,0);x.lineTo(gx,H)}for(let gy=.5;gy<H;gy+=G){x.moveTo(0,gy);x.lineTo(W,gy)}x.stroke()}
function frame(){x.clearRect(0,0,W,H);const RR=190;const glow=x.createRadialGradient(mx,my,0,mx,my,RR*1.4);glow.addColorStop(0,'rgba(99,102,241,.16)');glow.addColorStop(1,'rgba(99,102,241,0)');x.fillStyle=glow;x.fillRect(0,0,W,H);
 x.lineWidth=1;x.strokeStyle='rgba(255,255,255,.055)';lines();const g=x.createRadialGradient(mx,my,0,mx,my,RR);g.addColorStop(0,'rgba(165,180,252,.85)');g.addColorStop(1,'rgba(165,180,252,0)');x.strokeStyle=g;lines();
 for(let gx=0;gx<=W;gx+=G)for(let gy=0;gy<=H;gy+=G){const dd=Math.hypot(gx-mx,gy-my);if(dd>RR)continue;const a=1-dd/RR,s=2+a*4;x.strokeStyle=`rgba(224,231,255,${a})`;x.beginPath();x.moveTo(gx-s+.5,gy+.5);x.lineTo(gx+s+.5,gy+.5);x.moveTo(gx+.5,gy-s+.5);x.lineTo(gx+.5,gy+s+.5);x.stroke()}
 const cx=Math.floor(mx/G)*G,cy=Math.floor(my/G)*G;hx+=(cx-hx)*.3;hy+=(cy-hy)*.3;x.fillStyle='rgba(129,140,248,.14)';x.fillRect(hx,hy,G,G);x.strokeStyle='rgba(199,210,254,.9)';x.strokeRect(hx+.5,hy+.5,G,G);
 const s=`x ${Math.round(mx)}  y ${Math.round(my)}`;x.font='500 11px ui-monospace,Menlo,monospace';const tw=x.measureText(s).width;x.fillStyle='rgba(15,15,30,.9)';x.beginPath();x.roundRect(mx+16,my+16,tw+14,22,6);x.fill();x.strokeStyle='rgba(165,180,252,.4)';x.stroke();x.fillStyle='#e0e7ff';x.fillText(s,mx+23,my+31)}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
