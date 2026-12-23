# Cherry Blossom Drift (Particles)

> Notched cherry petals tumble in three dimensions from a flowering branch through a dusky pink sky, riding slow gusts and swirling away from the pointer.

Source: https://promptium-jet.vercel.app/fx/cherry-blossom-drift.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cherry-blossom-drift · Library: https://promptium-jet.vercel.app

Tags: canvas, petals, spring, nature, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of petals (default 150)
- `gust`: wind strength over time
- `hue 335-355`: petal colour range
- `pointer`: petals swirl around it

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f6dfe4}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const N=150;let P=[],br;
function sp(p,top){p.z=.35+R()*.65;p.x=top?R()*w*1.2-w*.1:R()*w;p.y=top?-20*d:R()*h;p.s=(5+p.z*7)*d;p.vx=0;p.vy=(.4+p.z*.8)*d;p.rot=R()*6;p.vr=(R()-.5)*.04;p.fl=R()*6;p.vf=.02+R()*.05;p.hu=335+R()*20;p.l=84+R()*10}
function petal(){x.beginPath();x.moveTo(0,1);x.bezierCurveTo(.95,.55,.85,-.6,.26,-1);x.lineTo(0,-.76);x.lineTo(-.26,-1);x.bezierCurveTo(-.85,-.6,-.95,.55,0,1);x.closePath()}
function branch(g,X,Y,a,len,wd,dp){const X2=X+Math.cos(a)*len,Y2=Y+Math.sin(a)*len;g.strokeStyle='#3d2a2e';g.lineWidth=wd;g.lineCap='round';g.beginPath();g.moveTo(X,Y);g.quadraticCurveTo((X+X2)/2+(R()-.5)*len*.3,(Y+Y2)/2+(R()-.5)*len*.3,X2,Y2);g.stroke();
 if(dp<=0||len<8*d){for(let k=0;k<3;k++){const fx=X2+(R()-.5)*14*d,fy=Y2+(R()-.5)*14*d,r=(4+R()*3)*d;g.fillStyle=`hsl(${340+R()*12},70%,${82+R()*8}%)`;for(let q=0;q<5;q++){const qa=q/5*TAU;g.beginPath();g.arc(fx+Math.cos(qa)*r*.7,fy+Math.sin(qa)*r*.7,r*.62,0,TAU);g.fill()}g.fillStyle='#d9667e';g.beginPath();g.arc(fx,fy,r*.3,0,TAU);g.fill()}return}
 const n=2+(R()<.4);for(let i=0;i<n;i++)branch(g,X2,Y2,a+(R()-.5)*1.1,len*(.62+R()*.2),wd*.65,dp-1)}
onsize=()=>{P=Array.from({length:N},()=>{const p={};sp(p,false);return p});br=document.createElement('canvas');br.width=w;br.height=h;const g=br.getContext('2d');branch(g,-10*d,h*.12,.35,Math.min(w,h)*.22,10*d,5);branch(g,-10*d,h*.02,.15,Math.min(w,h)*.16,7*d,4)};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#c9c6e0');g.addColorStop(.55,'#f2d4dc');g.addColorStop(1,'#fbe9df');x.fillStyle=g;x.fillRect(0,0,w,h);x.drawImage(br,0,0);
 const gust=(Math.sin(T*.23)*.6+Math.sin(T*.61+1)*.4)*1.2*d+.5*d;
 for(const p of P){const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy)+1,inf=Math.max(0,1-dd/(160*d));p.vx+=(-dy/dd*1.6+dx/dd*.6)*inf*d*.6;p.vx*=.95;
  p.x+=(gust+Math.sin(T*1.3+p.fl)*.4*d)*p.z+p.vx;p.y+=p.vy+(dx/dd*0+dy/dd*.8)*inf*d;p.rot+=p.vr;p.fl+=p.vf;if(p.y>h+20*d||p.x>w+40*d||p.x<-60*d)sp(p,true);
  x.save();x.translate(p.x,p.y);x.rotate(p.rot);x.scale(p.s*Math.cos(p.fl),p.s*(.75+.25*Math.sin(p.fl*.7)));x.globalAlpha=.55+p.z*.45;petal();x.fillStyle=`hsl(${p.hu},75%,${p.l}%)`;x.fill();
  x.beginPath();x.ellipse(0,.55,.22,.4,0,0,TAU);x.fillStyle=`hsla(${p.hu},70%,70%,.5)`;x.fill();x.restore()}x.globalAlpha=1}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<90;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
