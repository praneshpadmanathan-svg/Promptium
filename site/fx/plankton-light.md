# Plankton Light (Particles)

> Tiny drifting plankton sparkle only where slanted sunbeams reach down through the dark water.

Source: https://promptium-jet.vercel.app/fx/plankton-light.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#plankton-light · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, water, light, deep

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `500 motes`: plankton count
- `4 beams`: light shaft count
- `rgba(150,220,235)`: light colour

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#020a12}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];const BM=[[.18,.22,.09],[.42,.16,.06],[.63,.2,.11],[.86,.18,.05]];
onsize=()=>{P=Array.from({length:500},()=>({x:R()*w,y:R()*h,z:.3+R()*.7,ph:R()*6}))};
function beamAt(px,py,i){const b=BM[i],bx=(b[0]+Math.sin(T*.15+i)*.03)*w+py*b[1],half=b[2]*w*(.6+py/h*.8);return Math.max(0,1-Math.abs(px-bx)/half)}
function frame(){let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#08304a');g.addColorStop(1,'#020a12');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 BM.forEach((b,i)=>{const bx=(b[0]+Math.sin(T*.15+i)*.03)*w,hw=b[2]*w,a=.07+.03*Math.sin(T*.3+i*2);g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,`rgba(150,220,235,${a*1.6})`);g.addColorStop(1,'rgba(150,220,235,0)');x.fillStyle=g;
  x.beginPath();x.moveTo(bx-hw*.6,0);x.lineTo(bx+hw*.6,0);x.lineTo(bx+h*b[1]+hw*1.4,h);x.lineTo(bx+h*b[1]-hw*1.4,h);x.closePath();x.fill()});
 for(const p of P){p.y+=Math.sin(T*.3+p.ph)*.1*d-.05*d*p.z;p.x+=Math.cos(T*.2+p.ph)*.12*d;if(p.y<0)p.y+=h;if(p.x<0)p.x+=w;if(p.x>w)p.x-=w;
  let lt=0;for(let i=0;i<4;i++)lt=Math.max(lt,beamAt(p.x,p.y,i));const a=.04+lt*.75*(1-p.y/h*.6)*(.6+.4*Math.sin(T*.9+p.ph));
  x.fillStyle=`rgba(200,240,250,${a})`;x.beginPath();x.arc(p.x,p.y,(.6+p.z)*d,0,7);x.fill()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
