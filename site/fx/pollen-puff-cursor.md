# Pollen Puff Cursor (Cursor & Trails)

> Golden pollen pours off the pointer in soft puffs that curl upward on warm air currents and fade, brighter and denser the faster you move, over a dark meadow at dusk.

Source: https://promptium-jet.vercel.app/fx/pollen-puff-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pollen-puff-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, particles, glow, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rate`: grains released per pixel of travel
- `curl noise`: the warm-air swirl
- `hue 38-52`: pollen colour

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0d140c}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
let P=[],acc=0,spr;
onsize=()=>{spr=document.createElement('canvas');spr.width=spr.height=32;const s=spr.getContext('2d'),g=s.createRadialGradient(16,16,0,16,16,16);g.addColorStop(0,'rgba(255,236,160,1)');g.addColorStop(.3,'rgba(255,200,80,.6)');g.addColorStop(1,'rgba(255,180,60,0)');s.fillStyle=g;s.fillRect(0,0,32,32)};
function frame(){x.fillStyle='rgba(13,20,12,.35)';x.fillRect(0,0,w,h);
 x.fillStyle='rgba(120,150,80,.06)';for(let i=0;i<10;i++){x.beginPath();x.arc(hs(i,9)*w,hs(i,10)*h,(30+hs(i,11)*90)*d,0,TAU);x.fill()}
 const sp=Math.hypot(m.vx,m.vy);acc+=sp*.6+.3;while(acc>1){acc--;const a=R()*TAU,r=R()*6*d;P.push({x:m.x+Math.cos(a)*r,y:m.y+Math.sin(a)*r,vx:m.vx*.12+(R()-.5)*.8*d,vy:m.vy*.12+(R()-.5)*.8*d,l:1,s:(.6+R()*1.6),dl:.005+R()*.01})}
 if(P.length>1400)P.splice(0,P.length-1400);x.globalCompositeOperation='lighter';
 for(const p of P){p.vx+=(vn(p.x*.004/d,T*.3)-.5)*.12*d;p.vy+=(vn(p.y*.004/d+50,T*.3+9)-.5)*.12*d-.02*d;p.vx*=.96;p.vy*=.96;p.x+=p.vx;p.y+=p.vy;p.l-=p.dl;
  const z=(6+p.s*6)*d*(.5+p.l*.6);x.globalAlpha=Math.max(0,p.l)*.7;x.drawImage(spr,p.x-z/2,p.y-z/2,z,z)}
 P=P.filter(p=>p.l>0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.fillStyle='#fff3c4';x.beginPath();x.arc(m.x,m.y,3*d,0,TAU);x.fill()}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
