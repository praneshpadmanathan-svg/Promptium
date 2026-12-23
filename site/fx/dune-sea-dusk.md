# Dune Sea at Dusk (Backgrounds)

> Crescent dunes stack toward a low sun, each with a lit face and a sharp shadowed lee, while fine sand streams off the nearest crests in the evening wind.

Source: https://promptium-jet.vercel.app/fx/dune-sea-dusk.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dune-sea-dusk · Library: https://promptium-jet.vercel.app

Tags: canvas, desert, parallax, landscape, warm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LAY`: colour pairs (lit, shadow) and scale for each dune row
- `speed`: parallax drift of each row
- `SPRAY`: sand particles blown from the crests

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f0b48a}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const LAY=[['#e9b48f','#c98a72',.16,.48,3],['#e4a57c','#b8735f',.22,.56,5],['#dc9468','#a65f4c',.3,.66,8],['#d4834f','#8f4b3a',.4,.78,12],['#c9723f','#7a3b2c',.55,.92,18]];let D=[],S=[];
onsize=()=>{D=LAY.map((L,k)=>{const n=4+(4-k);return Array.from({length:n},(_,i)=>({x:(i+R()*.6)/n,H:(.5+R()*.5),W:(.7+R()*.5)}))});S=[]};
function dune(X,base,H,W,lit,sh){x.beginPath();x.moveTo(X-W,base);x.bezierCurveTo(X-W*.5,base,X-W*.28,base-H,X,base-H);x.bezierCurveTo(X+W*.16,base-H*.72,X+W*.42,base,X+W*.85,base);x.closePath();x.fillStyle=lit;x.fill();
 x.beginPath();x.moveTo(X,base-H);x.bezierCurveTo(X+W*.16,base-H*.72,X+W*.42,base,X+W*.85,base);x.lineTo(X+W*.12,base);x.bezierCurveTo(X+W*.08,base-H*.45,X+W*.02,base-H*.82,X,base-H);x.fillStyle=sh;x.fill()}
function frame(){const g=x.createLinearGradient(0,0,0,h*.6);g.addColorStop(0,'#5a4a78');g.addColorStop(.55,'#e98a6e');g.addColorStop(1,'#f7c79a');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sg=x.createRadialGradient(w*.7,h*.42,0,w*.7,h*.42,h*.35);sg.addColorStop(0,'#fff1c9');sg.addColorStop(.12,'#ffd99a');sg.addColorStop(.13,'#ffd99a88');sg.addColorStop(1,'#ffd99a00');x.fillStyle=sg;x.fillRect(0,0,w,h);
 LAY.forEach((L,k)=>{const [lit,sh,sc,by,sp]=L,base=h*by,Hs=h*sc*.55,Ws=w*.32*(sc+.3),off=T*sp*d;
  for(const p of D[k]){const span=w+Ws*2,X=((p.x*span+off)%span+span)%span-Ws;dune(X,base,Hs*p.H,Ws*p.W,lit,sh);
   if(k>=3&&!RM&&R()<.5){S.push({x:X,y:base-Hs*p.H,vx:(1+R()*2)*d,vy:(-.3+R()*.5)*d,l:1,k})}}
  x.fillStyle=lit;x.fillRect(0,base-1,w,h-base+1)});
 S=S.filter(s=>(s.l-=.012)>0);x.fillStyle='#fde3c0';for(const s of S){s.x+=s.vx;s.y+=s.vy;s.vy+=.01*d;x.globalAlpha=s.l*.5;x.fillRect(s.x,s.y,1.4*d,1.4*d)}x.globalAlpha=1;if(S.length>900)S.splice(0,S.length-900)}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
