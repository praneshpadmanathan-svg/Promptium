# Butterfly Escort (Cursor & Trails)

> Three painted butterflies flutter in loose orbits around the pointer, overshooting and circling back as it moves, and one settles on it to rest whenever the pointer is still.

Source: https://promptium-jet.vercel.app/fx/butterfly-escort.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#butterfly-escort · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, butterflies, playful, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `BCOL`: wing palettes
- `orbit radii`: how far each butterfly roams from the pointer
- `1.5 s`: stillness before one lands

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#eef3e6}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
function bwing(c0,c1){x.beginPath();x.moveTo(0,-2);x.bezierCurveTo(7,-15,22,-15,21,-4);x.bezierCurveTo(20,2,8,3,0,1);x.closePath();x.fillStyle=c0;x.fill();x.lineWidth=1.6;x.strokeStyle=c1;x.stroke();
 x.beginPath();x.moveTo(0,1);x.bezierCurveTo(11,3,17,13,9,19);x.bezierCurveTo(5,21,1,12,0,4);x.closePath();x.fillStyle=c0;x.globalAlpha*=.9;x.fill();x.stroke();x.globalAlpha/=.9;
 x.fillStyle=c1;x.beginPath();x.arc(17,-8,2.3,0,TAU);x.arc(10,14,1.8,0,TAU);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(19,-4,1.1,0,TAU);x.arc(14,-11,1,0,TAU);x.fill()}
function bfly(X,Y,ang,s,flap,c){x.save();x.translate(X,Y);x.rotate(ang);x.scale(s,s);x.save();x.scale(flap,1);bwing(c[0],c[1]);x.restore();x.save();x.scale(-flap,1);bwing(c[0],c[1]);x.restore();
 x.fillStyle=c[1];x.beginPath();x.ellipse(0,3,1.8,9,0,0,TAU);x.fill();x.strokeStyle=c[1];x.lineWidth=.8;x.beginPath();x.moveTo(0,-5);x.quadraticCurveTo(-3,-12,-5,-14);x.moveTo(0,-5);x.quadraticCurveTo(3,-12,5,-14);x.stroke();x.restore()}
const BCOL=[['#f29f3a','#2b1b12'],['#5aa9e6','#14233a'],['#f4e04d','#2a2410'],['#e86a92','#2b1420'],['#fbfaf5','#3a3a3a'],['#9b6bd6','#1e1430']];

let E=[],idle=0;
onsize=()=>{E=[0,1,3].map((k,i)=>({x:m.x,y:m.y,vx:0,vy:0,c:BCOL[k],ph:i*2.1,r1:(60+i*30)*d,r2:(40+i*20)*d,a:0}))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#f3f6ea');g.addColorStop(1,'#dfe9d2');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(let i=0;i<18;i++){x.fillStyle=`rgba(${[[244,190,200],[200,225,170],[250,225,150]][i%3].join(',')},.35)`;x.beginPath();x.arc(hs(i,12)*w,hs(i,13)*h,(20+hs(i,14)*70)*d,0,TAU);x.fill()}
 idle=Math.hypot(m.vx,m.vy)<.3*d?idle+DT:0;
 E.forEach((b,i)=>{let tx=m.x+Math.cos(T*(.9+i*.3)+b.ph)*b.r1+Math.sin(T*2.3+i)*15*d,ty=m.y+Math.sin(T*(1.2+i*.2)+b.ph)*b.r2-20*d;const land=i==0&&idle>1.5&&!m.auto;if(land){tx=m.x;ty=m.y-4*d}
  b.vx+=(tx-b.x)*(land?.05:.012);b.vy+=(ty-b.y)*(land?.05:.012);b.vx*=land?.8:.94;b.vy*=land?.8:.94;b.x+=b.vx;b.y+=b.vy+(land?0:Math.sin(T*9+b.ph)*.7*d);
  const sp=Math.hypot(b.vx,b.vy);if(sp>.3*d){let da=Math.atan2(b.vy,b.vx)+Math.PI/2-b.a;da=Math.atan2(Math.sin(da),Math.cos(da));b.a+=da*.15}
  if(land&&sp<.5*d)b.a+=(0-b.a)*.1;const flap=land&&sp<.5*d?.35+.45*Math.abs(Math.cos(T*1.8)):.12+.88*Math.abs(Math.cos(T*14+b.ph));bfly(b.x,b.y,b.a,1.3*d,flap,b.c)});
 x.fillStyle='rgba(70,90,60,.7)';x.beginPath();x.arc(m.x,m.y,3*d,0,TAU);x.fill()}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
