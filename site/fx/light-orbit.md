# Light Orbit (Particles)

> Points of light circle a dark sphere on tilted 3D orbits, drawing long-exposure trails and vanishing as they pass behind it.

Source: https://promptium-jet.vercel.app/fx/light-orbit.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#light-orbit · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, space, 3d, long-exposure

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `160 lights`: orbiter count
- `p.inc / p.node`: orbit tilt range
- `.12`: trail fade

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050508}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];onsize=()=>{x.fillStyle='#050508';x.fillRect(0,0,w,h);P=Array.from({length:160},()=>({a:R()*6.283,inc:(R()-.5)*1.4,node:R()*6.283,r:1.25+R()*.6,s:(.15+R()*.25)*(R()<.5?1:-1),c:R()<.7?'255,220,170':'170,200,255'}))};
function frame(){x.fillStyle='rgba(5,5,8,.12)';x.fillRect(0,0,w,h);const S=Math.min(w,h)*.2,cx=w/2,cy=h/2;
 const g=x.createRadialGradient(cx-S*.3,cy-S*.35,S*.1,cx,cy,S);g.addColorStop(0,'#1b1a20');g.addColorStop(.85,'#09090c');g.addColorStop(1,'#2a2630');x.fillStyle=g;x.beginPath();x.arc(cx,cy,S,0,7);x.fill();
 x.globalCompositeOperation='lighter';
 for(const p of P){p.a+=p.s*.02;const X=Math.cos(p.a)*p.r,Z=Math.sin(p.a)*p.r,Y1=-Z*Math.sin(p.inc),Z1=Z*Math.cos(p.inc),X2=X*Math.cos(p.node)+Z1*Math.sin(p.node),Z2=-X*Math.sin(p.node)+Z1*Math.cos(p.node);
  if(Z2<0&&Math.hypot(X2,Y1)<1)continue;const k=.55+.45*(Z2/p.r+1)/2;x.fillStyle=`rgba(${p.c},${.6*k})`;x.beginPath();x.arc(cx+X2*S,cy+Y1*S,1.3*d*k,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<90;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
