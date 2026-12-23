# Moon Jellyfish (Particles)

> Translucent moon jellies pulse slowly up through deep blue water, their scalloped bells contracting to push them along while trailing tentacles sway behind and marine snow drifts past.

Source: https://promptium-jet.vercel.app/fx/moon-jellyfish.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#moon-jellyfish · Library: https://promptium-jet.vercel.app

Tags: canvas, ocean, jellyfish, glow, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of jellies (default 8)
- `pulse period`: bell contraction speed
- `hue 185-285`: bell tint range
- `snow`: marine snow particle count

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#03101f}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const N=8;let J=[],S=[];
function mk(j,bottom){j.s=(22+R()*36)*d;j.x=R()*w;j.y=bottom?h+j.s*3:R()*h;j.ph=R();j.hue=185+R()*100;j.vx=0;j.vy=0;j.rot=0;j.t=Array.from({length:7},()=>Array.from({length:12},()=>({x:j.x,y:j.y})))}
onsize=()=>{J=Array.from({length:N},()=>{const j={};mk(j,false);return j}).sort((a,b)=>a.s-b.s);S=Array.from({length:140},()=>({x:R()*w,y:R()*h,r:(.4+R()*1.3)*d,v:(.1+R()*.3)*d}))};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0b3352');g.addColorStop(.5,'#06203a');g.addColorStop(1,'#020a16');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(190,220,240,.35)';for(const s of S){s.y+=s.v;s.x+=Math.sin(T*.3+s.y*.01)*.1*d;if(s.y>h)s.y=0;x.fillRect(s.x,s.y,s.r,s.r)}
 x.globalCompositeOperation='lighter';
 for(const j of J){const p=(T*.55+j.ph)%1,c=p<.3?Math.sin(p/.3*Math.PI/2):Math.cos((p-.3)/.7*Math.PI/2);
  j.vy-=.05*d*(p<.3?1:0)*(j.s/(40*d));j.vy*=.97;j.vy+=.004*d;j.vx+=Math.sin(T*.2+j.ph*9)*.004*d;const dx=j.x-m.x,dy=j.y-m.y,dd=Math.hypot(dx,dy);if(dd<160*d){j.vx+=dx/dd*.03*d;j.vy+=dy/dd*.02*d}j.vx*=.98;
  j.x+=j.vx;j.y+=j.vy;j.rot=clamp(j.vx*.25/d,-.4,.4);if(j.y<-j.s*4)mk(j,true);if(j.x<-j.s*2)j.x=w+j.s;if(j.x>w+j.s*2)j.x=-j.s;
  const bw=j.s*(1-.2*c),bh=j.s*.72*(1+.14*c),ca=Math.cos(j.rot),sa=Math.sin(j.rot);
  j.t.forEach((t,k)=>{const ox=(k/(j.t.length-1)-.5)*bw*1.7;t[0].x=j.x+ox*ca;t[0].y=j.y+ox*sa;for(let i=1;i<t.length;i++){const a=t[i],b=t[i-1],sw=Math.sin(T*1.4+i*.5+k)*1.4*d;a.x+=(b.x+sw-a.x)*.25;a.y+=(b.y+j.s*.18-a.y)*.25}
   x.beginPath();x.moveTo(t[0].x,t[0].y);for(let i=1;i<t.length;i++)x.lineTo(t[i].x,t[i].y);x.strokeStyle=`hsla(${j.hue},70%,75%,.22)`;x.lineWidth=(k%3?0.8:1.6)*d;x.stroke()});
  x.save();x.translate(j.x,j.y);x.rotate(j.rot);
  for(let k=0;k<4;k++){x.beginPath();x.moveTo((k-1.5)*bw*.22,0);for(let i=1;i<9;i++)x.lineTo((k-1.5)*bw*.22+Math.sin(T*1.1+i*.8+k)*bw*.08,i*bh*.28);x.strokeStyle=`hsla(${j.hue+20},70%,80%,.2)`;x.lineWidth=4*d;x.stroke()}
  x.beginPath();x.moveTo(-bw,0);x.bezierCurveTo(-bw,-bh*1.35,bw,-bh*1.35,bw,0);for(let i=8;i>=0;i--){const xx=-bw+bw*2*i/8;x.quadraticCurveTo(xx+bw/8,bh*.12,xx,0)}x.closePath();
  const bg=x.createRadialGradient(0,-bh*.5,0,0,-bh*.4,bw*1.2);bg.addColorStop(0,`hsla(${j.hue},80%,85%,.35)`);bg.addColorStop(.7,`hsla(${j.hue},70%,60%,.14)`);bg.addColorStop(1,`hsla(${j.hue},70%,60%,.3)`);x.fillStyle=bg;x.fill();x.strokeStyle=`hsla(${j.hue},80%,85%,.45)`;x.lineWidth=1.2*d;x.stroke();
  x.strokeStyle=`hsla(${j.hue+30},80%,85%,.45)`;x.lineWidth=2*d;for(let k=0;k<4;k++){const a=k/4*TAU+.4;x.beginPath();x.arc(Math.cos(a)*bw*.28,-bh*.45+Math.sin(a)*bh*.2,bw*.13,0,TAU);x.stroke()}x.restore()}
 x.globalCompositeOperation='source-over'}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<60;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
