# Integration Orbits (3D)

> Eight integration tiles ride two tilted orbits around a glowing hub, scaling and dimming with depth as they pass in front of and behind it.

Source: https://promptium-jet.vercel.app/fx/integration-orbits.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#integration-orbits · Library: https://promptium-jet.vercel.app

Tags: 3d, canvas, orbit, integrations, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `INT`: tile labels and colours
- `tilt .32 / -.5`: orbit tilts
- `T*.25`: orbit speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05050b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const INT=[["CI", "#818cf8"], ["DB", "#22d3ee"], ["Mail", "#f472b6"], ["Pay", "#4ade80"], ["Chat", "#fb923c"], ["Auth", "#a78bfa"], ["Logs", "#facc15"], ["CDN", "#38bdf8"]];
function tile(px,py,s,lab,col,a){x.globalAlpha=a;x.save();x.shadowColor=col;x.shadowBlur=18*d*s;x.fillStyle='#11111c';x.beginPath();x.roundRect(px-22*d*s,py-22*d*s,44*d*s,44*d*s,11*d*s);x.fill();x.restore();x.globalAlpha=a;
 x.strokeStyle=col;x.lineWidth=1.2*d;x.beginPath();x.roundRect(px-22*d*s,py-22*d*s,44*d*s,44*d*s,11*d*s);x.stroke();x.fillStyle='#f2f2fa';x.font=`600 ${Math.round(11*d*s)}px -apple-system,system-ui,sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText(lab,px,py);x.globalAlpha=1}
function frame(){x.fillStyle='#05050b';x.fillRect(0,0,w,h);const cx=w/2,cy=h/2,M=Math.min(w,h);const g=x.createRadialGradient(cx,cy,0,cx,cy,M*.5);g.addColorStop(0,'rgba(124,108,255,.25)');g.addColorStop(1,'rgba(124,108,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const O=[{r:M*.25,tl:.32,sp:.25,ph:0},{r:M*.4,tl:-.5,sp:-.16,ph:1}],items=[];
 O.forEach((o,oi)=>{x.strokeStyle='rgba(165,160,255,.16)';x.lineWidth=d;x.beginPath();for(let a=0;a<=6.3;a+=.05){const X=Math.cos(a)*o.r,Z=Math.sin(a)*o.r;const y=Z*Math.sin(.95),z=Z*Math.cos(.95);const X2=X*Math.cos(o.tl)-y*Math.sin(o.tl),Y2=X*Math.sin(o.tl)+y*Math.cos(o.tl);a?x.lineTo(cx+X2,cy+Y2):x.moveTo(cx+X2,cy+Y2)}x.stroke();
  for(let k=0;k<4;k++){const a=T*o.sp+k*Math.PI/2+o.ph,X=Math.cos(a)*o.r,Z=Math.sin(a)*o.r,y=Z*Math.sin(.95),z=Z*Math.cos(.95),X2=X*Math.cos(o.tl)-y*Math.sin(o.tl),Y2=X*Math.sin(o.tl)+y*Math.cos(o.tl);items.push({x:cx+X2,y:cy+Y2,z:z/o.r,i:oi*4+k})}});
 const hub=()=>{x.save();x.shadowColor='#818cf8';x.shadowBlur=40*d;const hs=36*d;const hg=x.createLinearGradient(cx-hs,cy-hs,cx+hs,cy+hs);hg.addColorStop(0,'#6366f1');hg.addColorStop(1,'#22d3ee');x.fillStyle=hg;x.beginPath();x.roundRect(cx-hs,cy-hs,hs*2,hs*2,18*d);x.fill();x.restore();
  x.strokeStyle='rgba(255,255,255,.9)';x.lineWidth=2.4*d;x.beginPath();x.arc(cx,cy,12*d,0,7);x.stroke();x.beginPath();x.arc(cx,cy,4*d,0,7);x.fillStyle='#fff';x.fill()};
 items.sort((a,b)=>a.z-b.z);let drawn=false;for(const it of items){if(!drawn&&it.z>0){hub();drawn=true}const s=.75+(it.z+1)*.25;tile(it.x,it.y,s,INT[it.i][0],INT[it.i][1],.45+(it.z+1)*.275)}if(!drawn)hub()}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
