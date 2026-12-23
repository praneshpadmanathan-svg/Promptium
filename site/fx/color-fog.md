# Color Fog (Backgrounds)

> Thick, soft fog of pink and lavender light rolling slowly across the screen.

Source: https://promptium-jet.vercel.app/fx/color-fog.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#color-fog · Library: https://promptium-jet.vercel.app

Tags: canvas, background, soft, gradient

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
<style>html,body{margin:0;height:100%;overflow:hidden;background:#c9a0d8}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const o=document.createElement('canvas'),ox=o.getContext('2d');o.width=64;o.height=40;const im=ox.createImageData(64,40);c.style.filter='blur(24px) saturate(120%)';c.style.transform='scale(1.08)';
function frame(){for(let j=0;j<40;j++)for(let i=0;i<64;i++){const v=(Math.sin(i*.13+T*.25)+Math.sin(j*.19-T*.2)+Math.sin((i+j)*.09+T*.15)+Math.sin(Math.hypot(i-32,j-20)*.18-T*.3))/4,u=Math.sin(i*.07-j*.11+T*.12),k=(j*64+i)*4;im.data[k]=200+v*55;im.data[k+1]=150+u*60-v*20;im.data[k+2]=210+u*40;im.data[k+3]=255}ox.putImageData(im,0,0);x.imageSmoothingEnabled=true;x.drawImage(o,0,0,w,h)}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
