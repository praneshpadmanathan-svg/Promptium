# Diamond Dust (Particles)

> Ice crystals hang in frozen sunlit air, glinting one by one, beneath a faint 22-degree halo ringing the sun.

Source: https://promptium-jet.vercel.app/fx/diamond-dust.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#diamond-dust · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, winter, sparkle, light

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `600 crystals`: crystal count
- `Rh`: halo radius
- `q.s`: glint timing

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#9fb8d4}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let Q=[];onsize=()=>{Q=Array.from({length:600},()=>({x:R()*w,y:R()*h,z:.3+R()*.7,ph:R()*6,s:.4+R()*1.1}))};
function frame(){const sx=w*.5,sy=h*.2,Rh=Math.min(w,h)*.33;let g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#7f9fc4');g.addColorStop(1,'#dfe8f1');x.fillStyle=g;x.fillRect(0,0,w,h);
 g=x.createRadialGradient(sx,sy,0,sx,sy,Rh*.9);g.addColorStop(0,'rgba(255,255,250,1)');g.addColorStop(.08,'rgba(255,252,240,.85)');g.addColorStop(1,'rgba(255,250,240,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.lineWidth=Rh*.05;for(const [rr,c] of [[.97,'rgba(255,170,140,.13)'],[1,'rgba(255,255,255,.18)'],[1.04,'rgba(160,200,255,.12)']]){x.strokeStyle=c;x.beginPath();x.arc(sx,sy,Rh*rr,0,7);x.stroke()}
 for(const q of Q){q.y+=.08*d*q.z;q.x+=(Math.sin(T*.3+q.ph)*.1+.05)*d;if(q.y>h)q.y-=h;if(q.x>w)q.x-=w;
  const gl=Math.pow(Math.max(0,Math.sin(T*q.s+q.ph)),6),dd=Math.hypot(q.x-sx,q.y-sy)/Rh,hue=dd>.85&&dd<1.15?(1.15-dd)/.3*300:0,a=.15+gl*.85,r=(.5+q.z*.8+gl*1.6)*d;
  x.fillStyle=hue?`hsla(${hue|0},90%,85%,${a})`:`rgba(255,255,255,${a})`;x.fillRect(q.x-r/2,q.y-r/2,r,r);
  if(gl>.5){x.fillStyle=`rgba(255,255,255,${(gl-.5)*.8})`;x.fillRect(q.x-r*2.5,q.y-.3*d,r*5,.6*d);x.fillRect(q.x-.3*d,q.y-r*2.5,.6*d,r*5)}}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
