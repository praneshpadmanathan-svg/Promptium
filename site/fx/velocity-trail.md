# Velocity Trail (Cursor & Trails)

> The pointer leaves a tapered trail coloured by speed, from calm indigo to hot pink, with a tiny gauge riding beside it that reads out pixels per second.

Source: https://promptium-jet.vercel.app/fx/velocity-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#velocity-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, trail, speed, hud

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `48`: trail length in samples
- `2200`: speed (px/s) that counts as full scale
- `hue 245 + s*90`: colour ramp from slow to fast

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
const L=[];let sp=0,lx=null,ly=null,lt=0;
function frame(t){const dt=Math.max(.001,(t-lt)/1000);lt=t;if(lx===null){lx=mx;ly=my}const v=Math.hypot(mx-lx,my-ly)/dt;lx=mx;ly=my;sp+=(Math.min(v,3000)-sp)*.12;L.push([mx,my,Math.min(1,v/2200)]);if(L.length>48)L.shift();
 x.clearRect(0,0,W,H);x.lineCap='round';for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],k=i/L.length,s=b[2];x.strokeStyle=`hsla(${245+s*90},95%,${62+s*12}%,${k})`;x.lineWidth=1+k*7*(.4+s);x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
 const s=Math.min(1,sp/2200),gx=mx+30,gy=my-30,Rr=16;x.lineWidth=3;x.strokeStyle='rgba(255,255,255,.1)';x.beginPath();x.arc(gx,gy,Rr,Math.PI*.75,Math.PI*2.25);x.stroke();
 x.strokeStyle=`hsl(${245+s*90},95%,68%)`;x.beginPath();x.arc(gx,gy,Rr,Math.PI*.75,Math.PI*(.75+1.5*s));x.stroke();x.fillStyle='#e8e8f2';x.font='600 10px ui-monospace,Menlo,monospace';x.textAlign='center';x.textBaseline='middle';x.fillText(Math.round(sp),gx,gy);
 x.fillStyle='rgba(200,200,220,.55)';x.font='500 9px ui-monospace,Menlo,monospace';x.fillText('px/s',gx,gy+Rr+8);x.textAlign='left';x.fillStyle='#fff';x.beginPath();x.arc(mx,my,3,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
