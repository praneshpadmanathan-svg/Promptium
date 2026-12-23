# Zen Rake Trail (Cursor & Trails)

> The pointer drags a five-tine rake through fine raked sand, cutting parallel grooves with lit edges that slowly settle smooth again.

Source: https://promptium-jet.vercel.app/fx/zen-rake-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#zen-rake-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, trail, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N / GAP`: number of tines and spacing
- `fc%4 / .03`: how quickly the sand settles
- `sand colors`: #e3dac6 base and grain tones

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e3dac6}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
let SA,TR,tr,fc=0,ang=0,lx=mx,ly=my,PV=null;const N=5,GAP=7;
function onSize(){SA=document.createElement('canvas');SA.width=W*d;SA.height=H*d;const g=SA.getContext('2d');g.setTransform(d,0,0,d,0,0);g.fillStyle='#e3dac6';g.fillRect(0,0,W,H);
 const n=Math.min(30000,W*H/40);for(let i=0;i<n;i++){g.fillStyle=Math.random()<.5?'rgba(255,252,240,.5)':'rgba(120,105,80,.22)';g.fillRect(Math.random()*W,Math.random()*H,1,1)}
 TR=document.createElement('canvas');TR.width=W*d;TR.height=H*d;tr=TR.getContext('2d');tr.setTransform(d,0,0,d,0,0);tr.drawImage(SA,0,0,W,H);tr.lineCap='round';PV=null}
function frame(){const dx=mx-lx,dy=my-ly,mv=Math.hypot(dx,dy);
 if(mv>.8){const ta=Math.atan2(dy,dx);let df=ta-ang;df=Math.atan2(Math.sin(df),Math.cos(df));ang+=df*.3;const nx=-Math.sin(ang),ny=Math.cos(ang),P=[];
  for(let k=0;k<N;k++){const o=(k-(N-1)/2)*GAP;P.push([mx+nx*o,my+ny*o])}
  if(PV&&mv<80)for(let k=0;k<N;k++){const a=PV[k],b=P[k];tr.strokeStyle='rgba(255,251,240,.7)';tr.lineWidth=1.2;tr.beginPath();tr.moveTo(a[0]-1,a[1]-1);tr.lineTo(b[0]-1,b[1]-1);tr.stroke();tr.strokeStyle='rgba(120,104,78,.5)';tr.lineWidth=2.6;tr.beginPath();tr.moveTo(a[0]+.6,a[1]+.6);tr.lineTo(b[0]+.6,b[1]+.6);tr.stroke()}
  PV=P;lx=mx;ly=my}
 if(++fc%4===0){tr.globalAlpha=RM?.08:.03;tr.drawImage(SA,0,0,W,H);tr.globalAlpha=1}
 x.drawImage(TR,0,0,W,H);const nx=-Math.sin(ang),ny=Math.cos(ang),hw=(N-1)/2*GAP+6;x.strokeStyle='#7a5c3a';x.lineWidth=3;x.lineCap='round';x.beginPath();x.moveTo(mx-nx*hw,my-ny*hw);x.lineTo(mx+nx*hw,my+ny*hw);x.stroke()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
