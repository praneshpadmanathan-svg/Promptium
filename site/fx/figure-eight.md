# Figure Eight (Particles)

> Three equal masses chase each other around a figure-eight orbit, a real three-body solution.

Source: https://promptium-jet.vercel.app/fx/figure-eight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#figure-eight · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, physics, space, minimal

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#060609}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let B=[],tr=[[],[],[]];const COL=['#ff8a7a','#f6d38b','#8ab4ff'];
onsize=()=>{B=[{x:.97000436,y:-.24308753,vx:.466203685,vy:.43236573},{x:-.97000436,y:.24308753,vx:.466203685,vy:.43236573},{x:0,y:0,vx:-.93240737,vy:-.86473146}];tr=[[],[],[]]};
function acc(){for(const b of B){b.ax=0;b.ay=0}for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){const A=B[i],C=B[j],dx=C.x-A.x,dy=C.y-A.y,r2=dx*dx+dy*dy,inv=1/(r2*Math.sqrt(r2));A.ax+=dx*inv;A.ay+=dy*inv;C.ax-=dx*inv;C.ay-=dy*inv}}
function frame(){for(let k=0;k<8;k++){const dt=.0016;acc();for(const b of B){b.vx+=b.ax*dt/2;b.vy+=b.ay*dt/2;b.x+=b.vx*dt;b.y+=b.vy*dt}acc();for(const b of B){b.vx+=b.ax*dt/2;b.vy+=b.ay*dt/2}}
 x.clearRect(0,0,w,h);const s=Math.min(w*.4,h*.9);x.lineWidth=1.6*d;x.lineCap='round';
 B.forEach((b,i)=>{const t=tr[i];t.push([w/2+b.x*s,h/2+b.y*s]);if(t.length>170)t.shift();x.strokeStyle=COL[i];for(let k=1;k<t.length;k++){x.globalAlpha=k/t.length*.8;x.beginPath();x.moveTo(t[k-1][0],t[k-1][1]);x.lineTo(t[k][0],t[k][1]);x.stroke()}x.globalAlpha=1;x.shadowBlur=16*d;x.shadowColor=COL[i];x.fillStyle=COL[i];x.beginPath();x.arc(w/2+b.x*s,h/2+b.y*s,5*d,0,7);x.fill();x.shadowBlur=0})}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
