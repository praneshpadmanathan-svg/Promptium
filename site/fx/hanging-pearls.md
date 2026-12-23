# Hanging Pearls (Particles)

> Two strands of pearls hang from gold pins and sway gently on a real rope simulation, each pearl softly lit with a rosy overtone.

Source: https://promptium-jet.vercel.app/fx/hanging-pearls.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hanging-pearls · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, jewellery, physics, luxury

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N=34`: pearls per strand
- `wind`: breeze strength
- `12 iterations`: string stiffness

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#efe8df}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let C=[];const N=34;
onsize=()=>{C=[];const span=Math.min(w*.7,h*1.1),y0=h*.2;for(let s=0;s<2;s++){const ax=w/2-span/2,bx=w/2+span/2,pts=[],L=span*(1.25+s*.2)/N;
 for(let i=0;i<=N;i++){const u=i/N,px=ax+(bx-ax)*u,py=y0+Math.sin(u*Math.PI)*span*(.25+s*.12);pts.push({x:px,y:py,px,py})}C.push({pts,L,r:(span/N)*.48*(s?.85:1)})}};
function frame(){const wind=(Math.sin(T*.5)*.05+Math.sin(T*1.3)*.02)*d;
 for(const ch of C){const P=ch.pts;for(let i=1;i<P.length-1;i++){const p=P[i],vx=(p.x-p.px)*.97,vy=(p.y-p.py)*.97;p.px=p.x;p.py=p.y;p.x+=vx+wind;p.y+=vy+.25*d}
  for(let it=0;it<12;it++)for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],dx=b.x-a.x,dy=b.y-a.y,dd=Math.hypot(dx,dy)||1,df=(dd-ch.L)/dd*.5;if(i>0){a.x+=dx*df;a.y+=dy*df}if(i+1<P.length-1){b.x-=dx*df;b.y-=dy*df}}}
 const bg=x.createLinearGradient(0,0,0,h);bg.addColorStop(0,'#f4eee6');bg.addColorStop(1,'#e2d7ca');x.fillStyle=bg;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(70,45,25,.07)';for(const ch of C)for(const p of ch.pts){x.beginPath();x.ellipse(p.x+ch.r*.6,p.y+ch.r*1.1,ch.r*1.05,ch.r*.8,0,0,7);x.fill()}
 for(const ch of C)for(const p of ch.pts){const r=ch.r,g=x.createRadialGradient(p.x-r*.35,p.y-r*.4,r*.05,p.x,p.y,r);g.addColorStop(0,'#fffefb');g.addColorStop(.35,'#f1e8de');g.addColorStop(.8,'#cdbfb2');g.addColorStop(1,'#a99a8c');
  x.fillStyle=g;x.beginPath();x.arc(p.x,p.y,r,0,7);x.fill();x.fillStyle='rgba(235,195,215,.14)';x.beginPath();x.arc(p.x+r*.25,p.y+r*.3,r*.5,0,7);x.fill()}
 const e=C[0].pts;for(const p of [e[0],e[e.length-1]]){x.fillStyle='#b8925a';x.beginPath();x.arc(p.x,p.y,C[0].r*.7,0,7);x.fill();x.fillStyle='#f1d9a6';x.beginPath();x.arc(p.x-C[0].r*.2,p.y-C[0].r*.2,C[0].r*.25,0,7);x.fill()}}
function still(){for(let i=0;i<240;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
