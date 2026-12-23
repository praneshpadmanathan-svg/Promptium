# Ridge Lines (Backgrounds)

> Stacked white ridge lines that rise and fall in the middle, each hiding the one behind.

Source: https://promptium-jet.vercel.app/fx/ridge-lines.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ridge-lines · Library: https://promptium-jet.vercel.app

Tags: canvas, background, minimal, data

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0b0b0c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
function frame(){x.fillStyle='#0b0b0c';x.fillRect(0,0,w,h);const n=34,top=h*.2,gap=h*.62/n,lw=Math.min(w*.6,h*.8),x0=(w-lw)/2;x.lineWidth=1.3*d;x.strokeStyle='#f2f2f2';
 for(let j=0;j<n;j++){const by=top+j*gap,pts=[];for(let i=0;i<=120;i++){const u=i/120,cx=u-.5,env=Math.exp(-cx*cx*28),v=Math.max(0,env*(Math.sin(u*23+j*1.7+T*1.3)*.5+Math.sin(u*41-j*.9-T*1.7)*.3+Math.sin(u*9+j*.4+T*.6)*.5+1)*.5);pts.push([x0+u*lw,by-v*gap*4.5])}
  x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.lineTo(x0+lw,by+gap*2);x.lineTo(x0,by+gap*2);x.closePath();x.fillStyle='#0b0b0c';x.fill();
  x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke()}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
