# Dandelion Seeds (Particles)

> Dandelion seeds drifting sideways on a soft breeze, rocking under their tiny parachutes.

Source: https://promptium-jet.vercel.app/fx/dandelion-seeds.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dandelion-seeds · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, nature, calm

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:linear-gradient(#6f94b8,#d9c9b6)}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=40;
function spawn(p){p.x=p.init?-30*d:R()*w;p.y=R()*h;p.s=(10+R()*14)*d;p.vx=(.4+R()*.6)*d;p.ph=R()*6;p.rot=0;}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);

(function loop(ms){T=ms/1000;x.clearRect(0,0,w,h);
 for(const p of P){p.x+=p.vx+Math.sin(T*.7+p.ph)*.3*d;p.y+=Math.sin(T*.9+p.ph)*.35*d-.08*d;p.rot=Math.sin(T*1.1+p.ph)*.35;if(p.x>w+40*d||p.y<-40*d)spawn(p);}
 for(const p of P){x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.strokeStyle='rgba(255,255,255,.85)';x.lineWidth=.8*d;x.beginPath();x.moveTo(0,0);x.lineTo(0,p.s);for(let i=0;i<11;i++){const a=-Math.PI/2+(i-5)*.26;x.moveTo(0,0);x.lineTo(Math.cos(a)*p.s*.7,Math.sin(a)*p.s*.7)}x.stroke();x.fillStyle='#7a5f40';x.beginPath();x.ellipse(0,p.s,1.4*d,3*d,0,0,7);x.fill();x.restore();}
 requestAnimationFrame(loop)})(0);
</script>
```
