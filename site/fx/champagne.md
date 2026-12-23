# Champagne (Particles)

> Fine golden bubbles rising in steady streams, speeding up and growing as they climb.

Source: https://promptium-jet.vercel.app/fx/champagne.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#champagne · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, luxury, warm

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 120%,#5a3c12,#1a1106 70%)}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=260;
function spawn(p){const k=R()*9|0;p.x=w*(.1+k*.1)+(R()-.5)*4*d;p.y=p.init?h+R()*20*d:R()*h;p.v=(.3+R()*.3)*d;p.r=(.6+R()*.8)*d;p.ph=R()*6;}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);

(function loop(ms){T=ms/1000;x.clearRect(0,0,w,h);
 for(const p of P){p.v=Math.min(p.v*1.006,4*d);p.r+=.004*d;p.y-=p.v;p.x+=Math.sin(T*3+p.ph+p.y*.02/d)*.2*d;if(p.y<-10*d)spawn(p);}
 for(const p of P){x.strokeStyle='rgba(255,226,160,.6)';x.lineWidth=.7*d;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.stroke();x.fillStyle='rgba(255,240,200,.5)';x.fillRect(p.x-p.r*.4,p.y-p.r*.4,p.r*.5,p.r*.5);}
 requestAnimationFrame(loop)})(0);
</script>
```
