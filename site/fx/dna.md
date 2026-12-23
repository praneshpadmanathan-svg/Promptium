# DNA Helix (Particles)

> Two strands of points twisting around each other in a rotating double helix.

Source: https://promptium-jet.vercel.app/fx/dna.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dna · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, science, 3d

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#04060c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
let size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d};size();addEventListener('resize',()=>size());
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
(function l2(t){T=t/1000;x.clearRect(0,0,w,h);const n=40;for(let i=0;i<n;i++){const yy=h*.08+i*(h*.84/n),a=i*.35+T*1.5,amp=Math.min(w,h)*.2;const x1=w/2+Math.sin(a)*amp,x2=w/2+Math.sin(a+Math.PI)*amp,z1=Math.cos(a),z2=-z1;x.strokeStyle='rgba(120,160,255,.25)';x.lineWidth=d;x.beginPath();x.moveTo(x1,yy);x.lineTo(x2,yy);x.stroke();x.fillStyle=`rgba(80,200,255,${.4+z1*.3+.3})`;x.beginPath();x.arc(x1,yy,(3+z1*1.5)*d,0,7);x.fill();x.fillStyle=`rgba(255,90,170,${.4+z2*.3+.3})`;x.beginPath();x.arc(x2,yy,(3+z2*1.5)*d,0,7);x.fill()}requestAnimationFrame(l2)})(0);
</script>
```
