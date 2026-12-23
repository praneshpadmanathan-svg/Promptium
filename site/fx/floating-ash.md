# Floating Ash (Particles)

> Flakes of ash lift slowly from a hidden fire, a few still glowing at their edges before they cool to grey and drift away.

Source: https://promptium-jet.vercel.app/fx/floating-ash.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#floating-ash · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, fire, atmosphere, dark

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `120 flakes`: ash count
- `p.heat`: how long flakes glow
- `glow gradient`: fire glow at the bottom

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a0807}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:h+20*d;p.s=(2+R()*5)*d;p.vy=(.2+R()*.45)*d;p.ph=R()*6;p.rot=R()*6;p.vr=(R()-.5)*.02;p.heat=init?R()*.4:.6+R()*.4;p.k=[.7+R()*.4,.6+R()*.4,.8+R()*.3,.5+R()*.4]}
onsize=()=>{P=Array.from({length:120},()=>{const p={};sp(p,true);return p})};
function frame(){x.fillStyle='#0a0807';x.fillRect(0,0,w,h);const g=x.createRadialGradient(w/2,h*1.15,0,w/2,h*1.15,h*.8);g.addColorStop(0,`rgba(255,110,40,${.28+.04*Math.sin(T*.7)})`);g.addColorStop(1,'rgba(255,90,30,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(const p of P){p.y-=p.vy;p.x+=Math.sin(T*.5+p.ph)*.4*d;p.rot+=p.vr;p.heat=Math.max(0,p.heat-.0015);if(p.y<-20*d)sp(p,false);
  x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(1,.55+.45*Math.sin(T*.8+p.ph));const s=p.s,he=p.heat;
  x.fillStyle=`rgb(${90+he*130|0},${85+he*30|0},${82-he*40|0})`;x.globalAlpha=.55+he*.4;x.beginPath();x.moveTo(s*p.k[0],0);x.lineTo(0,s*p.k[1]);x.lineTo(-s*p.k[2],0);x.lineTo(0,-s*p.k[3]);x.closePath();x.fill();
  if(he>.2){x.strokeStyle=`rgba(255,${120+he*90|0},60,${he})`;x.lineWidth=.8*d;x.stroke()}x.restore()}x.globalAlpha=1}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
