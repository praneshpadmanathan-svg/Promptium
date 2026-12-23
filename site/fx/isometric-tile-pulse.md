# Isometric Tile Pulse (Backgrounds)

> An isometric field of small cubes rises and falls in rings around a wandering source, their lit tops shifting from indigo to cyan.

Source: https://promptium-jet.vercel.app/fx/isometric-tile-pulse.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#isometric-tile-pulse · Library: https://promptium-jet.vercel.app

Tags: canvas, isometric, 3d, wave, grid

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N = 16`: cubes per side
- `dist*.62 - T*2.4`: ring spacing and speed
- `s*1.7`: maximum cube height

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06060d}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const N=16;
function face(pts,col){x.fillStyle=col;x.beginPath();x.moveTo(pts[0],pts[1]);for(let i=2;i<pts.length;i+=2)x.lineTo(pts[i],pts[i+1]);x.closePath();x.fill()}
function frame(){x.fillStyle='#06060d';x.fillRect(0,0,w,h);const s=Math.min(w*.46/N,h*.62/N),cx=w/2,cy=h/2-N*s*.5+s*.6;
 const si=N/2+Math.sin(T*.5)*N*.3,sj=N/2+Math.cos(T*.37)*N*.3;
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const dist=Math.hypot(i-si,j-sj),k=Math.pow(Math.sin(dist*.62-T*2.4)*.5+.5,3)*Math.max(0,1-dist/(N*.8)),H=k*s*1.7+s*.12;
  const px=cx+(i-j)*s,py=cy+(i+j)*s*.5,tp=py-H;
  face([px,tp-s*.5,px+s,tp,px,tp+s*.5,px-s,tp],`hsl(${238-k*50},${70+k*20}%,${22+k*48}%)`);
  face([px-s,tp,px,tp+s*.5,px,py+s*.5,px-s,py],`hsl(${240-k*40},45%,${12+k*18}%)`);
  face([px+s,tp,px,tp+s*.5,px,py+s*.5,px+s,py],`hsl(${242-k*40},45%,${8+k*12}%)`);
  if(k>.6){x.fillStyle=`rgba(120,240,255,${(k-.6)*1.2})`;x.beginPath();x.arc(px,tp,1.6*d,0,7);x.fill()}}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
