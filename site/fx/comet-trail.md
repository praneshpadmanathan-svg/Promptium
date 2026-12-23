# Comet Trail (Cursor & Trails)

> A glowing tail that follows the pointer and fades out smoothly behind it.

Source: https://promptium-jet.vercel.app/fx/comet-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#comet-trail · Library: https://promptium-jet.vercel.app

Tags: cursor, trail, canvas, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LEN`: trail length in points
- `HUE`: base hue; it shifts along the tail
- `WIDTH`: head thickness

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050507;cursor:none}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,pts=[],m={x:0,y:0},auto=true;const LEN=40,HUE=200,WIDTH=10;
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
(function loop(t){t/=1000;if(auto){m.x=w/2+Math.sin(t*1.3)*w*.32;m.y=h/2+Math.sin(t*2.1)*h*.28}
 const head=pts[0]||m;pts.unshift({x:head.x+(m.x-head.x)*.35,y:head.y+(m.y-head.y)*.35});if(pts.length>LEN)pts.pop();
 x.clearRect(0,0,w,h);x.lineCap='round';x.globalCompositeOperation='lighter';
 for(let i=1;i<pts.length;i++){const k=1-i/pts.length;x.strokeStyle=`hsla(${HUE+i*3},100%,65%,${k})`;x.lineWidth=WIDTH*k*d;x.shadowBlur=20*d;x.shadowColor=`hsl(${HUE},100%,60%)`;
  x.beginPath();x.moveTo(pts[i-1].x,pts[i-1].y);x.lineTo(pts[i].x,pts[i].y);x.stroke()}
 requestAnimationFrame(loop)})(0);
</script>
```
