# Plasma Globe (Particles)

> Glowing filaments crawl from a bright core to the glass; the pointer draws them in.

Source: https://promptium-jet.vercel.app/fx/plasma-globe.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#plasma-globe · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, electric, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05030a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let cx,cy,R0;onsize=()=>{cx=w/2;cy=h/2;R0=Math.min(w,h)*.38};
function nz(a,b){return Math.sin(a*1.7+b)*.5+Math.sin(a*3.1-b*1.3)*.3+Math.sin(a*5.3+b*.7)*.2}
function frame(){x.clearRect(0,0,w,h);let g=x.createRadialGradient(cx,cy,R0*.2,cx,cy,R0);g.addColorStop(0,'rgba(60,20,90,.35)');g.addColorStop(.85,'rgba(25,10,45,.25)');g.addColorStop(1,'rgba(160,120,255,.25)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,R0,0,7);x.fill();
 x.globalCompositeOperation='lighter';const F=8,pa=Math.atan2(m.y-cy,m.x-cx),near=m.x>0&&Math.hypot(m.x-cx,m.y-cy)<R0*1.6;
 for(let i=0;i<F;i++){let ta=i/F*6.283+nz(T*.3,i*2.1)*1.2;if(near&&i<3)ta=pa+(i-1)*.12;const ex=cx+Math.cos(ta)*R0*.97,ey=cy+Math.sin(ta)*R0*.97,nx=-(ey-cy)/R0,ny=(ex-cx)/R0;
  for(let pass=0;pass<2;pass++){x.strokeStyle=pass?'rgba(255,230,255,.85)':'rgba(190,110,255,.3)';x.lineWidth=(pass?1.2:5)*d;x.beginPath();x.moveTo(cx,cy);for(let k=1;k<=24;k++){const u=k/24,off=nz(u*6+i*3,T*2+i)*R0*.06*Math.sin(u*Math.PI);x.lineTo(cx+(ex-cx)*u+nx*off,cy+(ey-cy)*u+ny*off)}x.stroke()}
  g=x.createRadialGradient(ex,ey,0,ex,ey,24*d);g.addColorStop(0,'rgba(240,200,255,.55)');g.addColorStop(1,'rgba(150,80,255,0)');x.fillStyle=g;x.beginPath();x.arc(ex,ey,24*d,0,7);x.fill()}
 g=x.createRadialGradient(cx,cy,0,cx,cy,R0*.18);g.addColorStop(0,'rgba(255,240,255,1)');g.addColorStop(.3,'rgba(220,150,255,.8)');g.addColorStop(1,'rgba(120,60,255,0)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,R0*.18,0,7);x.fill();
 x.globalCompositeOperation='source-over';x.strokeStyle='rgba(255,255,255,.18)';x.lineWidth=2*d;x.beginPath();x.arc(cx,cy,R0,3.6,4.6);x.stroke()}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
