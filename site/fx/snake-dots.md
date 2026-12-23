# Dot Chain (Cursor & Trails)

> A chain of shrinking dots that slithers after the pointer.

Source: https://promptium-jet.vercel.app/fx/snake-dots.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#snake-dots · Library: https://promptium-jet.vercel.app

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
body{background:#0f0f12}canvas{display:block;width:100vw;height:100vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,auto=true,m={x:0,y:0};const N=24,P=Array.from({length:N},()=>({x:0,y:0}));function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});(function l(t){t/=1000;if(auto){m.x=w/2+Math.cos(t*1.4)*w*.3;m.y=h/2+Math.sin(t*2.3)*h*.3}x.clearRect(0,0,w,h);let px=m.x,py=m.y;P.forEach((p,i)=>{p.x+=(px-p.x)*.35;p.y+=(py-p.y)*.35;px=p.x;py=p.y;x.fillStyle=`hsl(${150+i*5},80%,${65-i}%)`;x.beginPath();x.arc(p.x,p.y,(N-i)*.6*d,0,7);x.fill()});requestAnimationFrame(l)})(0);
</script>
```
