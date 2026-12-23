# Moonpath (Backgrounds)

> A low moon over a calm night sea lays a long path of glints on the water, each one swelling and fading slowly.

Source: https://promptium-jet.vercel.app/fx/moonpath.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#moonpath · Library: https://promptium-jet.vercel.app

Tags: canvas, background, night, water, light

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `700 glints`: glint count
- `hz`: horizon height
- `q.s`: glint fade speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#03050c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let G=[];onsize=()=>{G=Array.from({length:700},()=>({u:(R()+R()+R())/3,v:R(),ph:R()*6,s:.4+R()*.8}))};
function frame(){const hz=h*.5;let g=x.createLinearGradient(0,0,0,hz);g.addColorStop(0,'#03050c');g.addColorStop(1,'#111b31');x.fillStyle=g;x.fillRect(0,0,w,hz);
 g=x.createLinearGradient(0,hz,0,h);g.addColorStop(0,'#0c1324');g.addColorStop(1,'#03050a');x.fillStyle=g;x.fillRect(0,hz,w,h-hz);
 const mx=w*.5,my=hz-h*.16,mr=Math.min(w,h)*.055;g=x.createRadialGradient(mx,my,0,mx,my,mr*6);g.addColorStop(0,'rgba(220,225,240,.3)');g.addColorStop(1,'rgba(220,225,240,0)');x.fillStyle=g;x.fillRect(0,0,w,hz);
 x.fillStyle='#eef0f6';x.beginPath();x.arc(mx,my,mr,0,7);x.fill();
 x.globalCompositeOperation='lighter';
 for(const q of G){const k=Math.pow(q.v,1.6),yy=hz+2*d+k*(h-hz),spread=w*.025+k*w*.22,xx=mx+(q.u-.5)*2*spread,a=Math.pow(Math.max(0,Math.sin(T*q.s+q.ph)),3)*(1-Math.abs(q.u-.5)*1.6),len=(3+k*20)*d;
  x.fillStyle=`rgba(230,232,245,${a*.8})`;x.fillRect(xx-len/2,yy,len,(1+k)*d)}
 x.globalCompositeOperation='source-over';x.fillStyle='rgba(150,165,200,.12)';x.fillRect(0,hz,w,d)}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
