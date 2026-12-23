# Magnetic Field (Particles)

> Particles trace the field lines between two magnetic poles; the pointer moves one pole.

Source: https://promptium-jet.vercel.app/fx/magnetic-field.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#magnetic-field · Library: https://promptium-jet.vercel.app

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

- `N`: particle count
- `spawn()`: starting position, speed and look of each particle
- `loop body`: the motion rules

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07080b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
const N=420;
function spawn(p){const s=Math.min(w,h)*.2,ca=Math.cos(T*.1),sa=Math.sin(T*.1);const ax=w/2-ca*s,ay=h/2-sa*s,bx=m.x<0?w/2+ca*s:m.x,by=m.x<0?h/2+sa*s:m.y;const a=R()*6.283;p.x=p.init?ax+Math.cos(a)*8*d:R()*w;p.y=p.init?ay+Math.sin(a)*8*d:R()*h;p.px=p.x;p.py=p.y;p.l=200+R()*300;p.c=`hsla(${200+R()*50},80%,${60+R()*20}%,.55)`;}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;P=Array.from({length:N},()=>{const p={};spawn(p);p.init=true;return p})}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);

(function loop(ms){T=ms/1000;x.fillStyle='rgba(7,8,11,.05)';x.fillRect(0,0,w,h);
 for(const p of P){const s=Math.min(w,h)*.2,ca=Math.cos(T*.1),sa=Math.sin(T*.1);const ax=w/2-ca*s,ay=h/2-sa*s,bx=m.x<0?w/2+ca*s:m.x,by=m.x<0?h/2+sa*s:m.y;const dx1=p.x-ax,dy1=p.y-ay,dx2=p.x-bx,dy2=p.y-by;const r1=Math.pow(dx1*dx1+dy1*dy1,1.5)+1,r2=Math.pow(dx2*dx2+dy2*dy2,1.5)+1;const ex=dx1/r1-dx2/r2,ey=dy1/r1-dy2/r2,L=Math.hypot(ex,ey)||1;p.px=p.x;p.py=p.y;p.x+=ex/L*1.6*d;p.y+=ey/L*1.6*d;if(--p.l<0||Math.hypot(dx2,dy2)<10*d||p.x<0||p.x>w||p.y<0||p.y>h)spawn(p);}
 for(const p of P){x.strokeStyle=p.c;x.lineWidth=d;x.beginPath();x.moveTo(p.px,p.py);x.lineTo(p.x,p.y);x.stroke();}
 requestAnimationFrame(loop)})(0);
</script>
```
