# Smoke Ribbons (Backgrounds)

> Three slow ribbons of soft smoke, one faintly warm, unfurl and overlap across a dark room.

Source: https://promptium-jet.vercel.app/fx/smoke-ribbons.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#smoke-ribbons · Library: https://promptium-jet.vercel.app

Tags: canvas, background, smoke, atmosphere, dark

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `10 strands`: strands per ribbon
- `.025`: smoke opacity
- `T*.15`: drift speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#08080a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
onsize=()=>{x.fillStyle='#08080a';x.fillRect(0,0,w,h)};
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='rgba(8,8,10,.08)';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';
 for(let k=0;k<3;k++)for(let j=0;j<10;j++){const o=j/10;x.beginPath();
  for(let i=0;i<=60;i++){const u=i/60,X=u*w,Y=h*(.5+(k-1)*.18)+Math.sin(u*3+T*.15+k*2+o*.6)*h*.12+Math.sin(u*7-T*.22+k+o*1.4)*h*.04+(o-.5)*h*.05*Math.sin(u*4+T*.3+k);i?x.lineTo(X,Y):x.moveTo(X,Y)}
  x.strokeStyle=k==1?'rgba(225,205,170,.025)':'rgba(190,200,220,.025)';x.lineWidth=(6+o*20)*d;x.stroke()}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<90;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
