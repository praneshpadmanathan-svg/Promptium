# Spirograph (Particles)

> A pen traces looping spirograph curves whose gears slowly change size.

Source: https://promptium-jet.vercel.app/fx/spirograph.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#spirograph · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, generative, math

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a0a0d}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let px=null,py=null,th=0;onsize=()=>{x.fillStyle='#0a0a0d';x.fillRect(0,0,w,h);px=null};
function frame(){x.fillStyle='rgba(10,10,13,.03)';x.fillRect(0,0,w,h);const s=Math.min(w,h)*.42,rr=.37+.06*Math.sin(T*.03),pp=.62+.15*Math.sin(T*.021);x.lineWidth=1.1*d;
 for(let k=0;k<12;k++){th+=.02;const X=((1-rr)*Math.cos(th)+pp*Math.cos((1-rr)/rr*th))*s*.75,Y=((1-rr)*Math.sin(th)-pp*Math.sin((1-rr)/rr*th))*s*.75,nx=w/2+X,ny=h/2+Y;if(px!==null){x.strokeStyle=`hsla(${(th*4)%360},70%,68%,.7)`;x.beginPath();x.moveTo(px,py);x.lineTo(nx,ny);x.stroke()}px=nx;py=ny}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
