# Autumn Leaf Fall (Particles)

> Maple, oak and birch leaves in ember reds and ochres flutter down like pendulums through a misty wood and settle into a growing drift; sweeping the pointer kicks up a gust.

Source: https://promptium-jet.vercel.app/fx/autumn-leaf-fall.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#autumn-leaf-fall · Library: https://promptium-jet.vercel.app

Tags: canvas, leaves, autumn, nature, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: leaves in the air (default 60)
- `PILE`: how many settled leaves are kept
- `COLORS`: autumn palette
- `pointer speed`: gust strength

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e9d8bf}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let d=Math.min(devicePixelRatio||1,2),w=0,h=0,T=0,DT=1/60,onsize=()=>{};
const m={x:0,y:0,px:0,py:0,vx:0,vy:0,auto:true,down:false};
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize()}
addEventListener('pointermove',e=>{m.auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
addEventListener('pointerdown',e=>{m.auto=false;m.down=true;m.x=e.clientX*d;m.y=e.clientY*d});
addEventListener('pointerup',()=>m.down=false);
function autoPath(t){if(!m.auto)return;m.x=w/2+Math.sin(t*1.1)*w*.32+Math.sin(t*2.9)*w*.05;m.y=h/2+Math.sin(t*1.7+1)*h*.28}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,TAU=Math.PI*2;
function hs(i,j){let n=(Math.imul(i,374761393)+Math.imul(j,668265263))|0;n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296}
function vn(px,py){const i=Math.floor(px),j=Math.floor(py),fx=px-i,fy=py-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy),a=hs(i,j),b=hs(i+1,j),e=hs(i,j+1),f=hs(i+1,j+1);return a+(b-a)*u+(e-a)*v+(a-b-e+f)*u*v}
function fb(px,py){return vn(px,py)*.5+vn(px*2.03+5.1,py*2.03+1.7)*.3+vn(px*4.1+9.2,py*4.1+3.3)*.2}
const N=60,PILE=170,COLORS=['#b8321f','#d4561f','#e08a2c','#e9b23f','#9a5a24','#c7472a','#7d3b1e'];let A=[],Pl=[],SH=[];
function shape(k){const pts=[];for(let i=0;i<64;i++){const a=i/64*TAU,ca=Math.cos(a),sa=Math.sin(a);let r;
 if(k==0)r=(.48+.52*Math.pow(Math.abs(Math.cos(a*2.5+Math.PI/2)),.7))*(1-.3*Math.max(0,sa));
 else if(k==1)r=(.62+.12*Math.cos(a*7))/Math.sqrt(ca*ca/.3+sa*sa);
 else r=(1+.05*Math.sin(a*22))/Math.sqrt(ca*ca/.42+sa*sa*1.02)*(1-.15*sa);pts.push([ca*r,sa*r])}return pts}
SH=[shape(0),shape(1),shape(2)];
function sp(p,top){p.k=R()*3|0;p.c=COLORS[R()*COLORS.length|0];p.s=(9+R()*12)*d;p.x=R()*w;p.y=top?-30*d:R()*h*.8;p.ph=R()*6;p.amp=(20+R()*40)*d;p.vy=(.5+R()*.6)*d;p.vx=0;p.fl=R()*6;p.cx=p.x}
function leaf(p,a,flip,al){x.save();x.translate(p.x,p.y);x.rotate(a);x.scale(p.s*flip,p.s);x.globalAlpha=al;x.beginPath();SH[p.k].forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=p.c;x.fill();
 x.strokeStyle='rgba(60,25,10,.45)';x.lineWidth=.06;x.beginPath();x.moveTo(0,1.25);x.lineTo(0,-.8);x.moveTo(0,.2);x.lineTo(.45,-.3);x.moveTo(0,.2);x.lineTo(-.45,-.3);x.stroke();x.restore()}
onsize=()=>{A=Array.from({length:N},()=>{const p={};sp(p,false);return p});Pl=[]};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#cfd3c6');g.addColorStop(.7,'#ead7b8');g.addColorStop(1,'#d9b98c');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(90,70,55,.18)';for(let i=0;i<7;i++){const tx=hs(i,4)*w,tw=(10+hs(i,5)*30)*d;x.fillRect(tx,0,tw,h*.9)}
 const ground=h*.93,sp2=Math.hypot(m.vx,m.vy);
 for(const p of A){p.ph+=.018;const sw=Math.sin(p.ph);const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy)+1;if(dd<150*d&&sp2>2*d){p.vx+=m.vx*.04*(1-dd/(150*d));p.vy-=Math.min(1.5*d,sp2*.01)}
  p.vx*=.96;p.cx+=p.vx;p.x=p.cx+sw*p.amp;p.y+=p.vy*(1+.6*Math.abs(Math.cos(p.ph)));p.vy+=(.7*d-p.vy)*.01;
  leaf(p,sw*.8+Math.PI,Math.cos(p.ph*1.3+p.fl),1);
  if(p.y>ground-R()*h*.05){Pl.push({x:p.x,y:p.y,k:p.k,c:p.c,s:p.s,a:R()*6,f:R()<.5?-1:1});if(Pl.length>PILE)Pl.shift();sp(p,true)}}
 Pl.forEach((q,i)=>leaf(q,q.a,q.f*.9,Math.min(1,(i+20)/40)));x.globalAlpha=1}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<200;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
