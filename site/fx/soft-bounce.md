# Soft Bounce (Particles)

> Glossy pastel balls bouncing and colliding with real physics; hold the pointer to push them away.

Source: https://promptium-jet.vercel.app/fx/soft-bounce.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#soft-bounce · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, physics, playful, interactive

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f2f1ee}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let B=[];const COL=['#ff8a80','#ffd180','#80d8ff','#b9f6ca','#ea80fc','#ffab91','#82b1ff','#ccff90','#f8bbd0'];
onsize=()=>{const s=Math.min(w,h);B=COL.map(c=>({x:R()*w,y:R()*h*.5,vx:(R()-.5)*8*d,vy:0,r:s*(.04+R()*.05),c}))};
function frame(){x.clearRect(0,0,w,h);
 for(const b of B){b.vy+=.35*d;b.x+=b.vx;b.y+=b.vy;if(b.y>h-b.r){b.y=h-b.r;b.vy*=-.86;if(Math.abs(b.vy)<4*d)b.vy=-(10+R()*6)*d;b.vx*=.995}if(b.x<b.r){b.x=b.r;b.vx=Math.abs(b.vx)}if(b.x>w-b.r){b.x=w-b.r;b.vx=-Math.abs(b.vx)}if(m.down&&m.x>0){const dx=b.x-m.x,dy=b.y-m.y,dd=Math.hypot(dx,dy)+1;if(dd<200*d){b.vx+=dx/dd*2*d;b.vy+=dy/dd*2*d}}}
 for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const a=B[i],b=B[j],dx=b.x-a.x,dy=b.y-a.y,dd=Math.hypot(dx,dy),mn=a.r+b.r;if(dd<mn&&dd>0){const nx=dx/dd,ny=dy/dd,ov=(mn-dd)/2;a.x-=nx*ov;a.y-=ny*ov;b.x+=nx*ov;b.y+=ny*ov;const ma=a.r*a.r,mb=b.r*b.r,rv=(b.vx-a.vx)*nx+(b.vy-a.vy)*ny;if(rv<0){const imp=2*rv/(ma+mb)*.9;a.vx+=imp*mb*nx;a.vy+=imp*mb*ny;b.vx-=imp*ma*nx;b.vy-=imp*ma*ny}}}
 for(const b of B){x.fillStyle='rgba(0,0,0,.07)';x.beginPath();x.ellipse(b.x,h-2*d,b.r*(.6+.4*b.y/h),b.r*.15,0,0,7);x.fill();const g=x.createRadialGradient(b.x-b.r*.35,b.y-b.r*.4,b.r*.1,b.x,b.y,b.r);g.addColorStop(0,'#fff');g.addColorStop(.25,b.c);g.addColorStop(1,b.c);x.fillStyle=g;x.beginPath();x.arc(b.x,b.y,b.r,0,7);x.fill()}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
