# Fireworks (Particles)

> Rockets launch and burst into glittering shells of color.

Source: https://promptium-jet.vercel.app/fx/fireworks.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#fireworks · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, celebration, night

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: particle count
- `spawn()`: starting position, speed and look of each particle
- `loop body`: the motion rules

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#02030a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w,h,P=[],m={x:-1e4,y:-1e4,down:false},T=0;
let size=function(){w=c.width=innerWidth*d;h=c.height=innerHeight*d};size();addEventListener('resize',()=>size());
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let F=[];function boom(bx,by){const hue=R()*360;for(let i=0;i<90;i++){const a=R()*6.283,s=(R()*4+1)*d;F.push({x:bx,y:by,vx:Math.cos(a)*s,vy:Math.sin(a)*s,l:1,c:`hsl(${hue+R()*30},100%,65%)`})}}
addEventListener('pointerdown',e=>boom(e.clientX*d,e.clientY*d));setInterval(()=>boom(w*(.2+R()*.6),h*(.15+R()*.4)),900);
(function l2(){x.fillStyle='rgba(2,3,10,.2)';x.fillRect(0,0,w,h);for(const p of F){p.vy+=.05*d;p.vx*=.985;p.vy*=.985;p.x+=p.vx;p.y+=p.vy;p.l-=.012;x.globalAlpha=Math.max(0,p.l);x.fillStyle=p.c;x.fillRect(p.x,p.y,2*d,2*d)}x.globalAlpha=1;F=F.filter(p=>p.l>0);requestAnimationFrame(l2)})();
</script>
```
