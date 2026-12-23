# Stardust Flow (Particles)

> Fine violet, rose and gold dust streams through slow cosmic currents, leaving soft luminous trails like a nebula forming.

Source: https://promptium-jet.vercel.app/fx/stardust-flow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stardust-flow · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, space, flow, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `1400`: particle count
- `260*d`: current scale
- `.06`: trail fade (lower = longer)

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#04040a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[];onsize=()=>{x.fillStyle='#04040a';x.fillRect(0,0,w,h);P=Array.from({length:1400},()=>({x:R()*w,y:R()*h,l:R()*400,c:R()}))};
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='rgba(4,4,10,.06)';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';const s=1/(260*d);
 for(const p of P){const a=Math.sin(p.x*s*2+T*.05)*1.7+Math.cos(p.y*s*2.3-T*.04)*1.7+Math.sin((p.x+p.y)*s*1.1+T*.03)*1.2;p.x+=Math.cos(a)*.6*d;p.y+=Math.sin(a)*.6*d;
  if(--p.l<0||p.x<0||p.x>w||p.y<0||p.y>h){p.x=R()*w;p.y=R()*h;p.l=200+R()*300}
  x.fillStyle=p.c<.6?'rgba(170,150,255,.18)':(p.c<.85?'rgba(255,170,210,.18)':'rgba(255,230,180,.25)');x.fillRect(p.x,p.y,1.2*d,1.2*d)}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<120;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
