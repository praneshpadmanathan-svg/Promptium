# Watercolor Trail (Cursor & Trails)

> The pointer paints with a wet brush: soft blooms of watercolor spread along its path with darker drying edges, cycling through a harmonious palette and fading back to paper.

Source: https://promptium-jet.vercel.app/fx/watercolor-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#watercolor-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, watercolor, paint, art

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `12 (px)`: travel between blooms
- `PAL`: the colour cycle
- `fade .004`: drying and fading speed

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
const PAL=[[52,92,160],[186,72,96],[214,150,60],[86,140,98],[120,82,160]];let A=[],dry,dg,acc=0,pi=0;
onsize=()=>{dry=document.createElement('canvas');dry.width=w;dry.height=h;dg=dry.getContext('2d')};
function blob(g,b,r,al){const n=40;for(let k=0;k<3;k++){g.beginPath();for(let i=0;i<=n;i++){const a=i/n*TAU,ca=Math.cos(a),sa=Math.sin(a),rr=r*(1-k*.18)*(.7+vn(ca*1.5+b.s,sa*1.5+k*2)*.5+vn(ca*4+b.s,sa*4)*.15);i?g.lineTo(b.x+ca*rr,b.y+sa*rr):g.moveTo(b.x+ca*rr,b.y+sa*rr)}g.closePath();g.fillStyle=`rgba(${b.c[0]},${b.c[1]},${b.c[2]},${.11*al})`;g.fill()}
 g.lineWidth=1.8*d;g.strokeStyle=`rgba(${b.c[0]*.7|0},${b.c[1]*.7|0},${b.c[2]*.7|0},${.22*al})`;g.stroke()}
function frame(){acc+=Math.hypot(m.vx,m.vy);while(acc>12*d){acc-=12*d;pi+=.04;const i=Math.floor(pi)%PAL.length,j=(i+1)%PAL.length,f=pi%1,c=PAL[i].map((v,k)=>v+(PAL[j][k]-v)*f|0);A.push({x:m.x+(R()-.5)*8*d,y:m.y+(R()-.5)*8*d,R:(16+R()*22)*d,c,s:R()*99,t:0})}
 dg.globalCompositeOperation='destination-out';dg.fillStyle='rgba(0,0,0,.004)';dg.fillRect(0,0,w,h);dg.globalCompositeOperation='source-over';
 x.globalCompositeOperation='source-over';x.fillStyle='#f4efe4';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';x.drawImage(dry,0,0);
 A=A.filter(b=>{b.t+=DT;const r=b.R*(1-Math.exp(-b.t*2.2));if(b.t>1.6){dg.globalCompositeOperation='multiply';blob(dg,b,r,1);dg.globalCompositeOperation='source-over';return false}blob(x,b,r,1);return true});
 x.globalCompositeOperation='source-over'}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<200;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
