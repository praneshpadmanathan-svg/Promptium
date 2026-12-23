# Watercolor Bleed (Backgrounds)

> Pigment blooms open on cold-press paper one after another, their ragged edges creeping outward and pooling darker at the rim before slowly drying away.

Source: https://promptium-jet.vercel.app/fx/watercolor-bleed.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#watercolor-bleed · Library: https://promptium-jet.vercel.app

Tags: canvas, watercolor, organic, paper, art

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PAL`: pigment colours as RGB triples
- `1.4 (s)`: time between new blooms
- `16 (s)`: bloom lifetime
- `click`: drops a bloom where you press

## Code

```html
<canvas id="c"></canvas><i class="grain" aria-hidden="true"></i>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f4efe4}canvas{display:block;width:100vw;height:100vh;touch-action:none}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}</style>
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
const PAL=[[38,62,120],[176,58,72],[78,120,66],[198,140,52],[92,60,120],[40,110,128]];let B=[],next=0;
function add(px,py,age){const k=Math.max(.6,Math.min(w,h)/(900*d));B.push({x:px,y:py,R:(70+R()*150)*d*k,c:PAL[R()*PAL.length|0],s:R()*99,a0:T-(age||0)})}
onsize=()=>{B=[];for(let i=0;i<7;i++)add(R()*w,R()*h,R()*9)};
addEventListener('pointerdown',e=>add(e.clientX*d,e.clientY*d));
function poly(b,r,k,age){x.beginPath();for(let i=0;i<=72;i++){const a=i/72*TAU,ca=Math.cos(a),sa=Math.sin(a);
 const n=vn(ca*1.6+b.s,sa*1.6+k*3.1+age*.05)*.55+vn(ca*4.2+b.s*2,sa*4.2+k+age*.03)*.22,rr=r*(.68+n);
 i?x.lineTo(b.x+ca*rr,b.y+sa*rr):x.moveTo(b.x+ca*rr,b.y+sa*rr)}x.closePath()}
function frame(){if(T>next){next=T+1.4;if(B.length<14)add(R()*w,R()*h)}
 x.globalCompositeOperation='source-over';x.fillStyle='#f4efe4';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';
 B=B.filter(b=>T-b.a0<16);
 for(const b of B){const age=T-b.a0,r=b.R*(1-Math.exp(-age*.55)),al=Math.min(1,age/1.5)*Math.min(1,(16-age)/4),[cr,cg,cb]=b.c;
  for(let k=0;k<4;k++){poly(b,r*(1-k*.14),k,age);x.fillStyle=`rgba(${cr},${cg},${cb},${.1*al})`;x.fill()}
  poly(b,r,0,age);x.lineWidth=2.4*d;x.strokeStyle=`rgba(${cr*.7|0},${cg*.7|0},${cb*.7|0},${.3*al})`;x.stroke()}
 x.globalCompositeOperation='source-over'}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
