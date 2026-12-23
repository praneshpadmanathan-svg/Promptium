# Faceted Gem (3D)

> A brilliant-cut stone with table, crown and pavilion facets turns under a key light; each facet is flat-shaded with fire and specular flashes that glint as it rotates.

Source: https://promptium-jet.vercel.app/fx/faceted-gem.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#faceted-gem · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, gem, jewellery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TN / GN`: table and girdle vertex counts
- `L`: key light direction
- `fire term`: fake internal reflections per facet

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(circle at 50% 45%,#202634,#06070a 65%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
const V=[],F2=[],TN=8,GN=16;for(let j=0;j<TN;j++){const a=j/TN*6.2832;V.push([Math.cos(a)*.56,-.4,Math.sin(a)*.56])}for(let i=0;i<GN;i++){const a=i/GN*6.2832;V.push([Math.cos(a),0,Math.sin(a)])}V.push([0,1.05,0]);const CU=V.length-1,G0=TN;
F2.push([...Array(TN).keys()]);for(let j=0;j<TN;j++){const j1=(j+1)%TN,g0=G0+2*j,g1=G0+2*j+1,g2=G0+(2*j+2)%GN;F2.push([j,g1,g0],[j,j1,g1],[j1,g2,g1])}for(let i=0;i<GN;i++)F2.push([G0+i,G0+(i+1)%GN,CU]);
const L=[-.4,-.7,-.6],lm=Math.hypot(...L);for(let i=0;i<3;i++)L[i]/=lm;const HV=[L[0],L[1],L[2]-1],hm=Math.hypot(...HV);for(let i=0;i<3;i++)HV[i]/=hm;
function frame(t){x.clearRect(0,0,W,H);const sp=RM?.3:1,ay=t*.00035*sp+(mx/W-.5)*1.4,ax=.42+(my/H-.5)*.7,R=Math.min(W,H)*.28,Q=V.map(p=>rot(p,ay,ax)),Pp=Q.map(q=>proj(q,R,4)),out=[];
 const sg=x.createRadialGradient(W/2,H/2+R*1.45,0,W/2,H/2+R*1.45,R*1.1);sg.addColorStop(0,'rgba(140,170,230,.16)');sg.addColorStop(1,'rgba(140,170,230,0)');x.fillStyle=sg;x.fillRect(0,0,W,H);
 F2.forEach((f,fi)=>{const a=Q[f[0]],b=Q[f[1]],c=Q[f[2]];let n=[(b[1]-a[1])*(c[2]-a[2])-(b[2]-a[2])*(c[1]-a[1]),(b[2]-a[2])*(c[0]-a[0])-(b[0]-a[0])*(c[2]-a[2]),(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])];
  let cx=0,cy=0,cz=0;f.forEach(i=>{cx+=Q[i][0];cy+=Q[i][1];cz+=Q[i][2]});cx/=f.length;cy/=f.length;cz/=f.length;if(n[0]*cx+n[1]*cy+n[2]*cz<0)n=n.map(v=>-v);const m=Math.hypot(...n)||1;n=n.map(v=>v/m);if(n[2]>.02)return;out.push([cz,f,n,fi])});
 out.sort((a,b)=>b[0]-a[0]);x.lineJoin='round';
 out.forEach(([cz,f,n,fi])=>{const df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),spc=Math.pow(Math.max(0,n[0]*HV[0]+n[1]*HV[1]+n[2]*HV[2]),40),fire=.5+.5*Math.sin(fi*2.7+ay*3),l=Math.min(97,12+df*30+fire*34+spc*55),h=200+40*Math.sin(fi*1.3+ay*2);
  x.beginPath();f.forEach((i,k)=>k?x.lineTo(Pp[i][0],Pp[i][1]):x.moveTo(Pp[i][0],Pp[i][1]));x.closePath();x.fillStyle=`hsl(${h|0},${(22+fire*20)|0}%,${l|0}%)`;x.fill();x.strokeStyle='rgba(255,255,255,.2)';x.lineWidth=.6;x.stroke();
  if(spc>.6){let px=0,py=0;f.forEach(i=>{px+=Pp[i][0];py+=Pp[i][1]});px/=f.length;py/=f.length;const s=(spc-.6)*2.5,r=6+s*10;x.strokeStyle=`rgba(255,255,255,${s.toFixed(3)})`;x.lineWidth=1;x.beginPath();x.moveTo(px-r,py);x.lineTo(px+r,py);x.moveTo(px,py-r);x.lineTo(px,py+r);x.stroke()}})}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
