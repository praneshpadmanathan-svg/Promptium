# Pulse Grid Floor (Backgrounds)

> A dark perspective grid floor scrolls toward a violet horizon glow while light packets race down its lanes toward the viewer.

Source: https://promptium-jet.vercel.app/fx/pulse-grid-floor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pulse-grid-floor · Library: https://promptium-jet.vercel.app

Tags: canvas, grid, perspective, hero, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `f = h*.55`: camera focal length (grid steepness)
- `R()<.08`: how often new packets launch
- `hue 250 / 190`: packet colours, violet and cyan

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#04050a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],lt=0;
function spawn(z){P.push({i:Math.round((R()-.5)*18),z:z??30,v:5+R()*7,hue:R()<.55?250:190})}
onsize=()=>{P=[];for(let k=0;k<10;k++)spawn(2+R()*26)};
function frame(){const cx=w/2,hz=h*.38,f=h*.55,dt=Math.min(.05,Math.max(0,T-lt));lt=T;
 x.fillStyle='#04050a';x.fillRect(0,0,w,h);
 let g=x.createRadialGradient(cx,hz,0,cx,hz,w*.75);g.addColorStop(0,'rgba(124,108,255,.42)');g.addColorStop(.35,'rgba(60,80,200,.12)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const pr=(X,Z)=>[cx+X/Z*f,hz+1.2/Z*f];
 const lg=x.createLinearGradient(0,hz,0,h);lg.addColorStop(0,'rgba(140,150,255,0)');lg.addColorStop(.2,'rgba(140,150,255,.16)');lg.addColorStop(1,'rgba(150,160,255,.5)');
 x.strokeStyle=lg;x.lineWidth=d;x.beginPath();
 for(let i=-40;i<=40;i++){const a=pr(i,60),b=pr(i,.3);x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1])}
 const off=(T*1.6)%1;for(let k=0;k<60;k++){const Z=.3+k+1-off;const y=pr(0,Z)[1];if(y>h)continue;x.moveTo(0,y);x.lineTo(w,y)}x.stroke();
 if(R()<.08)spawn();x.globalCompositeOperation='lighter';x.lineCap='round';
 for(let j=P.length-1;j>=0;j--){const p=P[j];p.z-=p.v*dt;if(p.z<.45){P.splice(j,1);continue}
  const a=pr(p.i,p.z),b=pr(p.i,p.z+1.6),s=Math.min(1,3/p.z);
  const sg=x.createLinearGradient(b[0],b[1],a[0],a[1]);sg.addColorStop(0,`hsla(${p.hue},100%,70%,0)`);sg.addColorStop(1,`hsla(${p.hue},100%,75%,${.9*s})`);
  x.strokeStyle=sg;x.lineWidth=(1+2.2*s)*d;x.beginPath();x.moveTo(b[0],b[1]);x.lineTo(a[0],a[1]);x.stroke();
  x.fillStyle=`hsla(${p.hue},100%,82%,${s})`;x.beginPath();x.arc(a[0],a[1],(1.4+3*s)*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over';
 const hl=x.createLinearGradient(0,0,w,0);hl.addColorStop(0,'rgba(180,170,255,0)');hl.addColorStop(.5,'rgba(200,190,255,.85)');hl.addColorStop(1,'rgba(180,170,255,0)');x.fillStyle=hl;x.fillRect(0,hz-d*.5,w,d);
 g=x.createLinearGradient(0,0,0,hz);g.addColorStop(0,'#04050a');g.addColorStop(1,'rgba(4,5,10,0)');x.fillStyle=g;x.fillRect(0,0,w,hz)}
function still(){for(let i=0;i<60;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
