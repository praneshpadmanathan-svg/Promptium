# Boreal Morning Fog (Backgrounds)

> Ridges of spruce recede into a pale morning, with banks of fog sliding between each row at its own pace and a soft shaft of sunlight from above.

Source: https://promptium-jet.vercel.app/fx/boreal-morning-fog.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#boreal-morning-fog · Library: https://promptium-jet.vercel.app

Tags: canvas, forest, fog, atmosphere, landscape

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ROWS`: tree colour, size and density per row
- `fog speed`: drift rate of each fog bank
- `pointer`: gentle parallax between rows

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#dfe6e6}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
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
const ROWS=[['#b7c6ca',.42,.1,60],['#94aab0',.52,.13,46],['#6f8a8f',.63,.17,34],['#46625f',.76,.22,24],['#22352f',.92,.3,16]];let L=[],F=[];
function spruce(g,X,base,H){g.beginPath();g.moveTo(X,base-H);const n=9;for(let i=1;i<=n;i++){const y=base-H+H*i/n*.92,wd=H*.2*Math.pow(i/n,.9);g.lineTo(X-wd,y);g.lineTo(X-wd*.45,y-H*.035)}g.lineTo(X-H*.02,base);g.lineTo(X+H*.02,base);for(let i=n;i>=1;i--){const y=base-H+H*i/n*.92,wd=H*.2*Math.pow(i/n,.9);g.lineTo(X+wd*.45,y-H*.035);g.lineTo(X+wd,y)}g.closePath();g.fill()}
onsize=()=>{L=ROWS.map(([col,by,sc,gap])=>{const o=document.createElement('canvas');o.width=w*1.1|0;o.height=h;const g=o.getContext('2d');g.fillStyle=col;const base=h*by,Hs=h*sc;
  g.beginPath();g.moveTo(0,h);for(let X=0;X<=o.width;X+=8*d)g.lineTo(X,base-Hs*.12*vn(X*.003/d,by*9));g.lineTo(o.width,h);g.fill();
  for(let X=-20;X<o.width+20;X+=gap*d*(.6+R()*.8))spruce(g,X,base-Hs*.1*vn(X*.003/d,by*9)+4*d,Hs*(.55+R()*.6));return o});
 F=ROWS.map((_,k)=>{const o=document.createElement('canvas'),W=320,H=90;o.width=W;o.height=H;const g=o.getContext('2d'),im=g.createImageData(W,H);
  for(let j=0;j<H;j++)for(let i=0;i<W;i++){const u=i/W,a=fb(u*6+k*13,j/H*2+k)*0.9+0.1*Math.sin(u*TAU),v=Math.sin(j/H*Math.PI);const al=Math.max(0,a-.38)*1.9*v;const o4=(j*W+i)*4;im.data[o4]=im.data[o4+1]=im.data[o4+2]=246;im.data[o4+3]=Math.min(255,al*255)}
  g.putImageData(im,0,0);return o})};
function frame(){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#e9eef0');g.addColorStop(.6,'#d6dfe0');g.addColorStop(1,'#c9d3d2');x.fillStyle=g;x.fillRect(0,0,w,h);
 const sg=x.createRadialGradient(w*.78,-h*.1,0,w*.78,-h*.1,h*.9);sg.addColorStop(0,'#fff8e6');sg.addColorStop(1,'#fff8e600');x.fillStyle=sg;x.fillRect(0,0,w,h);
 const px=(m.x/w-.5);
 L.forEach((o,k)=>{x.drawImage(o,-w*.05-px*(k+1)*8*d,0);
  const f=F[k],fw=w*1.6,fh=h*(.18+k*.05),fy=h*ROWS[k][1]-fh*.75,off=((T*(6+k*5)*d)%fw);x.globalAlpha=.75-k*.08;
  x.drawImage(f,off-fw,fy,fw,fh);x.drawImage(f,off,fy,fw,fh);x.globalAlpha=1});
 x.save();x.globalCompositeOperation='screen';x.translate(w*.7,0);x.rotate(.38);const bg=x.createLinearGradient(-w*.08,0,w*.08,0);bg.addColorStop(0,'#fff0');bg.addColorStop(.5,`rgba(255,246,220,${.16+.05*Math.sin(T*.3)})`);bg.addColorStop(1,'#fff0');x.fillStyle=bg;x.fillRect(-w*.08,-h*.2,w*.16,h*1.6);x.restore()}
function step(t){T=t;autoPath(t);m.vx=m.x-m.px;m.vy=m.y-m.py;frame();m.px=m.x;m.py=m.y}
function still(){for(let i=0;i<1;i++)step(4+i/60)}
addEventListener('resize',()=>{size();if(RM)still()});
size();m.x=m.px=w/2;m.y=m.py=h/2;
if(RM){still();addEventListener('pointermove',()=>requestAnimationFrame(()=>step(T+1/60)))}
else{let l=0;(function L(ms){DT=Math.min(.05,l?(ms-l)/1000:1/60);l=ms;step(ms/1000);requestAnimationFrame(L)})(performance.now())}
</script>
```
