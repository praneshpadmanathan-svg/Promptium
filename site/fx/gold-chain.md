# Gold Chain (3D)

> A heavy gold chain of interlocking oval links hangs in a gentle catenary and sways, rendered as shaded tubes with specular sheen that turns toward the pointer.

Source: https://promptium-jet.vercel.app/fx/gold-chain.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gold-chain · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, jewellery, metal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NL / SPC`: number of links and spacing
- `A / B`: link oval radii
- `.42`: catenary sag

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(circle at 50% 40%,#1f1a14,#070605 70%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
const NL=9,SPC=.36,A=.25,B=.13,NS=40;const L=[-.35,-.6,-.72],lm=Math.hypot(...L);for(let i=0;i<3;i++)L[i]/=lm;const HV=[L[0],L[1],L[2]-1],hm=Math.hypot(...HV);for(let i=0;i<3;i++)HV[i]/=hm;
function frame(t){x.clearRect(0,0,W,H);const tt=t*.001*(RM?.2:1),ay=Math.sin(tt*.35)*.5+(mx/W-.5)*.9,ax=.12+(my/H-.5)*.4,R=Math.min(W,H)*.38,S2=[];
 for(let l=0;l<NL;l++){const cx=(l-(NL-1)/2)*SPC,cy=.35-.42*cx*cx,tl=Math.atan(-.84*cx),sw=Math.sin(tt*1.1+l*.5)*.14,odd=l%2,c=Math.cos(tl),s=Math.sin(tl),c2=Math.cos(sw),s2=Math.sin(sw);
  const T=(px,py,pz,tr)=>{if(odd){pz=py;py=0}const X=px*c-py*s,Y=px*s+py*c,Y2=Y*c2-pz*s2,Z2=Y*s2+pz*c2;return tr?[X+cx,Y2+cy,Z2]:[X,Y2,Z2]};
  for(let k=0;k<NS;k++){const a0=k/NS*6.2832,a1=(k+1)/NS*6.2832,am=(a0+a1)/2,p0=rot(T(Math.cos(a0)*A,Math.sin(a0)*B,0,1),ay,ax),p1=rot(T(Math.cos(a1)*A,Math.sin(a1)*B,0,1),ay,ax),n=rot(T(Math.cos(am),Math.sin(am)*1.8,0,0),ay,ax),nm=Math.hypot(...n);
   S2.push([(p0[2]+p1[2])/2,p0,p1,n.map(v=>v/nm)])}}
 S2.sort((a,b)=>b[0]-a[0]);x.lineCap='round';
 S2.forEach(([z,p0,p1,n])=>{const a=proj(p0,R,3),b=proj(p1,R,3),df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),sp=Math.pow(Math.max(0,n[0]*HV[0]+n[1]*HV[1]+n[2]*HV[2]),22),w=.05*R*a[2];
  x.strokeStyle=`rgb(${Math.min(255,212*(.25+.75*df)+255*sp)|0},${Math.min(255,168*(.25+.75*df)+235*sp)|0},${Math.min(255,92*(.25+.75*df)+190*sp)|0})`;x.lineWidth=w;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke();
  if(sp>.08){x.strokeStyle=`rgba(255,248,226,${Math.min(1,sp*1.4).toFixed(3)})`;x.lineWidth=w*.3;x.beginPath();x.moveTo(a[0]-w*.12,a[1]-w*.18);x.lineTo(b[0]-w*.12,b[1]-w*.18);x.stroke()}})}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
