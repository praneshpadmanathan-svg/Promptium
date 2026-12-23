# Particle Text (Particles)

> A word assembled from hundreds of particles that scatter from the pointer.

Source: https://promptium-jet.vercel.app/fx/magnet-text-particles.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#magnet-text-particles · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, text, interactive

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
let size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d};size();addEventListener('resize',()=>size());
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const WORD='HELLO';size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;const o=document.createElement('canvas'),ox=o.getContext('2d');o.width=w;o.height=h;ox.fillStyle='#fff';ox.font=`800 ${Math.min(w/WORD.length*1.5,h*.5)}px -apple-system,system-ui,sans-serif`;ox.textAlign='center';ox.textBaseline='middle';ox.fillText(WORD,w/2,h/2);const data=ox.getImageData(0,0,w,h).data,st=Math.max(4,Math.round(5*d));P=[];for(let yy=0;yy<h;yy+=st)for(let xx=0;xx<w;xx+=st)if(data[(yy*w+xx)*4+3]>128)P.push({x:R()*w,y:R()*h,ox:xx,oy:yy,vx:0,vy:0})};size();
(function l2(t){T=t/1000;x.clearRect(0,0,w,h);const ax=m.x<0?w/2+Math.cos(T)*w*.3:m.x,ay=m.x<0?h/2+Math.sin(T*2)*h*.15:m.y;x.fillStyle='#f5f5f7';for(const p of P){const dx=p.x-ax,dy=p.y-ay,dd=Math.hypot(dx,dy);if(dd<70*d){p.vx+=dx/dd*3*d;p.vy+=dy/dd*3*d}p.vx+=(p.ox-p.x)*.05;p.vy+=(p.oy-p.y)*.05;p.vx*=.85;p.vy*=.85;p.x+=p.vx;p.y+=p.vy;x.fillRect(p.x,p.y,2*d,2*d)}requestAnimationFrame(l2)})(0);
</script>
```
