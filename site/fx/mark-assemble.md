# Mark Assemble (Particles)

> Two thousand particles spring together into a hexagonal product mark, scatter in a burst, then regroup as a version number.

Source: https://promptium-jet.vercel.app/fx/mark-assemble.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#mark-assemble · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, logo, morph, launch

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STEP`: sampling gap (lower = more particles)
- `shapes`: the mark and the label they assemble into
- `k=.06 / .86`: spring strength and damping

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06060c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],S=[],si=0,phase=0,pt=0;
function sample(draw){const o=document.createElement('canvas');o.width=w;o.height=h;const g=o.getContext('2d');draw(g);const D=g.getImageData(0,0,w,h).data,out=[],STEP=Math.max(4,Math.round(Math.min(w,h)/150));
 for(let y=0;y<h;y+=STEP)for(let xx=0;xx<w;xx+=STEP)if(D[(y*w+xx)*4+3]>128)out.push([xx,y]);return out}
onsize=()=>{const s=Math.min(w,h)*.26,cx=w/2,cy=h/2;
 S=[sample(g=>{g.lineWidth=s*.16;g.lineJoin='round';g.strokeStyle='#fff';g.beginPath();for(let i=0;i<6;i++){const a=i*Math.PI/3-Math.PI/2;g.lineTo(cx+Math.cos(a)*s,cy+Math.sin(a)*s)}g.closePath();g.stroke();
   g.lineWidth=s*.12;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx,cy-s*.55);g.moveTo(cx,cy);g.lineTo(cx+s*.48,cy+s*.28);g.moveTo(cx,cy);g.lineTo(cx-s*.48,cy+s*.28);g.stroke();g.beginPath();g.arc(cx,cy,s*.14,0,7);g.fillStyle='#fff';g.fill()}),
  sample(g=>{g.fillStyle='#fff';g.font=`800 ${Math.round(s*1.2)}px -apple-system,system-ui,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillText('v2.0',cx,cy)})];
 const n=Math.max(S[0].length,S[1].length);P=Array.from({length:n},(_,i)=>({x:R()*w,y:R()*h,vx:0,vy:0,i}));phase=0;pt=T};
function frame(){x.fillStyle='rgba(6,6,12,.35)';x.fillRect(0,0,w,h);const el=T-pt;
 if(phase===0&&el>3.4){phase=1;pt=T;for(const p of P){const a=R()*6.283,v=(4+R()*10)*d;p.vx=Math.cos(a)*v;p.vy=Math.sin(a)*v}}
 else if(phase===1&&el>1.1){phase=0;pt=T;si=1-si}
 const tg=S[si];x.globalCompositeOperation='lighter';
 for(const p of P){const t=tg[p.i%tg.length];if(phase===0){p.vx=(p.vx+(t[0]-p.x)*.06)*.86;p.vy=(p.vy+(t[1]-p.y)*.06)*.86}else{p.vx*=.97;p.vy*=.97}p.x+=p.vx;p.y+=p.vy;
  const u=p.x/w;x.fillStyle=`hsl(${250-u*70},95%,${62+Math.min(20,Math.hypot(p.vx,p.vy)*2)}%)`;x.fillRect(p.x,p.y,1.6*d,1.6*d)}
 x.globalCompositeOperation='source-over'}
function still(){for(let i=0;i<200;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
