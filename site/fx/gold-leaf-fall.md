# Gold Leaf Fall (Particles)

> Flakes of beaten gold leaf tumble slowly through a dark room, flaring bright whenever a face turns to the light.

Source: https://promptium-jet.vercel.app/fx/gold-leaf-fall.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gold-leaf-fall · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, gold, luxury, falling

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `70 flakes`: flake count
- `p.s`: flake size
- `p.rs`: tumble speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a0806}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:-30*d;p.s=(6+R()*14)*d;p.vy=(.25+R()*.5)*d;p.ph=R()*6;p.rs=.3+R()*.8;p.rot=R()*6;p.k=Array.from({length:6},()=>.6+R()*.5)}
onsize=()=>{P=Array.from({length:70},()=>{const p={};sp(p,true);return p})};
function frame(){const g=x.createRadialGradient(w*.5,-h*.1,0,w*.5,-h*.1,h*1.2);g.addColorStop(0,'#2a2116');g.addColorStop(1,'#0a0806');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y+=p.vy;p.x+=Math.sin(T*.6+p.ph)*.35*d;p.rot+=.004*p.rs;if(p.y>h+30*d)sp(p,false);
  const fl=Math.cos(T*p.rs+p.ph),lit=Math.pow(Math.abs(fl),3)*(.5+.5*Math.sin(T*p.rs*.7+p.ph*2));
  x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(1,Math.max(.08,Math.abs(fl)));x.fillStyle=`hsl(${40+lit*6},${72-lit*15}%,${28+lit*52}%)`;
  x.beginPath();for(let i=0;i<6;i++){const a=i/6*6.283;x.lineTo(Math.cos(a)*p.s*p.k[i],Math.sin(a)*p.s*p.k[i]*.8)}x.closePath();x.fill();x.restore()}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
