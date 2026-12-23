# Constellation (Backgrounds)

> Drifting points that link with hairlines when close, and reach toward the pointer.

Source: https://promptium-jet.vercel.app/fx/constellation.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#constellation · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, network, tech

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of points
- `LINK`: link distance in px
- `COLOR`: line and dot color

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06070b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,p=[],m={x:-1e4,y:-1e4};
const LINK=120,COLOR='140,180,255';
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;const N=Math.min(140,Math.floor(innerWidth*innerHeight/9000));
 p=Array.from({length:N},()=>({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.4*d,vy:(Math.random()-.5)*.4*d}))}
addEventListener('resize',size);size();addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>m.x=-1e4);
(function loop(){x.clearRect(0,0,w,h);const L=LINK*d;
 for(const a of p){a.x+=a.vx;a.y+=a.vy;if(a.x<0||a.x>w)a.vx*=-1;if(a.y<0||a.y>h)a.vy*=-1}
 const all=p.concat([m]);
 for(let i=0;i<p.length;i++)for(let j=i+1;j<all.length;j++){const a=p[i],b=all[j],dd=Math.hypot(a.x-b.x,a.y-b.y);
  if(dd<L){x.strokeStyle=`rgba(${COLOR},${(1-dd/L)*.6})`;x.lineWidth=d*.8;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke()}}
 x.fillStyle=`rgb(${COLOR})`;for(const a of p){x.beginPath();x.arc(a.x,a.y,1.6*d,0,7);x.fill()}
 requestAnimationFrame(loop)})();
</script>
```
