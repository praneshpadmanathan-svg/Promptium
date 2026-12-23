# Water Trail (Cursor & Trails)

> The pointer drags through a dark pool, leaving rippling wakes from a real wave simulation, with occasional drops.

Source: https://promptium-jet.vercel.app/fx/water-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#water-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, water, simulation

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `R`: simulation cell size in px (smaller = sharper, slower)
- `.975`: wave damping
- `drop strength 26 / 90`: trail and raindrop size

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#081626}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const R=4;let cw,ch,A,Bf,img,oc,og,lx=-1,ly=-1,last=0;
function onSize(){cw=Math.ceil(W/R);ch=Math.ceil(H/R);A=new Float32Array(cw*ch);Bf=new Float32Array(cw*ch);oc=document.createElement('canvas');oc.width=cw;oc.height=ch;og=oc.getContext('2d');img=og.createImageData(cw,ch)}
function drop(px,py,s){const i=Math.floor(px/R),j=Math.floor(py/R);for(let v=-2;v<=2;v++)for(let u=-2;u<=2;u++){const a=i+u,b=j+v;if(a>0&&b>0&&a<cw-1&&b<ch-1)A[b*cw+a]+=s*(1-(u*u+v*v)/9)}}
function frame(t){if(lx<0){lx=mx;ly=my}const n=Math.ceil(Math.hypot(mx-lx,my-ly)/6);for(let k=1;k<=n;k++)drop(lx+(mx-lx)*k/n,ly+(my-ly)*k/n,26);lx=mx;ly=my;
 if(t-last>700){last=t;drop(Math.random()*W,Math.random()*H,90)}
 for(let j=1;j<ch-1;j++)for(let i=1;i<cw-1;i++){const k=j*cw+i;Bf[k]=((A[k-1]+A[k+1]+A[k-cw]+A[k+cw])/2-Bf[k])*.975}const T=A;A=Bf;Bf=T;
 const D=img.data;for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const k=j*cw+i,sx=(i>0&&i<cw-1)?A[k-1]-A[k+1]:0,sy=(j>0&&j<ch-1)?A[k-cw]-A[k+cw]:0,l=Math.max(-60,Math.min(90,(sx+sy)*1.1)),p=k*4,g=j/ch;
  D[p]=8+l*.55+g*6;D[p+1]=22+l*.8+g*18;D[p+2]=44+l+g*36;D[p+3]=255}
 og.putImageData(img,0,0);x.imageSmoothingEnabled=true;x.drawImage(oc,0,0,W,H)}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
