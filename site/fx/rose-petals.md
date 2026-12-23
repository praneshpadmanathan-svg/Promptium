# Rose Petals (Particles)

> Blush rose petals drift down through warm light, turning over in three dimensions as they fall.

Source: https://promptium-jet.vercel.app/fx/rose-petals.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rose-petals · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, romantic, falling, soft

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `36 petals`: petal count
- `p.s`: petal size
- `p.rx / p.ry`: tumble speeds

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f4e9e3}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:-40*d;p.s=(9+R()*12)*d;p.vy=(.4+R()*.5)*d;p.ph=R()*6;p.rx=.4+R()*.9;p.ry=.3+R()*.7;p.rot=R()*6}
onsize=()=>{P=Array.from({length:36},()=>{const p={};sp(p,true);return p})};
function frame(){const g=x.createRadialGradient(w*.7,h*.1,0,w*.7,h*.1,Math.max(w,h));g.addColorStop(0,'#fff7ef');g.addColorStop(1,'#ead8d0');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y+=p.vy;p.x+=(Math.sin(T*.5+p.ph)*.5+.15)*d;p.rot+=.006;if(p.y>h+40*d)sp(p,false);if(p.x>w+40*d)p.x=-40*d;
  const sx=Math.cos(T*p.rx+p.ph),sy=Math.cos(T*p.ry+p.ph*2),s=p.s;x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(Math.max(.12,Math.abs(sx)),Math.max(.25,Math.abs(sy)));
  const pg=x.createLinearGradient(0,-s,0,s);const back=sx*sy<0;pg.addColorStop(0,back?'#e9a2b1':'#f8d1d8');pg.addColorStop(1,back?'#b85d73':'#dc8798');x.fillStyle=pg;
  x.beginPath();x.moveTo(0,-s);x.bezierCurveTo(s*.95,-s*.7,s*.75,s*.6,0,s);x.bezierCurveTo(-s*.75,s*.6,-s*.95,-s*.7,0,-s);x.fill();x.restore()}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
