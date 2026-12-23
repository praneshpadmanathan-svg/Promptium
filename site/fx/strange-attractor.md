# Strange Attractor (3D)

> A Lorenz attractor draws its endless butterfly trail in glowing color while the whole figure turns in 3D.

Source: https://promptium-jet.vercel.app/fx/strange-attractor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#strange-attractor · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, math, generative

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `Sg / Rh / Bt`: Lorenz parameters (10, 28, 8/3)
- `MAX`: trail length in points
- `hue range`: 190 to 320 along the trail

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
const MAX=4200,Sg=10,Rh=28,Bt=8/3,dt=.0055;let p=[.1,0,0];const P=[];
function frame(t){const sp=RM?2:6;for(let k=0;k<sp;k++){const [X,Y,Z]=p;p=[X+Sg*(Y-X)*dt,Y+(X*(Rh-Z)-Y)*dt,Z+(X*Y-Bt*Z)*dt];P.push([p[0]/22,-(p[2]-25)/22,p[1]/22])}while(P.length>MAX)P.shift();
 x.clearRect(0,0,W,H);const ay=t*.00022+(mx/W-.5)*1.4,ax=(my/H-.5)*.8,R=Math.min(W,H)*.42;x.globalCompositeOperation='lighter';x.lineWidth=1;const CH=60;
 for(let s=0;s<P.length-1;s+=CH){x.beginPath();for(let i=s;i<=Math.min(s+CH,P.length-1);i++){const q=proj(rot(P[i],ay,ax),R,4);i===s?x.moveTo(q[0],q[1]):x.lineTo(q[0],q[1])}const u=s/MAX;x.strokeStyle=`hsla(${190+u*130},90%,62%,${.15+u*.6})`;x.stroke()}
 const h=proj(rot(P[P.length-1],ay,ax),R,4);x.fillStyle='#fff';x.beginPath();x.arc(h[0],h[1],2.5,0,7);x.fill();x.globalCompositeOperation='source-over'}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
