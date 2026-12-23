# Flocking Birds (Particles)

> A flock that steers together using simple separation, alignment and cohesion rules.

Source: https://promptium-jet.vercel.app/fx/boids.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#boids · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, simulation, nature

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#eef2f7}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=160;
function spawn(p){p.x=R()*w;p.y=R()*h;const a=R()*6.28;p.vx=Math.cos(a)*2*d;p.vy=Math.sin(a)*2*d;}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);

(function loop(ms){T=ms/1000;x.clearRect(0,0,w,h);
 for(const p of P){let ax=0,ay=0,cx=0,cy=0,sx=0,sy=0,k=0;for(const q of P){if(q===p)continue;const dx=q.x-p.x,dy=q.y-p.y,dd=dx*dx+dy*dy;if(dd<(60*d)**2){k++;ax+=q.vx;ay+=q.vy;cx+=dx;cy+=dy;if(dd<(18*d)**2){sx-=dx;sy-=dy}}}if(k){p.vx+=(ax/k-p.vx)*.05+cx/k*.002+sx*.03;p.vy+=(ay/k-p.vy)*.05+cy/k*.002+sy*.03}const sp=Math.hypot(p.vx,p.vy),mx=2.6*d;if(sp>mx){p.vx*=mx/sp;p.vy*=mx/sp}p.x=(p.x+p.vx+w)%w;p.y=(p.y+p.vy+h)%h;}
 for(const p of P){const a=Math.atan2(p.vy,p.vx);x.save();x.translate(p.x,p.y);x.rotate(a);x.fillStyle='#1d1d1f';x.beginPath();x.moveTo(6*d,0);x.lineTo(-4*d,3*d);x.lineTo(-4*d,-3*d);x.fill();x.restore();}
 requestAnimationFrame(loop)})(0);
</script>
```
