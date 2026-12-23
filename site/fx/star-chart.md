# Star Chart (Backgrounds)

> A celestial chart in navy and gold: faint coordinate rings turn slowly while invented constellations are drawn star to star, then fade.

Source: https://promptium-jet.vercel.app/fx/star-chart.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#star-chart · Library: https://promptium-jet.vercel.app

Tags: canvas, background, night, stars, gold

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `2600`: star density (lower = more)
- `7 stars`: figure size
- `.9 s`: time per line

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050913}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let S=[],fig=null;
onsize=()=>{S=Array.from({length:Math.floor(w*h/(2600*d*d))},()=>({x:R()*w,y:R()*h,r:(R()**3*1.8+.4)*d,ph:R()*6}));fig=null};
function newFig(){const cx=w*(.2+R()*.6),cy=h*(.2+R()*.6),rad=Math.min(w,h)*.22;const pool=S.filter(s=>Math.hypot(s.x-cx,s.y-cy)<rad&&s.r>.9*d);if(pool.length<5)return null;
 const pts=[pool[R()*pool.length|0]],n=Math.min(7,pool.length);while(pts.length<n){const l=pts[pts.length-1];let best=null,bd=1e9;for(const s of pool){if(pts.includes(s))continue;const dd=Math.hypot(s.x-l.x,s.y-l.y);if(dd<bd){bd=dd;best=s}}pts.push(best)}
 const segs=[];for(let i=1;i<pts.length;i++)segs.push([pts[i-1],pts[i]]);if(pts.length>4)segs.push([pts[pts.length-1],pts[pts.length-4]]);return{segs,t0:T}}
function frame(){x.fillStyle='#050913';x.fillRect(0,0,w,h);const cx=w/2,cy=h*1.1,rot=T*.01,M=Math.max(w,h);
 x.strokeStyle='rgba(201,169,110,.07)';x.lineWidth=d;x.beginPath();for(let k=1;k<9;k++){x.moveTo(cx+k*M*.16,cy);x.arc(cx,cy,k*M*.16,0,6.2832)}for(let k=0;k<24;k++){const a=rot+k*Math.PI/12;x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a)*M*2,cy+Math.sin(a)*M*2)}x.stroke();
 x.fillStyle='#e9e4d8';for(const s of S){x.globalAlpha=.45+.4*Math.sin(T*.7+s.ph);x.beginPath();x.arc(s.x,s.y,s.r,0,7);x.fill()}x.globalAlpha=1;
 if(!fig||T-fig.t0>fig.segs.length*.9+6)fig=newFig();
 if(fig){if(RM)fig.t0=T-fig.segs.length*.9-1;const L=fig.segs.length*.9+6,el=T-fig.t0,fade=Math.min(1,Math.max(0,(L-el)/1.5));x.strokeStyle=`rgba(214,184,124,${.75*fade})`;x.lineWidth=1.1*d;
  fig.segs.forEach((sg,i)=>{const u=Math.min(1,Math.max(0,(el-i*.9)/.9));if(u<=0)return;const a=sg[0],b=sg[1];x.beginPath();x.moveTo(a.x,a.y);x.lineTo(a.x+(b.x-a.x)*u,a.y+(b.y-a.y)*u);x.stroke();
   x.fillStyle=`rgba(255,236,190,${fade})`;x.beginPath();x.arc(a.x,a.y,2.2*d,0,7);x.fill();if(u>=1){x.beginPath();x.arc(b.x,b.y,2.2*d,0,7);x.fill()}})}}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
