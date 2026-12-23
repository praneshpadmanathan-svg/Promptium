# Arc Globe (3D)

> A dotted globe turns slowly while glowing arcs launch between random points on its surface and fade away.

Source: https://promptium-jet.vercel.app/fx/arc-globe.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#arc-globe · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, globe, data

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `la step (5)`: density of the latitude dot rings
- `520 (ms)`: how often a new arc launches
- `.22`: arc height above the surface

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
const D=[];for(let la=-80;la<=80;la+=5){const c=Math.cos(la*Math.PI/180),n=Math.max(6,Math.floor(c*64));for(let k=0;k<n;k++){const lo=k/n*Math.PI*2;D.push([c*Math.cos(lo),Math.sin(la*Math.PI/180),c*Math.sin(lo)])}}
let ARCS=[],last=0;const rnd=()=>{const u=Math.random()*2-1,a=Math.random()*6.2832,r=Math.sqrt(1-u*u);return[r*Math.cos(a),u,r*Math.sin(a)]};
function slerp(a,b,s){const dt=Math.max(-1,Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2])),om=Math.acos(dt),so=Math.sin(om)||1,k1=Math.sin((1-s)*om)/so,k2=Math.sin(s*om)/so;return[a[0]*k1+b[0]*k2,a[1]*k1+b[1]*k2,a[2]*k1+b[2]*k2]}
function frame(t){x.clearRect(0,0,W,H);const sp=RM?.3:1,ay=t*.00018*sp+(mx/W-.5)*1.2,ax=-.3+(my/H-.5)*.6,R=Math.min(W,H)*.36;
 const g=x.createRadialGradient(W/2,H/2,R*.6,W/2,H/2,R*1.35);g.addColorStop(0,'#0a84ff1f');g.addColorStop(1,'#0a84ff00');x.fillStyle=g;x.fillRect(0,0,W,H);
 for(const p of D){const q=rot(p,ay,ax),s=proj(q,R,4);const f=q[2]<0?.85:.12;x.fillStyle=`rgba(160,200,255,${f})`;x.fillRect(s[0]-.8,s[1]-.8,1.6*s[2],1.6*s[2])}
 if(t-last>520&&ARCS.length<9){last=t;let a=rnd(),b=rnd();ARCS.push({a,b,t0:t,dur:2200,h:200+Math.random()*60})}
 x.lineCap='round';for(let i=ARCS.length-1;i>=0;i--){const A=ARCS[i],u=(t-A.t0)/A.dur,hd=Math.min(1,u*1.6),tl=Math.max(0,(u-.45)*1.8);if(tl>=1){ARCS.splice(i,1);continue}
  const om=Math.acos(Math.max(-1,Math.min(1,A.a[0]*A.b[0]+A.a[1]*A.b[1]+A.a[2]*A.b[2])));x.beginPath();let first=true,hp=null;
  for(let k=0;k<=40;k++){const s=tl+(hd-tl)*k/40,p=slerp(A.a,A.b,s),e=1+.22*om*Math.sin(Math.PI*s),q=rot([p[0]*e,p[1]*e,p[2]*e],ay,ax),pp=proj(q,R,4);first?x.moveTo(pp[0],pp[1]):x.lineTo(pp[0],pp[1]);first=false;hp=pp}
  x.strokeStyle=`hsla(${A.h},95%,68%,.85)`;x.lineWidth=1.6;x.stroke();if(hd<1&&hp){x.fillStyle='#fff';x.beginPath();x.arc(hp[0],hp[1],2.2,0,7);x.fill()}}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
