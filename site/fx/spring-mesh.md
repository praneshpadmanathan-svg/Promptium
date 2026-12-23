# Spring Mesh (Particles)

> A grid of points joined by springs that bends and wobbles where it is pushed.

Source: https://promptium-jet.vercel.app/fx/spring-mesh.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#spring-mesh · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, physics, interactive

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a0b10}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let G=[],cols=0,rows=0;
onsize=()=>{const gap=34*d;cols=Math.ceil(w/gap)+1;rows=Math.ceil(h/gap)+1;G=[];for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)G.push({x:i*gap,y:j*gap,ox:i*gap,oy:j*gap,vx:0,vy:0})};
function link(a,b){const k=.02,fx=(b.x-a.x)-(b.ox-a.ox),fy=(b.y-a.y)-(b.oy-a.oy);a.vx+=fx*k;a.vy+=fy*k;b.vx-=fx*k;b.vy-=fy*k}
function frame(){x.clearRect(0,0,w,h);const auto=m.x<0,px=auto?w/2+Math.sin(T*.7)*w*.35:m.x,py=auto?h/2+Math.sin(T*1.13)*h*.3:m.y,RR=120*d;
 for(const p of G){const dx=p.x-px,dy=p.y-py,dd=Math.hypot(dx,dy);if(dd<RR&&dd>0){const f=(1-dd/RR)*2.2*d;p.vx+=dx/dd*f;p.vy+=dy/dd*f}p.vx+=(p.ox-p.x)*.03;p.vy+=(p.oy-p.y)*.03}
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const p=G[j*cols+i];if(i<cols-1)link(p,G[j*cols+i+1]);if(j<rows-1)link(p,G[(j+1)*cols+i])}
 for(const p of G){p.vx*=.9;p.vy*=.9;p.x+=p.vx;p.y+=p.vy}
 x.lineWidth=d;x.strokeStyle='rgba(120,140,255,.32)';x.beginPath();for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const p=G[j*cols+i];if(i)x.lineTo(p.x,p.y);else x.moveTo(p.x,p.y)}for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){const p=G[j*cols+i];if(j)x.lineTo(p.x,p.y);else x.moveTo(p.x,p.y)}x.stroke();
 x.fillStyle='#c8d0ff';for(const p of G){x.globalAlpha=.25+.75*Math.min(1,Math.hypot(p.x-p.ox,p.y-p.oy)/(20*d));x.fillRect(p.x-d,p.y-d,2*d,2*d)}x.globalAlpha=1}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
