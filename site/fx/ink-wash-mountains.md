# Ink Wash Mountains (Backgrounds)

> Sumi-e mountains in graded ink washes rise out of drifting mist on rice paper, while a few distant birds cross the sky and a small vermilion seal marks the corner.

Source: https://promptium-jet.vercel.app/fx/ink-wash-mountains.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-wash-mountains · Library: https://promptium-jet.vercel.app

Tags: canvas, ink, sumi-e, landscape, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RANGES`: base height, peak height and ink darkness per range
- `mist`: number and speed of mist banks
- `birds`: flock size

## Code

```html
<canvas id="c"></canvas><i class="grain" aria-hidden="true"></i>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#efe9dc}canvas{display:block;width:100vw;height:100vh;touch-action:none}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}</style>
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
const RANGES=[[.5,.22,.25],[.62,.28,.45],[.74,.3,.7],[.9,.26,.92]];let M=[],mist=[],birds=[];
function ridgeY(X,k){let y=0,a=1,f=.0022/d;for(let o=0;o<5;o++){y+=a*(1-Math.abs(vn(X*f+k*31,k*7+o)*2-1));a*=.5;f*=2.1}return y/1.9}
onsize=()=>{M=RANGES.map(([by,hh,ink],k)=>{const o=document.createElement('canvas');o.width=w;o.height=h;const g=o.getContext('2d'),base=h*by,H=h*hh;
  g.beginPath();g.moveTo(0,h);let top=h;for(let X=0;X<=w;X+=3*d){const y=base-H*Math.pow(ridgeY(X,k),1.6);top=Math.min(top,y);g.lineTo(X,y)}g.lineTo(w,h);g.closePath();
  const gr=g.createLinearGradient(0,top,0,base+h*.05);gr.addColorStop(0,`rgba(28,30,34,${ink})`);gr.addColorStop(.55,`rgba(40,42,46,${ink*.45})`);gr.addColorStop(1,'rgba(40,42,46,0)');g.fillStyle=gr;g.fill();
  g.beginPath();for(let X=0;X<=w;X+=3*d){const y=base-H*Math.pow(ridgeY(X,k),1.6);X?g.lineTo(X,y):g.moveTo(X,y)}g.strokeStyle=`rgba(20,22,24,${ink*.5})`;g.lineWidth=1.2*d;g.stroke();return o});
 mist=Array.from({length:9},(_,i)=>({x:R()*w,y:h*(.45+i*.055),rw:w*(.25+R()*.3),rh:h*(.04+R()*.04),s:(4+R()*8)*d,k:Math.min(3,i/2|0)}));
 birds=Array.from({length:5},(_,i)=>({x:w*(.2+i*.04),y:h*(.22+R()*.08),ph:R()*6}))};
function frame(){x.fillStyle='#efe9dc';x.fillRect(0,0,w,h);const sg=x.createRadialGradient(w*.3,h*.26,0,w*.3,h*.26,h*.12);sg.addColorStop(0,'rgba(240,226,200,.9)');sg.addColorStop(1,'rgba(240,226,200,0)');x.fillStyle=sg;x.fillRect(0,0,w,h);
 M.forEach((o,k)=>{x.drawImage(o,0,0);for(const s of mist){if(s.k!==k)continue;s.x+=s.s*DT;if(s.x-s.rw>w)s.x=-s.rw;const g=x.createRadialGradient(s.x,s.y,0,s.x,s.y,s.rw);g.addColorStop(0,'rgba(239,233,220,.85)');g.addColorStop(1,'rgba(239,233,220,0)');x.save();x.translate(s.x,s.y);x.scale(1,s.rh/s.rw);x.translate(-s.x,-s.y);x.fillStyle=g;x.fillRect(s.x-s.rw,s.y-s.rw,s.rw*2,s.rw*2);x.restore()}});
 x.strokeStyle='rgba(30,30,32,.75)';x.lineWidth=1.3*d;x.lineCap='round';for(const b of birds){b.x+=6*d*DT;if(b.x>w*1.1)b.x=-w*.1;const f=Math.sin(T*5+b.ph)*4*d,s=6*d;x.beginPath();x.moveTo(b.x-s,b.y-f);x.quadraticCurveTo(b.x-s*.4,b.y-f*.3-2*d,b.x,b.y);x.quadraticCurveTo(b.x+s*.4,b.y-f*.3-2*d,b.x+s,b.y-f);x.stroke()}
 const s=Math.min(w,h)*.05,sx=w-s*2.2,sy=h-s*2.4;x.fillStyle='rgba(178,42,32,.85)';x.fillRect(sx,sy,s,s*1.25);x.strokeStyle='#efe9dc';x.lineWidth=2*d;x.strokeRect(sx+s*.18,sy+s*.18,s*.64,s*.89);x.beginPath();x.moveTo(sx+s*.5,sy+s*.3);x.lineTo(sx+s*.5,sy+s*.95);x.moveTo(sx+s*.3,sy+s*.6);x.lineTo(sx+s*.7,sy+s*.6);x.stroke()}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
