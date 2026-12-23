# Hero Mesh Glow (Backgrounds)

> Five large colour pools of indigo, cyan and pink drift and blend additively under a fine dot grid that fades out toward the fold.

Source: https://promptium-jet.vercel.app/fx/hero-mesh-glow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hero-mesh-glow · Library: https://promptium-jet.vercel.app

Tags: canvas, gradient, mesh, hero, ambient

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `COLS`: the five pool colours
- `r = .48`: pool size relative to the screen
- `.dots mask`: where the dot grid fades out

## Code

```html
<canvas id="c"></canvas><div class="dots"></div><div class="hc"><span>Now in public beta</span><h1>Build the thing<br>you keep sketching.</h1></div>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06061a}canvas{display:block;width:100vw;height:100vh}.dots{position:fixed;inset:0;background:radial-gradient(#ffffff30 1px,transparent 1.3px) 0 0/22px 22px;-webkit-mask:linear-gradient(#000 20%,transparent 75%);mask:linear-gradient(#000 20%,transparent 75%);pointer-events:none}.hc{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:20px;text-align:center;color:#fff;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif}.hc span{font-size:12px;padding:6px 12px;border-radius:99px;background:#ffffff14;box-shadow:inset 0 0 0 1px #ffffff26;backdrop-filter:blur(8px)}.hc h1{margin:0;font-size:clamp(28px,7vmin,64px);line-height:1.04;letter-spacing:-.045em;font-weight:650}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const COLS=['#6d5dfc','#22d3ee','#f472b6','#3b82f6','#a78bfa'];
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='#06061a';x.fillRect(0,0,w,h);x.globalCompositeOperation='lighter';
 const M=Math.max(w,h);COLS.forEach((c,i)=>{const a=T*.11+i*1.7,px=w*(.5+.36*Math.sin(a*1.3+i)),py=h*(.42+.3*Math.cos(a*.9+i*2.1)),r=M*(.42+.06*Math.sin(a*2+i));
  const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,c+'88');g.addColorStop(.5,c+'2a');g.addColorStop(1,c+'00');x.fillStyle=g;x.fillRect(0,0,w,h)});
 x.globalCompositeOperation='source-over';const v=x.createLinearGradient(0,h*.55,0,h);v.addColorStop(0,'rgba(6,6,26,0)');v.addColorStop(1,'rgba(6,6,26,.92)');x.fillStyle=v;x.fillRect(0,0,w,h)}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
