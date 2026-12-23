# Butterfly Garden (Particles)

> Painted butterflies flutter on wandering paths over a cottage-garden border, settle on flowers to rest with slow wingbeats, and veer away when the pointer comes close.

Source: https://promptium-jet.vercel.app/fx/butterfly-garden.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#butterfly-garden · Library: https://promptium-jet.vercel.app

Tags: canvas, butterflies, garden, nature, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of butterflies (default 9)
- `BCOL`: wing colour and edge colour pairs
- `rest`: seconds spent on a flower
- `100 (px)`: pointer shyness radius

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#dfeedd}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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

const N=9;let B=[],FL=[];
onsize=()=>{FL=Array.from({length:Math.ceil(w/(64*d))},(_,i)=>({x:(i+.5)*64*d+(R()-.5)*30*d,y:h*(.74+R()*.18),c:['#f26b5b','#f7c948','#fbfaf5','#c86bd6','#ef8fb0'][R()*5|0],s:(6+R()*6)*d}));
 B=Array.from({length:N},(_,i)=>({x:R()*w,y:R()*h*.6,a:R()*TAU,sp:(1+R()*.8)*d,ph:R()*6,c:BCOL[i%BCOL.length],s:(1.1+R()*.6)*d,rest:0,tg:null}))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#e6f0f2');g.addColorStop(.6,'#e3eedb');g.addColorStop(1,'#9fbf8a');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(120,160,110,.25)';for(let i=0;i<14;i++){x.beginPath();x.arc(hs(i,3)*w,h*(.45+hs(i,4)*.2),(20+hs(i,5)*60)*d,0,TAU);x.fill()}
 for(const f of FL){x.strokeStyle='#4f7a3a';x.lineWidth=2*d;x.beginPath();x.moveTo(f.x,h);x.quadraticCurveTo(f.x-8*d,(f.y+h)/2,f.x,f.y);x.stroke();x.fillStyle=f.c;for(let q=0;q<6;q++){x.beginPath();x.ellipse(f.x+Math.cos(q*1.047)*f.s*.7,f.y+Math.sin(q*1.047)*f.s*.7,f.s*.6,f.s*.35,q*1.047,0,TAU);x.fill()}x.fillStyle='#e0a72e';x.beginPath();x.arc(f.x,f.y,f.s*.35,0,TAU);x.fill()}
 for(const b of B){const dx=b.x-m.x,dy=b.y-m.y,dd=Math.hypot(dx,dy);let flap;
  if(dd<100*d){b.rest=0;b.tg=null;b.a=Math.atan2(dy,dx)}
  if(b.rest>0){b.rest-=DT;flap=.35+.4*Math.abs(Math.cos(T*2+b.ph))}else{
   if(!b.tg&&R()<.003)b.tg=FL[R()*FL.length|0];
   if(b.tg){const ta=Math.atan2(b.tg.y-b.y,b.tg.x-b.x);let da=ta-b.a;da=Math.atan2(Math.sin(da),Math.cos(da));b.a+=da*.08;if(Math.hypot(b.tg.x-b.x,b.tg.y-b.y)<6*d){b.x=b.tg.x;b.y=b.tg.y;b.rest=2+R()*3;b.tg=null;b.a=-Math.PI/2+(R()-.5)}}
   else b.a+=(vn(b.ph+T*.5,0)-.5)*.3;
   if(b.x<40*d)b.a=0;if(b.x>w-40*d)b.a=Math.PI;if(b.y<30*d)b.a=Math.PI/2;if(b.y>h*.85)b.a=-Math.PI/2;
   b.x+=Math.cos(b.a)*b.sp*(dd<100*d?2.5:1);b.y+=Math.sin(b.a)*b.sp+Math.sin(T*9+b.ph)*.6*d;flap=.12+.88*Math.abs(Math.cos(T*13+b.ph))}
  bfly(b.x,b.y,b.a+Math.PI/2,b.s,flap,b.c)}}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
