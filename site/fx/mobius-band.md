# Mobius Band (3D)

> A ribbon with a single twist rotates in 3D, drawn as fine ribs in shifting color with a highlight that runs along its only edge.

Source: https://promptium-jet.vercel.app/fx/mobius-band.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#mobius-band · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, math, ribbon

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NU`: number of ribs
- `.55`: half width of the band
- `hl speed`: how fast the highlight runs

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
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
const NU=150,NV=7;
function pt3(u,v){const r=1+v/2*Math.cos(u/2);return[r*Math.cos(u)*.62,v/2*Math.sin(u/2)*.62,r*Math.sin(u)*.62]}
function frame(t){x.clearRect(0,0,W,H);const s=RM?.3:1,ay=t*.0003*s+(mx/W-.5)*1.2,ax=.55+(my/H-.5)*.8,R=Math.min(W,H)*.42,hl=(t*.0009*s)%(Math.PI*4);x.lineCap='round';
 for(let i=0;i<NU;i++){const u=i/NU*Math.PI*2,a=proj(rot(pt3(u,-.55),ay,ax),R,3.5),b=proj(rot(pt3(u,.55),ay,ax),R,3.5),z=rot(pt3(u,0),ay,ax)[2],f=.2+.7*(1-(z+1)/2);
  const dh=Math.abs(((u*2-hl+Math.PI*6)%(Math.PI*4))-Math.PI*2),glow=Math.max(0,1-dh/.8);
  x.strokeStyle=`hsla(${(200+i/NU*140)%360},90%,${55+glow*30}%,${f})`;x.lineWidth=1.2+glow*1.5;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
 for(const v of [-.55,.55]){x.beginPath();for(let i=0;i<=NU;i++){const p=proj(rot(pt3(i/NU*Math.PI*2,v),ay,ax),R,3.5);i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1])}x.strokeStyle='#ffffff33';x.lineWidth=1;x.stroke()}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
