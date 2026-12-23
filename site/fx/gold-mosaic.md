# Gold Mosaic (Backgrounds)

> A wall of small gold glass tiles, each set at a slightly different angle, so a slowly moving light makes them glitter unevenly.

Source: https://promptium-jet.vercel.app/fx/gold-mosaic.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gold-mosaic · Library: https://promptium-jet.vercel.app

Tags: canvas, background, gold, pattern, light

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `Math.min(w,h)/40`: tile size
- `hsl(40…)`: gold tone
- `lx / ly`: light path

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#1a140c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let G=[],cs=0,cols=0,rows=0;onsize=()=>{cs=Math.max(14,Math.min(w,h)/40)|0;cols=Math.ceil(w/cs)+1;rows=Math.ceil(h/cs)+1;G=Array.from({length:cols*rows},()=>({nx:(R()-.5)*.6,ny:(R()-.5)*.6,t:R()}))};
function frame(){x.fillStyle='#1a140c';x.fillRect(0,0,w,h);const lx=w*(.5+.4*Math.sin(T*.13)),ly=h*(.45+.35*Math.sin(T*.09+1)),R2=Math.max(w,h)*.5,gap=Math.max(1,d);
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const q=G[j*cols+i],px=i*cs,py=j*cs,dx=(lx-px)/R2,dy=(ly-py)/R2,dd=dx*dx+dy*dy;
  const sp=Math.max(0,1-((dx*.6-q.nx)**2+(dy*.6-q.ny)**2)*6),b=.25+.55*Math.exp(-dd*1.5)+sp*sp*.6;
  x.fillStyle=`hsl(${40+q.t*8},${60+q.t*15}%,${Math.min(18+b*55,92)}%)`;x.fillRect(px+gap,py+gap,cs-2*gap,cs-2*gap)}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
