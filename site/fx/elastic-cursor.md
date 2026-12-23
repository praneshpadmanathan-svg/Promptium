# Elastic Cursor (Cursor & Trails)

> A ring cursor that springs after the pointer and stretches along its direction of travel, squashing back round when it stops.

Source: https://promptium-jet.vercel.app/fx/elastic-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#elastic-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.16 / .7`: spring stiffness and damping
- `/32`: how much speed stretches the ring
- `20`: ring radius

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
let px=W/2,py=H/2,vx=0,vy=0;
function frame(){x.clearRect(0,0,W,H);x.fillStyle='#ffffff14';for(let gx=14;gx<W;gx+=28)for(let gy=14;gy<H;gy+=28)x.fillRect(gx,gy,1.5,1.5);
 vx=(vx+(mx-px)*.16)*.7;vy=(vy+(my-py)*.16)*.7;px+=vx;py+=vy;const sp=Math.min(Math.hypot(vx,vy),40),s=1+sp/32;
 x.save();x.translate(px,py);x.rotate(Math.atan2(vy,vx));x.scale(s,1/Math.sqrt(s));x.beginPath();x.arc(0,0,20,0,7);x.fillStyle='#ffffff10';x.fill();x.lineWidth=1.5/Math.sqrt(s);x.strokeStyle='#f5f5f7';x.stroke();x.restore();
 x.fillStyle='#0a84ff';x.beginPath();x.arc(mx,my,4,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
