# Constellation Navigation (3D)

> Five named constellations hang at different depths in a 3D starfield; the camera glides from one to the next on a timer, on click or with the arrow keys.

Source: https://promptium-jet.vercel.app/fx/constellation-navigation.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#constellation-navigation · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, navigation, stars

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CN`: constellation names and their 3D centres
- `4800 (ms)`: time on each constellation before flying on
- `.03`: camera glide smoothing

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,#111a30,#04060c 75%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const CN=[['Lyra',-260,-90,-400],['Cygnus',360,80,-1500],['Orion',-220,160,-2600],['Cassiopeia',300,-170,-3700],['Aquila',-40,40,-4800]].map(([n,X,Y,Z])=>{const st=[],k=6+(rnd()*3|0);for(let i=0;i<k;i++)st.push([X+(rnd()-.5)*280,Y+(rnd()-.5)*190,Z+(rnd()-.5)*160,1.1+rnd()*1.6]);return {n,c:[X,Y,Z],st}});
const BG=[];for(let i=0;i<1100;i++)BG.push([(rnd()-.5)*4200,(rnd()-.5)*2800,-5800+rnd()*6400,rnd()]);
let cur=0,last=0;const cam=[CN[0].c[0],CN[0].c[1],CN[0].c[2]+520],F=520;
function go(dn){cur=(cur+dn+CN.length)%CN.length;last=performance.now()}
addEventListener('pointerdown',()=>go(1));addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});
function P(p,ox,oy){const z=cam[2]-p[2];if(z<20)return null;const s=F/z*Math.min(W,H)/700;return [W/2+(p[0]-cam[0]-ox)*s,H/2+(p[1]-cam[1]-oy)*s,s,z]}
function frame(t){if(!last)last=t;if(t-last>(RM?8000:4800))go(1);const tg=CN[cur].c,e=RM?.06:.03;cam[0]+=(tg[0]-cam[0])*e;cam[1]+=(tg[1]-cam[1])*e;cam[2]+=(tg[2]+520-cam[2])*e;
 const ox=(mx/W-.5)*-60,oy=(my/H-.5)*-40;x.clearRect(0,0,W,H);
 for(const b of BG){const q=P(b,ox,oy);if(!q||q[3]>5200)continue;const a=Math.min(1,(5200-q[3])/2000)*(.3+.5*Math.sin(t*.0008+b[3]*30)**2),r=Math.max(.6,q[2]*1.3);x.fillStyle=`rgba(230,225,240,${a.toFixed(3)})`;x.fillRect(q[0]-r/2,q[1]-r/2,r,r)}
 CN.forEach(c=>{const cz=cam[2]-c.c[2];if(cz<60)return;const pts=c.st.map(s=>P(s,ox,oy)),near=Math.max(0,1-Math.abs(cz-520)/900);
  x.strokeStyle=`rgba(201,169,110,${(.12+near*.45).toFixed(3)})`;x.lineWidth=.8;x.beginPath();let st=false;pts.forEach(q=>{if(!q){st=false;return}if(!st){x.moveTo(q[0],q[1]);st=true}else x.lineTo(q[0],q[1])});x.stroke();
  pts.forEach((q,i)=>{if(!q)return;const r=c.st[i][3]*q[2]*2.2,g=x.createRadialGradient(q[0],q[1],0,q[0],q[1],r*4);g.addColorStop(0,'rgba(255,246,220,.95)');g.addColorStop(.25,'rgba(233,207,150,.35)');g.addColorStop(1,'rgba(233,207,150,0)');x.fillStyle=g;x.fillRect(q[0]-r*4,q[1]-r*4,r*8,r*8)});
  const cq=P([c.c[0],c.c[1]+140,c.c[2]],ox,oy);if(cq&&near>.05){x.globalAlpha=near;x.fillStyle='#efe2c4';x.font=`italic ${Math.max(12,Math.min(30,cq[2]*26))|0}px Georgia,serif`;x.textAlign='center';x.fillText(c.n,cq[0],cq[1]);x.globalAlpha=1}});
 const gap=Math.min(96,W/6),y=H-34;CN.forEach((c,i)=>{const xx=W/2+(i-(CN.length-1)/2)*gap;x.fillStyle=i===cur?'#e2c58f':'rgba(226,197,143,.35)';x.font='9px system-ui';x.textAlign='center';x.fillText(c.n.toUpperCase(),xx,y+16);x.beginPath();x.arc(xx,y,i===cur?3.5:2,0,7);x.fill()})}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
