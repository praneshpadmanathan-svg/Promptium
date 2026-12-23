# Pearl Orbit (3D)

> Lustrous pearls with pink-green iridescent rims orbit a larger central pearl on tilted paths, depth-sorted so they pass in front of and behind it, tilting with the pointer.

Source: https://promptium-jet.vercel.app/fx/pearl-orbit.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pearl-orbit · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, orbit, jewellery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PE`: orbit radius, tilt, phase, speed and size per pearl
- `SPR / RIM`: pre-rendered pearl and iridescent rim sprites
- `.26`: central pearl size

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,#2a2228,#0a080a 72%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
let SPR,RIM;function onSize(){if(SPR)return;SPR=document.createElement('canvas');SPR.width=SPR.height=128;let g=SPR.getContext('2d'),rg=g.createRadialGradient(46,40,4,64,64,64);rg.addColorStop(0,'#ffffff');rg.addColorStop(.25,'#f7f1ea');rg.addColorStop(.7,'#d8ccc2');rg.addColorStop(1,'#8f857e');g.fillStyle=rg;g.beginPath();g.arc(64,64,63,0,7);g.fill();
 RIM=document.createElement('canvas');RIM.width=RIM.height=128;g=RIM.getContext('2d');rg=g.createRadialGradient(64,64,38,64,64,64);rg.addColorStop(0,'rgba(255,200,220,0)');rg.addColorStop(.8,'rgba(255,190,215,.32)');rg.addColorStop(1,'rgba(170,230,215,.5)');g.fillStyle=rg;g.beginPath();g.arc(64,64,63,0,7);g.fill()}
const PE=[];for(let i=0;i<12;i++)PE.push({r:.55+(i%4)*.2,inc:((i*.7)%1.4)-.7,ph:i*1.9,sp:(.5+((i*37)%10)/20)*(i%2?1:-1)*.6,s:.07+((i*13)%5)*.012});
const orb=(p,a)=>{const q=[Math.cos(a)*p.r,0,Math.sin(a)*p.r],ci=Math.cos(p.inc),si=Math.sin(p.inc);return [q[0],-q[2]*si,q[2]*ci]};
function frame(t){x.clearRect(0,0,W,H);const ay=(mx/W-.5)*.8+t*.00005,ax=.35+(my/H-.5)*.5,R=Math.min(W,H)*.34,tt=t*.001*(RM?.25:1),L2=[];
 x.strokeStyle='rgba(233,215,180,.08)';x.lineWidth=1;PE.forEach(p=>{x.beginPath();for(let k=0;k<=64;k++){const pp=proj(rot(orb(p,k/64*6.2832),ay,ax),R,3);k?x.lineTo(pp[0],pp[1]):x.moveTo(pp[0],pp[1])}x.stroke()});
 PE.forEach(p=>L2.push([rot(orb(p,p.ph+tt*p.sp),ay,ax),p.s]));L2.push([[0,0,0],.26]);
 L2.sort((a,b)=>b[0][2]-a[0][2]).forEach(([q,s])=>{const pp=proj(q,R,3),r=s*R*pp[2];x.drawImage(SPR,pp[0]-r,pp[1]-r,r*2,r*2);x.drawImage(RIM,pp[0]-r,pp[1]-r,r*2,r*2)})}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
