# Lamplight Snow (Particles)

> Snow falls through the night, almost invisible until it drifts into the warm cone of an old street lamp.

Source: https://promptium-jet.vercel.app/fx/lamplight-snow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#lamplight-snow · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, winter, light, night

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `380 flakes`: snow amount
- `lx / ly`: lamp position
- `rgba(255,214,150)`: lamp colour

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05070c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];function sp(p,init){p.x=R()*w;p.y=init?R()*h:-10*d;p.z=.3+R()*.7;p.r=(.6+p.z*2.2)*d;p.ph=R()*6}
onsize=()=>{P=Array.from({length:380},()=>{const p={};sp(p,true);return p})};
function frame(){x.fillStyle='#05070c';x.fillRect(0,0,w,h);const lx=w*.58,ly=h*.14,px=lx+Math.min(w,h)*.22,sp2=h*.45;
 let g=x.createRadialGradient(lx,ly,0,lx,ly,h*.95);g.addColorStop(0,'rgba(255,214,150,.3)');g.addColorStop(1,'rgba(255,214,150,0)');
 x.beginPath();x.moveTo(lx-8*d,ly);x.lineTo(lx+8*d,ly);x.lineTo(lx+sp2,h);x.lineTo(lx-sp2,h);x.closePath();x.fillStyle=g;x.fill();
 g=x.createRadialGradient(lx,h,0,lx,h,sp2*1.2);g.addColorStop(0,'rgba(255,220,170,.18)');g.addColorStop(1,'rgba(255,220,170,0)');x.fillStyle=g;x.fillRect(0,h*.7,w,h*.3);
 x.fillStyle='#14161c';x.fillRect(px-3*d,ly-14*d,6*d,h);x.fillRect(lx,ly-14*d,px-lx,3*d);x.fillRect(lx-9*d,ly-8*d,18*d,8*d);
 g=x.createRadialGradient(lx,ly,0,lx,ly,40*d);g.addColorStop(0,'rgba(255,238,205,.95)');g.addColorStop(1,'rgba(255,200,130,0)');x.fillStyle=g;x.fillRect(lx-40*d,ly-40*d,80*d,80*d);
 for(const p of P){p.y+=(.4+p.z*1.1)*d;p.x+=Math.sin(T*.8+p.ph)*.3*d*p.z+.15*d;if(p.y>h+5)sp(p,false);if(p.x>w)p.x-=w;
  const cy=(p.y-ly)/(h-ly),half=8*d+cy*sp2,inc=p.y>ly?Math.max(0,1-Math.abs(p.x-lx)/half):0,a=.05+.85*Math.pow(inc,.7)*Math.max(0,1-cy*.4);
  x.fillStyle=`rgba(255,240,222,${a*(.5+.5*p.z)})`;x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill()}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
