# Node Wire Cursor (Cursor & Trails)

> In a workflow builder, a glowing wire stretches from a trigger node to the pointer and snaps onto the nearest input port, connecting it with a flash.

Source: https://promptium-jet.vercel.app/fx/node-wire-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#node-wire-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, workflow, nodes, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NODES`: node labels and positions (fractions of the screen)
- `70 (px)`: snap distance to a port
- `.55 (s)`: hover time before a wire connects

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#07070b}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const NODES=[['Trigger',.16,.5,0],['Send email',.62,.2,1],['Update record',.72,.42,1],['Post message',.62,.66,1],['Open ticket',.76,.84,1]];let links=[],snap=null,held=0,flash=[0,0,0,0,0],lt=0;
const np=i=>{const n=NODES[i];return{x:n[1]*W,y:n[2]*H,w:Math.min(150,W*.26),h:44}},port=(i,out)=>{const p=np(i);return out?[p.x+p.w/2,p.y]:[p.x-p.w/2,p.y]};
function wire(a,b,col,wd,dash){const dx=Math.max(40,Math.abs(b[0]-a[0])*.5);x.strokeStyle=col;x.lineWidth=wd;x.setLineDash(dash||[]);x.beginPath();x.moveTo(a[0],a[1]);x.bezierCurveTo(a[0]+dx,a[1],b[0]-dx,b[1],b[0],b[1]);x.stroke();x.setLineDash([])}
function frame(t){const dt=Math.min(.05,Math.max(0,t/1000-lt));lt=t/1000;x.clearRect(0,0,W,H);x.fillStyle='rgba(255,255,255,.05)';for(let gx=12;gx<W;gx+=24)for(let gy=12;gy<H;gy+=24)x.fillRect(gx,gy,1.2,1.2);
 const src=port(0,1);x.lineDashOffset=-t/40;for(const k of links)wire(src,port(k,0),'rgba(129,140,248,.85)',2,[6,6]);
 snap=null;let best=70;for(let i=1;i<NODES.length;i++){const p=port(i,0),dd=Math.hypot(p[0]-mx,p[1]-my);if(dd<best&&!links.includes(i)){best=dd;snap=i}}
 const end=snap?port(snap,0):[mx,my];wire(src,end,snap?'#67e8f9':'rgba(199,210,254,.8)',2.4);
 if(snap){held+=dt;if(held>.55){links.push(snap);flash[snap]=1;held=0;if(links.length>=4)setTimeout(()=>links=[],1400)}}else held=0;
 NODES.forEach((n,i)=>{const p=np(i);flash[i]*=.95;x.save();x.shadowColor=`rgba(103,232,249,${flash[i]*.8})`;x.shadowBlur=30*flash[i];x.fillStyle='#12121c';x.beginPath();x.roundRect(p.x-p.w/2,p.y-p.h/2,p.w,p.h,10);x.fill();x.restore();
  x.strokeStyle=i===0?'#818cf8':(links.includes(i)?'#67e8f9':'rgba(255,255,255,.14)');x.lineWidth=1;x.beginPath();x.roundRect(p.x-p.w/2+.5,p.y-p.h/2+.5,p.w,p.h,10);x.stroke();
  x.fillStyle='#e8e8f2';x.font='600 13px -apple-system,system-ui,sans-serif';x.textBaseline='middle';x.fillText(n[0],p.x-p.w/2+30,p.y);x.fillStyle=i===0?'#818cf8':'#67e8f9';x.beginPath();x.arc(p.x-p.w/2+16,p.y,4,0,7);x.fill();
  const pp=port(i,i===0);x.fillStyle=(snap===i)?'#67e8f9':'#0b0b12';x.strokeStyle='rgba(199,210,254,.8)';x.beginPath();x.arc(pp[0],pp[1],snap===i?6:4.5,0,7);x.fill();x.stroke()})}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
