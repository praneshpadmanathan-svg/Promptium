# Marble Veins (Cursor & Trails)

> Wherever the pointer travels, grey and gilt veins branch through pale marble like a stone being quarried, then slowly fade into the slab.

Source: https://promptium-jet.vercel.app/fx/marble-veins.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#marble-veins · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, generative, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `26 (px)`: travel before a new vein starts
- `.45`: how much a vein wanders
- `.22`: share of gilt veins

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#efebe4}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
let V,v,BG,fc=0,lx=mx,ly=my,acc=0;const TIP=[];
function onSize(){BG=document.createElement('canvas');BG.width=W*d;BG.height=H*d;const g=BG.getContext('2d');g.setTransform(d,0,0,d,0,0);g.fillStyle='#efebe4';g.fillRect(0,0,W,H);
 for(let i=0;i<60;i++){const px=Math.random()*W,py=Math.random()*H,r=60+Math.random()*220,rg=g.createRadialGradient(px,py,0,px,py,r);rg.addColorStop(0,Math.random()<.5?'rgba(205,198,186,.35)':'rgba(255,255,255,.45)');rg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=rg;g.fillRect(px-r,py-r,r*2,r*2)}
 V=document.createElement('canvas');V.width=W*d;V.height=H*d;v=V.getContext('2d');v.setTransform(d,0,0,d,0,0);v.lineCap='round'}
function frame(){const dx=mx-lx,dy=my-ly,mv=Math.hypot(dx,dy);acc+=mv;
 if(acc>26&&TIP.length<90){acc=0;TIP.push({x:mx,y:my,a:Math.atan2(dy,dx)+(Math.random()-.5)*1.2,w:1.4+Math.random()*1.4,l:40+Math.random()*80,g:Math.random()<.22})}lx=mx;ly=my;
 for(let i=TIP.length-1;i>=0;i--){const p=TIP[i],ox=p.x,oy=p.y;p.a+=(Math.random()-.5)*.45;p.x+=Math.cos(p.a)*2.2;p.y+=Math.sin(p.a)*2.2;p.l--;p.w*=.992;
  v.strokeStyle=p.g?'rgba(184,149,90,.85)':`rgba(110,102,92,${.3+p.w*.15})`;v.lineWidth=p.w;v.beginPath();v.moveTo(ox,oy);v.lineTo(p.x,p.y);v.stroke();
  if(Math.random()<.025&&TIP.length<90)TIP.push({x:p.x,y:p.y,a:p.a+(Math.random()<.5?-.7:.7),w:p.w*.6,l:p.l*.7,g:p.g});if(p.l<=0||p.w<.25)TIP.splice(i,1)}
 if(++fc%6===0){v.globalCompositeOperation='destination-out';v.fillStyle=`rgba(0,0,0,${RM?.12:.07})`;v.fillRect(0,0,W,H);v.globalCompositeOperation='source-over'}
 x.drawImage(BG,0,0,W,H);x.drawImage(V,0,0,W,H);x.strokeStyle='#b8955a';x.lineWidth=1;x.beginPath();x.arc(mx,my,7,0,7);x.stroke()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
