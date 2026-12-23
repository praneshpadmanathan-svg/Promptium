# Dandelion Wish Cursor (Cursor & Trails)

> The pointer carries a dandelion clock on a long stem; quick movements blow seeds off its head and they parachute away on the breeze, while the head slowly grows new ones.

Source: https://promptium-jet.vercel.app/fx/dandelion-wish-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dandelion-wish-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, seeds, wind, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SEEDS`: seeds on the head (default 90)
- `blow threshold`: pointer speed that releases seeds
- `regrow 6s`: time before a seed grows back

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#cfd9e6}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const SEEDS=90;let H=[],F=[],hx=0,hy=0;
onsize=()=>{H=Array.from({length:SEEDS},(_,i)=>{const z=1-2*(i+.5)/SEEDS,r=Math.sqrt(1-z*z),a=i*2.39996;return{u:Math.cos(a)*r,v:Math.sin(a)*r,z,on:1,t:0}});hx=m.x;hy=m.y};
function seed(X,Y,a,s,al){x.save();x.translate(X,Y);x.rotate(a);x.globalAlpha=al;x.strokeStyle='rgba(255,255,255,.9)';x.lineWidth=.8*d;x.beginPath();x.moveTo(0,0);x.lineTo(0,-s);x.stroke();x.beginPath();for(let k=-4;k<=4;k++){const b=k*.28;x.moveTo(0,-s);x.lineTo(Math.sin(b)*s*.45,-s-Math.cos(b)*s*.45)}x.stroke();x.fillStyle='#6b5a3e';x.beginPath();x.ellipse(0,0,1*d,2.2*d,0,0,TAU);x.fill();x.restore();x.globalAlpha=1}
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#9fb4d0');g.addColorStop(.6,'#e8d6c8');g.addColorStop(1,'#cfc08a');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(110,130,70,.5)';x.beginPath();x.moveTo(0,h);for(let X=0;X<=w;X+=10*d)x.lineTo(X,h*.86-vn(X*.01/d,3)*h*.06);x.lineTo(w,h);x.fill();
 hx+=(m.x-hx)*.25;hy+=(m.y-hy)*.25;const sp=Math.hypot(m.vx,m.vy),Rh=Math.min(w,h)*.06;
 x.strokeStyle='#5d7a3e';x.lineWidth=3*d;x.beginPath();x.moveTo(hx,hy);x.bezierCurveTo(hx-m.vx*2,hy+h*.3,hx+Rh,h-h*.2,hx-Rh*.5,h+10*d);x.stroke();
 for(const s of H){if(!s.on){s.t-=DT;if(s.t<0){s.on=.01}}else if(s.on<1)s.on=Math.min(1,s.on+DT*.6);
  if(s.on>=1&&sp>9*d&&R()<sp*.002/d){s.on=0;s.t=6;F.push({x:hx+s.u*Rh,y:hy+s.v*Rh,vx:m.vx*.25+s.u*2*d,vy:m.vy*.25+s.v*2*d-1*d,a:Math.atan2(s.v,s.u)+1.57,va:(R()-.5)*.04,l:1})}}
 x.fillStyle='#7d6b4a';x.beginPath();x.arc(hx,hy,Rh*.16,0,TAU);x.fill();
 for(const s of H){if(!s.on)continue;const k=s.on,al=.4+.6*(s.z*.5+.5);x.strokeStyle=`rgba(255,255,255,${al*.6*k})`;x.lineWidth=.7*d;x.beginPath();x.moveTo(hx+s.u*Rh*.16,hy+s.v*Rh*.16);x.lineTo(hx+s.u*Rh*k,hy+s.v*Rh*k);x.stroke();x.fillStyle=`rgba(255,255,255,${al*.55*k})`;x.beginPath();x.arc(hx+s.u*Rh*k,hy+s.v*Rh*k,Rh*.07*k,0,TAU);x.fill()}
 for(const f of F){f.vx+=(.25*d-f.vx)*.01+(vn(f.y*.004/d,T*.3)-.5)*.06*d;f.vy+=(-.15*d-f.vy)*.01+(vn(f.x*.004/d+20,T*.3)-.5)*.06*d;f.x+=f.vx;f.y+=f.vy;f.a+=f.va+(f.vx*.01);f.l-=.0018;seed(f.x,f.y,f.a*.3,Rh*.6,Math.min(1,f.l*3))}
 F=F.filter(f=>f.l>0&&f.y>-50*d&&f.x<w+50*d&&f.x>-50*d)}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
