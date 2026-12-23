# Paint Brush (Cursor & Trails)

> Leaves a fading brushstroke of shifting color wherever the pointer goes.

Source: https://promptium-jet.vercel.app/fx/paint-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#paint-trail · Library: https://promptium-jet.vercel.app

Tags: cursor, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values
- `size`: effect size in px
- `auto-demo`: moves on its own until the pointer moves; keep or remove

## Code

```html
<canvas id="c"></canvas>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#fff}canvas{display:block;width:100vw;height:100vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,lx,ly,hue=0,auto=true;function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();function stroke(px,py){if(lx!==undefined){const sp=Math.hypot(px-lx,py-ly);x.strokeStyle=`hsl(${hue=(hue+2)%360},85%,60%)`;x.lineWidth=Math.max(4,30-sp*.3)*d;x.lineCap='round';x.beginPath();x.moveTo(lx,ly);x.lineTo(px,py);x.stroke()}lx=px;ly=py}addEventListener('pointermove',e=>{if(auto){auto=false;lx=undefined}stroke(e.clientX*d,e.clientY*d)});(function l(t){x.fillStyle='rgba(255,255,255,.03)';x.fillRect(0,0,w,h);if(auto)stroke(w/2+Math.sin(t/700)*w*.35,h/2+Math.sin(t/430)*h*.3);requestAnimationFrame(l)})(0);
</script>
```
