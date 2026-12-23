# Koi Follower (Cursor & Trails)

> A koi made of a flexible spine chases the pointer around a dark pond, its body undulating, fins fluttering and tail sweeping, leaving soft rings spreading in its wake.

Source: https://promptium-jet.vercel.app/fx/koi-follower.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#koi-follower · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, fish, water, procedural

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N / SEG`: spine segments and their length
- `WIDTH`: body thickness profile
- `.06`: how eagerly the head chases the pointer

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0a2a2e}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const N=16;let S=[],rings=[],rt=0;const WIDTH=[.5,.8,.95,1,.98,.92,.84,.74,.63,.52,.42,.33,.25,.18,.12,.08];
onsize=()=>{S=Array.from({length:N},(_,i)=>({x:w/2-i*10*d,y:h/2}))};
function frame(){const SEG=Math.min(w,h)*.018,BW=SEG*1.5;const g=x.createRadialGradient(w/2,h/2,0,w/2,h/2,Math.max(w,h)*.7);g.addColorStop(0,'#0f3b3f');g.addColorStop(1,'#061a1d');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(160,220,210,.04)';x.lineWidth=2*d;for(let i=0;i<8;i++){x.beginPath();for(let X=0;X<=w;X+=20*d){const Y=h*(i+.5)/8+Math.sin(X*.004/d+T*.5+i)*12*d;X?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke()}
 const hd=S[0],tx=m.x,ty=m.y,dx=tx-hd.x,dy=ty-hd.y,dd=Math.hypot(dx,dy);const sp=Math.min(dd*.06,6*d),a0=Math.atan2(dy,dx);if(dd>2*d){hd.x+=Math.cos(a0)*sp+Math.cos(a0+1.57)*Math.sin(T*7)*sp*.25;hd.y+=Math.sin(a0)*sp+Math.sin(a0+1.57)*Math.sin(T*7)*sp*.25}
 for(let i=1;i<N;i++){const a=S[i-1],b=S[i],ax=b.x-a.x,ay=b.y-a.y,l=Math.hypot(ax,ay)||1;b.x=a.x+ax/l*SEG;b.y=a.y+ay/l*SEG}
 rt-=DT;if(rt<0&&sp>.8*d){rt=.35;rings.push({x:hd.x,y:hd.y,r:4*d,a:.35})}rings=rings.filter(r=>(r.a-=.004)>0);for(const r of rings){r.r+=.7*d;x.strokeStyle=`rgba(200,240,235,${r.a})`;x.lineWidth=1.2*d;x.beginPath();x.arc(r.x,r.y,r.r,0,TAU);x.stroke()}
 const L=[],Rr=[];for(let i=0;i<N;i++){const a=S[Math.max(0,i-1)],b=S[Math.min(N-1,i+1)],an=Math.atan2(b.y-a.y,b.x-a.x)+1.5708,wv=WIDTH[i]*BW;L.push([S[i].x+Math.cos(an)*wv,S[i].y+Math.sin(an)*wv]);Rr.push([S[i].x-Math.cos(an)*wv,S[i].y-Math.sin(an)*wv])}
 const ang=i=>Math.atan2(S[i].y-S[i+1].y,S[i].x-S[i+1].x);
 x.fillStyle='rgba(0,0,0,.25)';x.beginPath();for(const[i,s]of[[3,1],[3,-1]]){const a=ang(3)+s*(2.1+Math.sin(T*6)*.25);x.ellipse(S[3].x+Math.cos(a)*BW*1.1+6*d,S[3].y+Math.sin(a)*BW*1.1+8*d,BW*.9,BW*.35,a,0,TAU)}x.fill();
 for(const s of[1,-1]){const a=ang(3)+s*(2.1+Math.sin(T*6+s)*.25);x.fillStyle='rgba(245,190,150,.75)';x.beginPath();x.ellipse(S[3].x+Math.cos(a)*BW*1.1,S[3].y+Math.sin(a)*BW*1.1,BW*.95,BW*.38,a,0,TAU);x.fill()}
 const ta=ang(N-2),sw=Math.sin(T*5)*.5;x.fillStyle='rgba(245,170,120,.8)';for(const s of[1,-1]){x.beginPath();x.moveTo(S[N-1].x,S[N-1].y);const a=ta+Math.PI+s*.5+sw;x.quadraticCurveTo(S[N-1].x+Math.cos(a)*BW*2.6,S[N-1].y+Math.sin(a)*BW*2.6,S[N-1].x+Math.cos(a+s*.5)*BW*2.2,S[N-1].y+Math.sin(a+s*.5)*BW*2.2);x.closePath();x.fill()}
 x.beginPath();L.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));for(let i=N-1;i>=0;i--)x.lineTo(Rr[i][0],Rr[i][1]);x.closePath();x.fillStyle='#f06a24';x.fill();
 x.save();x.clip();x.fillStyle='#fbf4ea';for(const[i,s,r]of[[2,.3,1.3],[7,-.4,1.1],[11,.5,.9]]){x.beginPath();x.arc(S[i].x+s*BW,S[i].y-s*BW*.5,BW*r,0,TAU);x.fill()}x.restore();
 const ha=ang(0);x.fillStyle='#111';for(const s of[1,-1]){x.beginPath();x.arc(S[0].x+Math.cos(ha+s*1.2)*BW*.38,S[0].y+Math.sin(ha+s*1.2)*BW*.38,1.6*d,0,TAU);x.fill()}}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<90;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
