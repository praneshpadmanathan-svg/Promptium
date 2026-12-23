# Tesseract (3D)

> A four-dimensional hypercube rotates through 4D space and is projected to the screen, its inner and outer cubes folding through each other.

Source: https://promptium-jet.vercel.app/fx/tesseract.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tesseract · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, math, 4d

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `a / b speeds`: rotation in the XW and ZW planes
- `1.6/(2.6-W)`: 4D perspective strength
- `hue by w`: edge color shows depth in the fourth dimension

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
const V=[];for(let i=0;i<16;i++)V.push([i&1?1:-1,i&2?1:-1,i&4?1:-1,i&8?1:-1]);const E=[];for(let i=0;i<16;i++)for(let j=i+1;j<16;j++){const b=i^j;if(!(b&(b-1)))E.push([i,j])}
function frame(t){x.fillStyle='rgba(11,11,13,.3)';x.fillRect(0,0,W,H);const s=RM?.3:1,a=t*.0006*s,b=t*.00037*s,R=Math.min(W,H)*.2,ay=(mx/W-.5)*1.2+.5,ax=(my/H-.5)*.8+.3;
 const P=V.map(v=>{let [X,Y,Z,Wd]=v;let c=Math.cos(a),n=Math.sin(a);[X,Wd]=[X*c-Wd*n,X*n+Wd*c];c=Math.cos(b);n=Math.sin(b);[Z,Wd]=[Z*c-Wd*n,Z*n+Wd*c];
  const k=1.6/(2.6-Wd),q=rot([X*k,Y*k,Z*k],ay,ax),p=proj(q,R,5);p.push(Wd);return p});
 x.lineWidth=1.5;for(const [i,j] of E){const A=P[i],B=P[j],w=(A[3]+B[3])/2,u=(w+1.4)/2.8;x.strokeStyle=`hsla(${200+u*80},90%,${55+u*20}%,${.35+u*.55})`;x.beginPath();x.moveTo(A[0],A[1]);x.lineTo(B[0],B[1]);x.stroke()}
 for(const p of P){x.fillStyle='#f5f5f7';x.beginPath();x.arc(p[0],p[1],2+p[2]*1.2,0,7);x.fill()}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
