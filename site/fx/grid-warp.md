# Grid Warp (Cursor & Trails)

> A fine grid that bulges outward around the pointer like a lens pressed into fabric.

Source: https://promptium-jet.vercel.app/fx/grid-warp.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#grid-warp · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, grid, distortion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `G`: grid spacing
- `R`: lens radius
- `.55`: bulge strength (negative pinches inward)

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
const G=34,R=120;
function disp(px,py){const dx=px-mx,dy=py-my,k=Math.exp(-(dx*dx+dy*dy)/(2*R*R))*.55;return [px+dx*k,py+dy*k]}
function frame(){x.clearRect(0,0,W,H);const g=x.createRadialGradient(mx,my,0,mx,my,R*2);g.addColorStop(0,'#0a84ff22');g.addColorStop(1,'#0a84ff00');x.fillStyle=g;x.fillRect(0,0,W,H);
 const ox=(W%G)/2,oy=(H%G)/2;x.lineWidth=1;x.strokeStyle='#ffffff2e';
 for(let gy=oy;gy<=H;gy+=G){x.beginPath();for(let gx=0;gx<=W+8;gx+=8){const [a,b]=disp(gx,gy);gx?x.lineTo(a,b):x.moveTo(a,b)}x.stroke()}
 for(let gx=ox;gx<=W;gx+=G){x.beginPath();for(let gy=0;gy<=H+8;gy+=8){const [a,b]=disp(gx,gy);gy?x.lineTo(a,b):x.moveTo(a,b)}x.stroke()}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
