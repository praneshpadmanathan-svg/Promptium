# Glint Field (Particles)

> Scattered four-point glints bloom and fade slowly across dark velvet, like light catching facets in a jeweller's tray.

Source: https://promptium-jet.vercel.app/fx/glint-field.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glint-field · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, jewellery, sparkle, dark

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `40 glints`: glint count
- `p.dur`: bloom length in seconds
- `p.s`: glint size

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0b0a10}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function sp(p){p.x=R()*w;p.y=R()*h;p.t0=T+R()*4;p.dur=3+R()*3;p.s=(8+R()*22)*d;p.warm=R()<.7;p.a=R()*.8}
onsize=()=>{P=Array.from({length:40},()=>{const p={};sp(p);p.t0-=R()*6;return p})};
function frame(){const v=x.createRadialGradient(w/2,h/2,0,w/2,h/2,Math.max(w,h)*.7);v.addColorStop(0,'#16131d');v.addColorStop(1,'#060509');x.fillStyle=v;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 for(const p of P){const u=(T-p.t0)/p.dur;if(u>1){sp(p);continue}if(u<0)continue;const k=Math.pow(Math.sin(u*Math.PI),2),s=p.s*k,col=p.warm?'255,236,200':'210,225,255',ca=Math.cos(p.a+u*.3),sa=Math.sin(p.a+u*.3);
  for(const [dx,dy,f] of [[ca,sa,1],[-sa,ca,.7]]){const g=x.createLinearGradient(p.x-dx*s*f,p.y-dy*s*f,p.x+dx*s*f,p.y+dy*s*f);g.addColorStop(0,`rgba(${col},0)`);g.addColorStop(.5,`rgba(${col},${.9*k})`);g.addColorStop(1,`rgba(${col},0)`);
   x.strokeStyle=g;x.lineWidth=1.2*d;x.beginPath();x.moveTo(p.x-dx*s*f,p.y-dy*s*f);x.lineTo(p.x+dx*s*f,p.y+dy*s*f);x.stroke()}
  const g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,s*.45+1);g.addColorStop(0,`rgba(${col},${.8*k})`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(p.x-s*.45-1,p.y-s*.45-1,s*.9+2,s*.9+2)}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
