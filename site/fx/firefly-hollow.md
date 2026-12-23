# Firefly Hollow (Particles)

> A blue-green summer night over a still pond: fireflies wander through tall grass, each glowing up slowly and dimming again, mirrored in the water and drawn gently toward the pointer.

Source: https://promptium-jet.vercel.app/fx/firefly-hollow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#firefly-hollow · Library: https://promptium-jet.vercel.app

Tags: canvas, fireflies, night, glow, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of fireflies (default 70)
- `blink cycle`: glow length and dark pause per firefly
- `pond`: reflection strip height

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05110f}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const N=70;let F=[],spr,grass;
onsize=()=>{spr=document.createElement('canvas');spr.width=spr.height=64;const s=spr.getContext('2d'),g=s.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,210,1)');g.addColorStop(.12,'rgba(230,255,120,.9)');g.addColorStop(.4,'rgba(190,255,80,.25)');g.addColorStop(1,'rgba(150,255,60,0)');s.fillStyle=g;s.fillRect(0,0,64,64);
 F=Array.from({length:N},()=>({x:R()*w,y:h*(.2+R()*.55),a:R()*TAU,sp:(.2+R()*.4)*d,ph:R()*10,per:3+R()*4,s:(.6+R()*.8)}));
 grass=document.createElement('canvas');grass.width=w;grass.height=h;const g2=grass.getContext('2d');g2.fillStyle='#020806';
 for(let i=0;i<w/(2*d);i++){const X=R()*w,H=(30+R()*120)*d,b=h*.78,lean=(R()-.5)*H*.4;g2.beginPath();g2.moveTo(X-2*d,b);g2.quadraticCurveTo(X+lean*.3,b-H*.6,X+lean,b-H);g2.quadraticCurveTo(X+lean*.3+1*d,b-H*.6,X+2*d,b);g2.fill()}
 g2.fillRect(0,h*.78,w,h*.02);for(const[X,Wd]of[[w*.05,w*.12],[w*.93,w*.1]]){g2.beginPath();g2.ellipse(X,h*.2,Wd,h*.5,0,0,TAU);g2.fill()}};
function glow(f){const c=((T+f.ph)%f.per)/f.per;return c<.35?Math.sin(c/.35*Math.PI):0}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#041016');g.addColorStop(.75,'#0a2a2a');g.addColorStop(.8,'#06181a');g.addColorStop(1,'#020a0c');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(200,230,220,.5)';for(let i=0;i<40;i++){const sx=hs(i,1)*w,sy=hs(i,2)*h*.4;x.fillRect(sx,sy,d,d)}
 x.globalCompositeOperation='lighter';
 for(const f of F){f.a+=(vn(f.ph+T*.3,f.x*.001)-.5)*.12;const dx=m.x-f.x,dy=m.y-f.y,dd=Math.hypot(dx,dy);if(dd<220*d&&!m.auto)f.a+=Math.atan2(dy,dx)-f.a>0?.02:-.02;
  f.x+=Math.cos(f.a)*f.sp;f.y+=Math.sin(f.a)*f.sp*.6;if(f.y<h*.15)f.a=Math.PI/2;if(f.y>h*.76)f.a=-Math.PI/2;if(f.x<-20)f.x=w+20;if(f.x>w+20)f.x=-20;
  const gl=glow(f),sz=(18+gl*26)*d*f.s;x.globalAlpha=.15+gl*.85;x.drawImage(spr,f.x-sz/2,f.y-sz/2,sz,sz);
  const ry=h*.8+(h*.8-f.y)*.6;if(ry<h){x.globalAlpha=(.1+gl*.4)*.6;x.drawImage(spr,f.x-sz/2,ry-sz/2,sz,sz*.7)}}
 x.globalAlpha=1;x.globalCompositeOperation='source-over';x.drawImage(grass,0,0);x.fillStyle='rgba(120,200,170,.05)';for(let i=0;i<6;i++){x.fillRect(0,h*.82+i*h*.025+Math.sin(T+i)*2*d,w,1*d)}}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
