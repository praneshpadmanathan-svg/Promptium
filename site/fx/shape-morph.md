# Shape Morph (Particles)

> Hundreds of particles flow between a circle, triangle, square, star and infinity sign.

Source: https://promptium-jet.vercel.app/fx/shape-morph.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#shape-morph · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, morph, geometry

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07070a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];const N=700;onsize=()=>{P=Array.from({length:N},(_,i)=>({x:R()*w,y:R()*h,vx:0,vy:0,u:i/N}))};
function poly(v,u){const q=u*v.length,e=Math.floor(q)%v.length,f=q-Math.floor(q),a=v[e],b=v[(e+1)%v.length];return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]}
const STAR=Array.from({length:10},(_,i)=>{const a=-Math.PI/2+i*Math.PI/5,r=i%2?.45:1;return[Math.cos(a)*r,Math.sin(a)*r]});
const TRI=[[0,-1],[.95,.7],[-.95,.7]],SQ=[[-.85,-.85],[.85,-.85],[.85,.85],[-.85,.85]];
function target(k,u){const a=u*6.283;if(k===0)return[Math.cos(a),Math.sin(a)];if(k===1)return poly(TRI,u);if(k===2)return poly(SQ,u);if(k===3)return poly(STAR,u);const dn=1+Math.sin(a)**2;return[Math.cos(a)*1.3/dn,Math.sin(a)*Math.cos(a)*1.3/dn]}
function frame(){x.fillStyle='rgba(7,7,10,.3)';x.fillRect(0,0,w,h);const k=Math.floor(T/3.5)%5,s=Math.min(w,h)*.32;x.fillStyle='#e8ecff';
 for(const p of P){const t=target(k,p.u),tx=w/2+t[0]*s,ty=h/2+t[1]*s;p.vx+=(tx-p.x)*.02;p.vy+=(ty-p.y)*.02;p.vx*=.86;p.vy*=.86;p.x+=p.vx;p.y+=p.vy;x.fillRect(p.x,p.y,1.6*d,1.6*d)}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
