# Halftone Sunset (Backgrounds)

> A sunset over the sea printed in two rotated halftone screens, orange and magenta overprinting on cream stock, with the sun's glitter path shimmering in the dots.

Source: https://promptium-jet.vercel.app/fx/halftone-sunset.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#halftone-sunset · Library: https://promptium-jet.vercel.app

Tags: canvas, halftone, print, sunset, retro

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `S`: screen pitch in px
- `15deg / 75deg`: screen angles of the two inks
- `scene()`: the tone map: sky, sun, sea

## Code

```html
<canvas id="c"></canvas><i class="grain" aria-hidden="true"></i>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#f5ecd9}canvas{display:block;width:100vw;height:100vh;touch-action:none}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}</style>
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
const S=11;
function scene(u,v){const hz=.58;if(v<hz){const dy=(hz-v)/hz,ds=Math.hypot(u-.62,v-.42);return [.25+.55*dy+.6*Math.exp(-ds*ds*40),.15+.35*(1-dy)+.5*Math.exp(-ds*ds*25)]}
 const dv=v-hz,col=Math.exp(-Math.pow((u-.62)/(.05+dv*.6),2)),gl=Math.max(0,Math.sin(u*80+Math.sin(v*90-T*1.5)*2+T)*.5+.5);
 return [.75-dv*.6+col*gl*.6,.55+dv*.4-col*gl*.4]}
function screen(ang,ch,color){const ca=Math.cos(ang),sa=Math.sin(ang),s=S*d,n=Math.ceil(Math.hypot(w,h)/s/2)+1;x.beginPath();
 for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const px=w/2+(i*ca-j*sa)*s,py=h/2+(i*sa+j*ca)*s;if(px<-s||py<-s||px>w+s||py>h+s)continue;
  const val=clamp(scene(px/w,py/h)[ch],0,1),r=s*.62*Math.sqrt(val);if(r<.3)continue;x.moveTo(px+r,py);x.arc(px,py,r,0,TAU)}
 x.fillStyle=color;x.fill()}
function frame(){x.globalCompositeOperation='source-over';x.fillStyle='#f5ecd9';x.fillRect(0,0,w,h);x.globalCompositeOperation='multiply';
 screen(.2618,0,'#f28c38');screen(1.309,1,'#d6407a');x.globalCompositeOperation='source-over'}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
