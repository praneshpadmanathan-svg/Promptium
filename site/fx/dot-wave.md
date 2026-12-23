# Dot Grid Wave (Backgrounds)

> A calm field of dots that ripples like water, with a bulge that follows the pointer.

Source: https://promptium-jet.vercel.app/fx/dot-wave.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dot-wave · Library: https://promptium-jet.vercel.app

Tags: canvas, grid, interactive, minimal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `GAP`: spacing between dots in px
- `AMP`: wave height
- `COLOR`: dot color

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a0a0c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,mx=-1e4,my=-1e4,auto=true;
const GAP=22,AMP=6,COLOR='255,255,255';
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;mx=e.clientX*d;my=e.clientY*d});
(function loop(t){t/=1000;x.clearRect(0,0,w,h);
 if(auto){mx=w/2+Math.cos(t*.7)*w*.3;my=h/2+Math.sin(t*1.1)*h*.3}
 const g=GAP*d;for(let gx=g/2;gx<w;gx+=g)for(let gy=g/2;gy<h;gy+=g){
  const dist=Math.hypot(gx-mx,gy-my),near=Math.max(0,1-dist/(160*d));
  const wave=Math.sin(gx*.012/d+t*1.6)*Math.cos(gy*.014/d+t*1.2);
  const r=(1.1+wave*.5+near*2.4)*d,yy=gy+wave*AMP*d-near*10*d;
  x.fillStyle=`rgba(${COLOR},${.25+wave*.15+near*.7})`;x.beginPath();x.arc(gx,yy,r,0,7);x.fill()}
 requestAnimationFrame(loop)})(0);
</script>
```
