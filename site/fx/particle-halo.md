# Particle Halo (Particles)

> Nine hundred golden points orbit in a breathing ring of light, its edge rippling softly like a corona.

Source: https://promptium-jet.vercel.app/fx/particle-halo.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#particle-halo · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, gold, ring, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `900`: particle count
- `.3`: ring radius (share of screen)
- `.18`: trail fade

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#060504}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];onsize=()=>{x.fillStyle='#060504';x.fillRect(0,0,w,h);P=Array.from({length:900},()=>({a:R()*6.283,o:R()-.5,s:.6+R()*.8}))};
function frame(){x.fillStyle='rgba(6,5,4,.18)';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';const R0=Math.min(w,h)*(.3+.015*Math.sin(T*.5));
 for(const p of P){p.a+=.0025*p.s;const nz=Math.sin(p.a*3+T*.4)*.5+Math.sin(p.a*7-T*.3)*.3,rr=R0*(1+p.o*.12+nz*.04*(1+Math.abs(p.o)*2));
  x.fillStyle=`rgba(255,${200+p.o*60|0},${140+p.o*80|0},${.35-Math.abs(p.o)*.4})`;x.fillRect(w/2+Math.cos(p.a)*rr,h/2+Math.sin(p.a)*rr,1.4*d,1.4*d)}
 const g=x.createRadialGradient(w/2,h/2,0,w/2,h/2,R0);g.addColorStop(0,'rgba(255,200,130,.012)');g.addColorStop(1,'rgba(255,200,130,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<60;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
