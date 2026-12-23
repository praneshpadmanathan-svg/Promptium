# Lorenz Attractor (Particles)

> Hundreds of points follow the Lorenz equations, tracing the famous butterfly as it turns.

Source: https://promptium-jet.vercel.app/fx/lorenz-attractor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#lorenz-attractor · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, math, chaos

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: particle count
- `spawn()`: starting position, speed and look of each particle
- `loop body`: the motion rules

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06070a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=240;
function spawn(p){p.X=(R()-.5)*20;p.Y=(R()-.5)*20;p.Z=R()*30+5;p.sx=undefined;p.c=R()<.5?'rgba(255,170,120,.7)':'rgba(140,180,255,.7)';}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);

(function loop(ms){T=ms/1000;x.fillStyle='rgba(6,7,10,.08)';x.fillRect(0,0,w,h);
 for(const p of P){for(let k=0;k<3;k++){const dt=.004,dx=10*(p.Y-p.X),dy=p.X*(28-p.Z)-p.Y,dz=p.X*p.Y-8/3*p.Z;p.X+=dx*dt;p.Y+=dy*dt;p.Z+=dz*dt}const a=T*.15,ca=Math.cos(a),sa=Math.sin(a),s=Math.min(w,h)/62,X=p.X*ca-p.Y*sa;p.ox=p.sx;p.oy=p.sy;p.sx=w/2+X*s;p.sy=h/2-(p.Z-25)*s;}
 for(const p of P){if(p.ox===undefined)continue;x.strokeStyle=p.c;x.lineWidth=d;x.beginPath();x.moveTo(p.ox,p.oy);x.lineTo(p.sx,p.sy);x.stroke();}
 requestAnimationFrame(loop)})(0);
</script>
```
