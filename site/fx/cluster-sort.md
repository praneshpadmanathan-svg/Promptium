# Cluster Sort (Particles)

> Seven hundred grey points flow into five coloured clusters around labelled centroids, which keep relocating so the data regroups.

Source: https://promptium-jet.vercel.app/fx/cluster-sort.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cluster-sort · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, data, clusters, ml

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `K = 5`: number of clusters
- `4.6 (s)`: time between regroupings
- `sig`: cluster spread

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07070d}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const K=5,HUE=[250,190,320,150,35];let P=[],C=[],pt=-99;
function cents(){const out=[];let tries=0;while(out.length<K&&tries++<400){const c={x:w*(.15+R()*.7),y:h*(.18+R()*.64),n:0};if(out.every(o=>Math.hypot(o.x-c.x,o.y-c.y)>Math.min(w,h)*.24))out.push(c)}while(out.length<K)out.push({x:w*R(),y:h*R(),n:0});return out}
const gs=()=>(R()+R()+R()-1.5);
onsize=()=>{C=cents();P=Array.from({length:700},(_,i)=>({x:R()*w,y:R()*h,vx:0,vy:0,c:i%K,ox:gs(),oy:gs(),col:0}));pt=T};
function frame(){if(T-pt>4.6){pt=T;C=cents();for(const p of P)if(R()<.25)p.c=R()*K|0}
 x.fillStyle='rgba(7,7,13,.4)';x.fillRect(0,0,w,h);const sig=Math.min(w,h)*.06;for(const c of C)c.n=0;
 for(const p of P){const c=C[p.c];c.n++;const tx=c.x+p.ox*sig,ty=c.y+p.oy*sig;p.vx=(p.vx+(tx-p.x)*.012)*.9;p.vy=(p.vy+(ty-p.y)*.012)*.9;p.x+=p.vx;p.y+=p.vy;p.col=Math.min(1,p.col+.01);
  const sp=Math.hypot(p.vx,p.vy);x.fillStyle=`hsla(${HUE[p.c]},${p.col*90}%,${60+Math.min(25,sp*3)}%,.9)`;x.beginPath();x.arc(p.x,p.y,1.5*d,0,7);x.fill()}
 x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.textAlign='left';
 C.forEach((c,i)=>{const s=7*d;x.strokeStyle=`hsl(${HUE[i]},90%,75%)`;x.lineWidth=1.4*d;x.beginPath();x.moveTo(c.x-s,c.y);x.lineTo(c.x+s,c.y);x.moveTo(c.x,c.y-s);x.lineTo(c.x,c.y+s);x.stroke();
  x.beginPath();x.arc(c.x,c.y,s*1.6,0,7);x.stroke();const lb=`C${i+1} \u00b7 ${c.n}`,tw=x.measureText(lb).width;x.fillStyle='rgba(12,12,22,.85)';x.beginPath();x.roundRect(c.x+s*2,c.y-s*3.2,tw+12*d,18*d,5*d);x.fill();
  x.fillStyle=`hsl(${HUE[i]},90%,80%)`;x.fillText(lb,c.x+s*2+6*d,c.y-s*3.2+12.5*d)})}
function still(){for(let i=0;i<200;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
