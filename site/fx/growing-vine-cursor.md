# Growing Vine Cursor (Cursor & Trails)

> A green vine grows along the path the pointer has taken, unfurling alternate leaves, curling tendrils and the occasional small flower, then slowly fades back into the paper.

Source: https://promptium-jet.vercel.app/fx/growing-vine-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#growing-vine-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, growth, botanical, nature

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `22 (px)`: stem length between leaves
- `3 segments/frame`: growth speed behind the pointer
- `fade .005`: how fast old growth fades

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f4f0e4}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
let path=[],gi=0,stem,sg,leaves=[],dist=0,side=1,lx=null,ly=null;
onsize=()=>{stem=document.createElement('canvas');stem.width=w;stem.height=h;sg=stem.getContext('2d');path=[];gi=0;lx=null};
function leaf(g,l,s){g.save();g.translate(l.x,l.y);g.rotate(l.a);g.scale(s,s);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l.s*.5,-l.s*.45,l.s,0);g.quadraticCurveTo(l.s*.5,l.s*.45,0,0);g.fillStyle=l.c;g.fill();g.strokeStyle='rgba(30,60,30,.5)';g.lineWidth=.8*d/Math.max(s,.2);g.beginPath();g.moveTo(0,0);g.lineTo(l.s*.85,0);g.stroke();
 if(l.fl){g.fillStyle='#f2a6b8';for(let q=0;q<5;q++){g.beginPath();g.arc(l.s+Math.cos(q*1.256)*l.s*.3,Math.sin(q*1.256)*l.s*.3,l.s*.22,0,TAU);g.fill()}g.fillStyle='#f3c03a';g.beginPath();g.arc(l.s,0,l.s*.14,0,TAU);g.fill()}g.restore()}
function curl(X,Y,a,dir){sg.strokeStyle='#4d7a3c';sg.lineWidth=1.1*d;sg.beginPath();let r=14*d,px=X,py=Y;sg.moveTo(px,py);for(let i=0;i<40;i++){a+=dir*.28;r*=.94;px+=Math.cos(a)*r*.3;py+=Math.sin(a)*r*.3;sg.lineTo(px,py)}sg.stroke()}
function frame(){const last=path[path.length-1];if(!last||Math.hypot(m.x-last.x,m.y-last.y)>4*d)path.push({x:m.x,y:m.y});if(path.length>3000){path.splice(0,1000);gi=Math.max(0,gi-1000)}
 sg.globalCompositeOperation='destination-out';sg.fillStyle='rgba(0,0,0,.005)';sg.fillRect(0,0,w,h);sg.globalCompositeOperation='source-over';
 for(let k=0;k<3&&gi<path.length-1;k++){const a=path[gi],b=path[gi+1];gi++;const sl=Math.hypot(b.x-a.x,b.y-a.y)||1,ang=Math.atan2(b.y-a.y,b.x-a.x),wob=Math.sin(gi*.22)*4*d,px=b.x-(b.y-a.y)/sl*wob,py=b.y+(b.x-a.x)/sl*wob;
  if(lx!==null){sg.strokeStyle='#3f6b33';sg.lineWidth=2.6*d;sg.lineCap='round';sg.beginPath();sg.moveTo(lx,ly);sg.lineTo(px,py);sg.stroke()}lx=px;ly=py;dist+=sl;
  if(dist>22*d){dist=0;side*=-1;leaves.push({x:px,y:py,a:ang+side*(.8+R()*.5),g:0,s:(9+R()*8)*d,c:`hsl(${95+R()*40},${40+R()*20}%,${32+R()*16}%)`,fl:R()<.08});if(R()<.18)curl(px,py,ang-side*1.2,side)}}
 x.fillStyle='#f4f0e4';x.fillRect(0,0,w,h);x.drawImage(stem,0,0);
 leaves=leaves.filter(l=>{l.g=Math.min(1,l.g+DT*2.2);const e=1-Math.pow(1-l.g,3);if(l.g>=1){leaf(sg,l,1);return false}leaf(x,l,e);return true});
 if(lx!==null){x.fillStyle='#6b9a4a';x.beginPath();x.arc(lx,ly,3.2*d,0,TAU);x.fill()}}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<300;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
