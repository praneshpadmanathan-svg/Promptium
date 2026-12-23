# Falling Leaf Trail (Cursor & Trails)

> The pointer sheds autumn leaves as it moves; each one tumbles and swings down like a pendulum, lands on the forest floor and slowly fades into the drift.

Source: https://promptium-jet.vercel.app/fx/falling-leaf-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#falling-leaf-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, leaves, autumn, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `14 (px)`: travel between new leaves
- `COLS`: leaf palette
- `MAX`: leaves alive at once (default 240)

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#efe4d0}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
function lshape(k){const pts=[];for(let i=0;i<48;i++){const a=i/48*TAU,ca=Math.cos(a),sa=Math.sin(a);let r;
 if(k==0)r=(.48+.52*Math.pow(Math.abs(Math.cos(a*2.5+Math.PI/2)),.7))*(1-.3*Math.max(0,sa));else if(k==1)r=(.62+.12*Math.cos(a*7))/Math.sqrt(ca*ca/.3+sa*sa);else r=(1+.05*Math.sin(a*22))/Math.sqrt(ca*ca/.42+sa*sa*1.02)*(1-.15*sa);pts.push([ca*r,sa*r])}return pts}
const LS=[lshape(0),lshape(1),lshape(2)];
function leafAt(X,Y,s,a,flip,k,col,al){x.save();x.translate(X,Y);x.rotate(a);x.scale(s*flip,s);x.globalAlpha=al;x.beginPath();LS[k].forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));x.closePath();x.fillStyle=col;x.fill();
 x.strokeStyle='rgba(60,25,10,.4)';x.lineWidth=.07;x.beginPath();x.moveTo(0,1.25);x.lineTo(0,-.8);x.moveTo(0,.2);x.lineTo(.45,-.3);x.moveTo(0,.2);x.lineTo(-.45,-.3);x.stroke();x.restore();x.globalAlpha=1}

const COLS=['#b8321f','#d4561f','#e08a2c','#e9b23f','#9a5a24','#6f8a3a'],MAX=240;let L=[],acc=0;
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#efe6d6');g.addColorStop(1,'#dcc6a3');x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle='rgba(120,90,60,.08)';for(let i=0;i<6;i++)x.fillRect(hs(i,7)*w,0,(14+hs(i,8)*30)*d,h);
 acc+=Math.hypot(m.vx,m.vy);while(acc>14*d){acc-=14*d;L.push({x:m.x,y:m.y,cx:m.x,vx:m.vx*.15,vy:m.vy*.1,ph:R()*6,amp:(8+R()*22)*d,k:R()*3|0,c:COLS[R()*COLS.length|0],s:(7+R()*8)*d,fl:R()*6,land:0});if(L.length>MAX)L.shift()}
 const gr=h-14*d;for(const l of L){if(!l.land){l.ph+=.03;l.vx*=.95;l.cx+=l.vx;l.vy+=(1.1*d-l.vy)*.03;l.y+=l.vy*(.6+.6*Math.abs(Math.cos(l.ph)));l.x=l.cx+Math.sin(l.ph)*l.amp*Math.min(1,l.y/(h*.1)+.3);if(l.y>gr-R()*20*d){l.land=T;l.a=R()*6}}
  const al=l.land?clamp(1-(T-l.land-4)/3,0,1):1;leafAt(l.x,l.y,l.s,l.land?l.a:Math.sin(l.ph)*.9+Math.PI,l.land?.9:Math.cos(l.ph*1.4+l.fl),l.k,l.c,al)}
 L=L.filter(l=>!l.land||T-l.land<7);x.strokeStyle='rgba(80,50,30,.6)';x.lineWidth=1.5*d;x.beginPath();x.arc(m.x,m.y,9*d,0,TAU);x.stroke()}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<120;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
