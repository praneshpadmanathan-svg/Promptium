# Silk Drape (3D)

> A champagne satin panel hangs from a gilt rod and ripples in a soft breeze with real cloth physics; the pointer pushes into it and the sheen moves across the folds.

Source: https://promptium-jet.vercel.app/fx/silk-drape.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#silk-drape · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, cloth, physics

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NX / NY`: cloth resolution
- `.22`: breeze strength
- `90 (px)`: pointer push radius

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 35%,#2a221a,#0a0806 70%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const NX=26,NY=18;let Pn=[],sp=10,ox=0,oy=0,pmx=mx,pmy=my;const id=(i,j)=>j*NX+i;
function onSize(){sp=Math.min(W*.62/(NX-1),H*.7/(NY-1));ox=(W-sp*(NX-1))/2;oy=H*.12;Pn=[];for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const X=ox+i*sp,Y=oy+j*sp;Pn.push({x:X,y:Y,z:0,px:X,py:Y,pz:0,pin:j===0})}}
function con(a,b){const dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,dd=Math.sqrt(dx*dx+dy*dy+dz*dz)||1,df=(dd-sp)/dd,wa=a.pin?0:b.pin?1:.5,wb=b.pin?0:a.pin?1:.5;a.x+=dx*df*wa;a.y+=dy*df*wa;a.z+=dz*df*wa;b.x-=dx*df*wb;b.y-=dy*df*wb;b.z-=dz*df*wb}
const L=[-.3,-.45,-.84],lm=Math.hypot(...L);for(let i=0;i<3;i++)L[i]/=lm;const HV=[L[0],L[1],L[2]-1],hm=Math.hypot(...HV);for(let i=0;i<3;i++)HV[i]/=hm;
function frame(t){const vmx=mx-pmx,vmy=my-pmy;pmx=mx;pmy=my;const wd=RM?.25:1;
 for(const p of Pn){if(p.pin)continue;const vx=(p.x-p.px)*.985,vy=(p.y-p.py)*.985,vz=(p.z-p.pz)*.985;p.px=p.x;p.py=p.y;p.pz=p.z;
  p.x+=vx;p.y+=vy+.3;p.z+=vz+(Math.sin(t*.0011+p.x*.012)*.5+Math.sin(t*.0023+p.y*.02)*.3)*wd*.22;const dx=p.x-mx,dy=p.y-my,dd=dx*dx+dy*dy;if(dd<8100){const f=1-Math.sqrt(dd)/90;p.z+=f*2.5;p.x+=vmx*f*.25;p.y+=vmy*f*.25}}
 for(let it=0;it<4;it++)for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const a=Pn[id(i,j)];if(i<NX-1)con(a,Pn[id(i+1,j)]);if(j<NY-1)con(a,Pn[id(i,j+1)])}
 const f=700,cy=H*.3,P2=Pn.map(p=>{const s=f/(f+p.z);return [W/2+(p.x-W/2)*s,cy+(p.y-cy)*s]}),Q=[];
 for(let j=0;j<NY-1;j++)for(let i=0;i<NX-1;i++){const a=Pn[id(i,j)],b=Pn[id(i+1,j)],c=Pn[id(i,j+1)],e=Pn[id(i+1,j+1)],ux=b.x-a.x,uy=b.y-a.y,uz=b.z-a.z,vx=c.x-a.x,vy=c.y-a.y,vz=c.z-a.z;let nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;const m=Math.hypot(nx,ny,nz)||1;nx/=m;ny/=m;nz/=m;
  const df=Math.abs(nx*L[0]+ny*L[1]+nz*L[2]),sh=Math.pow(Math.abs(nx*HV[0]+ny*HV[1]+nz*HV[2]),14),r=Math.min(255,228*(.28+.72*df)+120*sh),g=Math.min(255,203*(.28+.72*df)+110*sh),bb=Math.min(255,156*(.28+.72*df)+90*sh);
  Q.push([(a.z+b.z+c.z+e.z)/4,[id(i,j),id(i+1,j),id(i+1,j+1),id(i,j+1)],`rgb(${r|0},${g|0},${bb|0})`])}
 Q.sort((a,b)=>b[0]-a[0]);x.clearRect(0,0,W,H);x.lineJoin='round';Q.forEach(q=>{x.beginPath();q[1].forEach((k,n)=>n?x.lineTo(P2[k][0],P2[k][1]):x.moveTo(P2[k][0],P2[k][1]));x.closePath();x.fillStyle=q[2];x.strokeStyle=q[2];x.lineWidth=.7;x.fill();x.stroke()});
 const rg=x.createLinearGradient(0,oy-6,0,oy+2);rg.addColorStop(0,'#f6e4b4');rg.addColorStop(1,'#8a6a32');x.fillStyle=rg;x.fillRect(ox-26,oy-6,sp*(NX-1)+52,7);x.beginPath();x.arc(ox-28,oy-2.5,6,0,7);x.arc(ox+sp*(NX-1)+28,oy-2.5,6,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
