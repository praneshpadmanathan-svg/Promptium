# Bokeh Lights (Backgrounds)

> Out-of-focus circles of warm light floating upward, like a city at night through a lens.

Source: https://promptium-jet.vercel.app/fx/bokeh.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bokeh · Library: https://promptium-jet.vercel.app

Tags: canvas, ambient, warm, particles

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of lights
- `HUES`: array of hue values
- `rise speed`: vy range

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0b0705}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,b=[];const N=40,HUES=[28,40,12,200];
function mk(y){const r=(10+Math.random()*50)*d;return{x:Math.random()*w,y:y??h+r,r,vy:(.15+Math.random()*.4)*d,hue:HUES[Math.random()*HUES.length|0],a:.08+Math.random()*.25,ph:Math.random()*6}}
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;b=Array.from({length:N},()=>mk(Math.random()*h))}addEventListener('resize',size);size();
(function loop(t){x.clearRect(0,0,w,h);x.globalCompositeOperation='lighter';
 for(const o of b){o.y-=o.vy;o.x+=Math.sin(t/2000+o.ph)*.2*d;if(o.y<-o.r)Object.assign(o,mk());
  const g=x.createRadialGradient(o.x,o.y,0,o.x,o.y,o.r);g.addColorStop(0,`hsla(${o.hue},90%,65%,${o.a})`);g.addColorStop(.7,`hsla(${o.hue},90%,60%,${o.a*.8})`);g.addColorStop(1,'transparent');
  x.fillStyle=g;x.beginPath();x.arc(o.x,o.y,o.r,0,7);x.fill()}
 x.globalCompositeOperation='source-over';requestAnimationFrame(loop)})(0);
</script>
```
