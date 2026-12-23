# Silk Ribbon (Cursor & Trails)

> A smooth spring-driven ribbon that flows after the pointer like a strip of silk.

Source: https://promptium-jet.vercel.app/fx/ink-ribbon.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-ribbon · Library: https://promptium-jet.vercel.app

Tags: cursor, trail, spring, elegant

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SEG`: number of segments
- `SPRING / FRICTION`: how loose the ribbon feels
- `gradient stops`: ribbon colors

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#fafafa}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,m={x:0,y:0},auto=true;const SEG=30,SPRING=.45,FRICTION=.5;
const pts=Array.from({length:SEG},()=>({x:0,y:0,vx:0,vy:0}));
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
(function loop(t){t/=1000;if(auto){m.x=w/2+Math.sin(t*.9)*w*.33;m.y=h/2+Math.sin(t*1.7)*h*.3}
 let tx=m.x,ty=m.y;for(const p of pts){p.vx+=(tx-p.x)*SPRING;p.vy+=(ty-p.y)*SPRING;p.vx*=FRICTION;p.vy*=FRICTION;p.x+=p.vx;p.y+=p.vy;tx=p.x;ty=p.y}
 x.clearRect(0,0,w,h);const g=x.createLinearGradient(pts[0].x,pts[0].y,pts[SEG-1].x,pts[SEG-1].y);g.addColorStop(0,'#111');g.addColorStop(.5,'#6d5dfc');g.addColorStop(1,'#ff6fae00');
 x.strokeStyle=g;x.lineCap=x.lineJoin='round';
 for(let i=1;i<SEG-1;i++){x.lineWidth=(1-i/SEG)*14*d;x.beginPath();x.moveTo((pts[i-1].x+pts[i].x)/2,(pts[i-1].y+pts[i].y)/2);x.quadraticCurveTo(pts[i].x,pts[i].y,(pts[i].x+pts[i+1].x)/2,(pts[i].y+pts[i+1].y)/2);x.stroke()}
 requestAnimationFrame(loop)})(0);
</script>
```
