# Bezel Ring Cursor (Cursor & Trails)

> A dive-watch bezel trails the pointer on a spring, its sixty-minute scale turning as it travels and widening slightly with speed, over a sunburst dial.

Source: https://promptium-jet.vercel.app/fx/bezel-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bezel-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, watchmaking, ring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `46`: bezel radius
- `.004`: rotation per pixel of travel
- `.12 / .74`: follow spring and damping

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:repeating-conic-gradient(from 0deg at 50% 50%,#121826 0 1deg,#0c1018 1deg 2deg)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
let px=mx,py=my,vx=0,vy=0,ang=0,s=1;
function frame(){x.clearRect(0,0,W,H);vx=(vx+(mx-px)*.12)*.74;vy=(vy+(my-py)*.12)*.74;px+=vx;py+=vy;const sp=Math.hypot(vx,vy);ang+=sp*.004+(RM?0:.0015);s+=((1+Math.min(sp,30)/60)-s)*.1;
 const R=46*s;x.save();x.translate(px,py);x.rotate(ang);x.fillStyle='rgba(12,16,24,.55)';x.beginPath();x.arc(0,0,R+16,0,7);x.arc(0,0,R-16,0,7,true);x.fill();
 x.strokeStyle='rgba(201,169,110,.4)';x.lineWidth=1;x.beginPath();x.arc(0,0,R+16,0,7);x.stroke();x.beginPath();x.arc(0,0,R-16,0,7);x.stroke();
 for(let i=0;i<60;i++){const a=i*Math.PI/30-Math.PI/2,big=i%5===0;x.strokeStyle=big?'#e5cd98':'rgba(229,205,152,.5)';x.lineWidth=big?1.6:.8;x.beginPath();x.moveTo(Math.cos(a)*(R+14),Math.sin(a)*(R+14));x.lineTo(Math.cos(a)*(R+(big?6:10)),Math.sin(a)*(R+(big?6:10)));x.stroke()}
 x.fillStyle='#e5cd98';x.font='8px Georgia,serif';x.textAlign='center';x.textBaseline='middle';for(let i=1;i<6;i++){const a=i*Math.PI/3-Math.PI/2;x.save();x.translate(Math.cos(a)*(R-6),Math.sin(a)*(R-6));x.rotate(a+Math.PI/2);x.fillText(String(i*10),0,0);x.restore()}
 x.beginPath();x.moveTo(0,-R+2);x.lineTo(-5,-R-6);x.lineTo(5,-R-6);x.closePath();x.fill();x.restore();
 x.fillStyle='#f3eee4';x.beginPath();x.arc(mx,my,2.5,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
