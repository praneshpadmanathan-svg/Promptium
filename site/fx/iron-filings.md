# Iron Filings (Particles)

> Iron filings on paper turn to line up with the field of two magnets; the pointer moves one.

Source: https://promptium-jet.vercel.app/fx/iron-filings.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#iron-filings · Library: https://promptium-jet.vercel.app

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

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#ecebe6}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let F=[];onsize=()=>{F=[];const g=18*d;for(let y=g/2;y<h;y+=g)for(let X=g/2;X<w;X+=g)F.push({x:X+(R()-.5)*g*.6,y:y+(R()-.5)*g*.6,a:R()*6,l:(5+R()*5)*d})};
function frame(){x.clearRect(0,0,w,h);const s=Math.min(w,h)*.16,ca=Math.cos(T*.2),sa=Math.sin(T*.2),ax=w/2-ca*s,ay=h/2-sa*s,bx=m.x>0?m.x:w/2+ca*s,by=m.x>0?m.y:h/2+sa*s;
 x.strokeStyle='#2b2b2e';x.lineWidth=1.3*d;x.lineCap='round';x.beginPath();
 for(const f of F){const d1x=f.x-ax,d1y=f.y-ay,d2x=f.x-bx,d2y=f.y-by,r1=Math.pow(d1x*d1x+d1y*d1y,1.5)+1,r2=Math.pow(d2x*d2x+d2y*d2y,1.5)+1,ex=d1x/r1-d2x/r2,ey=d1y/r1-d2y/r2;let da=Math.atan2(ey,ex)-f.a;da=Math.atan2(Math.sin(2*da),Math.cos(2*da))/2;f.a+=da*.12;const cx=Math.cos(f.a)*f.l/2,cy=Math.sin(f.a)*f.l/2;x.moveTo(f.x-cx,f.y-cy);x.lineTo(f.x+cx,f.y+cy)}x.stroke();
 for(const [px,py,col] of [[ax,ay,'#d94c3d'],[bx,by,'#3d6fd9']]){x.fillStyle=col;x.beginPath();x.arc(px,py,7*d,0,7);x.fill()}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
