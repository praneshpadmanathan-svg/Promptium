# Hanging Cloth (Particles)

> A soft curtain hanging from pins, swaying in the wind; push it with the pointer.

Source: https://promptium-jet.vercel.app/fx/hanging-cloth.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hanging-cloth · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, physics, fabric, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#e9e7e2}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let pts=[],cons=[],cw=28,ch=18,sp=10;
onsize=()=>{sp=Math.min(w*.7/cw,h*.7/ch);const ox=(w-sp*cw)/2,oy=h*.12;pts=[];cons=[];for(let j=0;j<=ch;j++)for(let i=0;i<=cw;i++)pts.push({x:ox+i*sp,y:oy+j*sp,px:ox+i*sp,py:oy+j*sp,pin:j===0&&i%4===0});for(let j=0;j<=ch;j++)for(let i=0;i<=cw;i++){const k=j*(cw+1)+i;if(i<cw)cons.push([k,k+1]);if(j<ch)cons.push([k,k+cw+1])}};
function frame(){const wind=Math.sin(T*.6)*.6+Math.sin(T*1.7)*.25;
 for(const p of pts){if(p.pin)continue;const vx=(p.x-p.px)*.985,vy=(p.y-p.py)*.985;p.px=p.x;p.py=p.y;p.x+=vx+wind*.25*d*(.6+.4*Math.sin(p.y*.01/d+T*2));p.y+=vy+.35*d;if(m.x>0){const dx=p.x-m.x,dy=p.y-m.y,dd=Math.hypot(dx,dy),RR=60*d;if(dd<RR&&dd>0){p.x+=dx/dd*(RR-dd)*.3;p.y+=dy/dd*(RR-dd)*.3}}}
 for(let it=0;it<6;it++)for(const [a,b] of cons){const A=pts[a],B=pts[b],dx=B.x-A.x,dy=B.y-A.y,dd=Math.hypot(dx,dy)||1,df=(dd-sp)/dd*.5;if(!A.pin){A.x+=dx*df;A.y+=dy*df}if(!B.pin){B.x-=dx*df;B.y-=dy*df}}
 x.clearRect(0,0,w,h);x.lineWidth=.6;
 for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const k=j*(cw+1)+i,a=pts[k],b=pts[k+1],e=pts[k+cw+2],f=pts[k+cw+1];const sh=Math.max(.3,Math.min(1,(b.x-a.x)/sp)),col=`hsl(222,30%,${24+sh*44}%)`;x.fillStyle=col;x.strokeStyle=col;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.lineTo(e.x,e.y);x.lineTo(f.x,f.y);x.closePath();x.fill();x.stroke()}
 x.fillStyle='#8e8e93';x.fillRect(pts[0].x-10*d,pts[0].y-3*d,sp*cw+20*d,4*d)}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
