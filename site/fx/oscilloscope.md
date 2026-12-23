# Oscilloscope (Backgrounds)

> A glowing green trace dancing across a phosphor screen with a faint grid.

Source: https://promptium-jet.vercel.app/fx/oscilloscope.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#oscilloscope · Library: https://promptium-jet.vercel.app

Tags: canvas, background, retro, tech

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#040a08}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
function frame(){x.fillStyle='rgba(4,10,8,.25)';x.fillRect(0,0,w,h);const gs=Math.min(w,h)/8;x.strokeStyle='rgba(120,255,200,.05)';x.lineWidth=d;x.beginPath();for(let X=(w/2)%gs;X<w;X+=gs){x.moveTo(X,0);x.lineTo(X,h)}for(let Y=(h/2)%gs;Y<h;Y+=gs){x.moveTo(0,Y);x.lineTo(w,Y)}x.stroke();
 x.beginPath();for(let i=0;i<=400;i++){const u=i/400,env=Math.sin(u*Math.PI),Y=h/2+env*(Math.sin(u*12+T*2.2)*.6+Math.sin(u*31-T*3.1)*.25+Math.sin(u*5+T*.7)*.4)*h*.18;if(i)x.lineTo(u*w,Y);else x.moveTo(0,Y)}x.strokeStyle='#7dffc8';x.lineWidth=2*d;x.shadowBlur=14*d;x.shadowColor='#3dffb0';x.stroke();x.shadowBlur=0}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
