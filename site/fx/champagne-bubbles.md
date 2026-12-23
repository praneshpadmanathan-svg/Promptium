# Champagne Bubbles (Cursor & Trails)

> Fine bubbles stream up from the pointer through amber liquid, wobbling and swelling as they rise, while steady columns climb from the glass floor.

Source: https://promptium-jet.vercel.app/fx/champagne-bubbles.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#champagne-bubbles · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, particles, bubbles

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SITES`: x positions of the steady bubble columns
- `.25 / .35`: bubbles per pixel moved and idle trickle
- `.012`: buoyancy (how quickly bubbles accelerate)

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:linear-gradient(#1a1208,#3a2810 60%,#6b4d1e)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const B=[];let lx=mx,ly=my,acc=0;const SITES=[.18,.5,.83];
function add(px,py,s){B.push({x:px,y:py,r:.8+Math.random()*s,vy:-(.3+Math.random()*.6),ph:Math.random()*6.28,w:.4+Math.random()*.8})}
function frame(t){x.clearRect(0,0,W,H);const mv=Math.hypot(mx-lx,my-ly);acc+=mv*.25+(RM?.05:.35);lx=mx;ly=my;
 while(acc>1&&B.length<700){acc--;add(mx+(Math.random()-.5)*16,my+(Math.random()-.5)*16,3)}acc=Math.min(acc,3);
 SITES.forEach(s=>{if(Math.random()<(RM?.05:.22))add(W*s+(Math.random()-.5)*4,H+4,1.4)});
 x.strokeStyle='rgba(255,236,190,.18)';x.lineWidth=1;x.beginPath();x.moveTo(0,H*.07);x.lineTo(W,H*.07);x.stroke();
 for(let i=B.length-1;i>=0;i--){const b=B[i];b.vy=Math.max(-5,b.vy-.012*(1+b.r*.1));b.y+=b.vy*(RM?.4:1);b.x+=Math.sin(t*.003*b.w+b.ph)*.35;b.r+=.004;
  if(b.y<H*.07){B.splice(i,1);continue}
  x.strokeStyle='rgba(255,236,190,.55)';x.lineWidth=.8;x.beginPath();x.arc(b.x,b.y,b.r,0,7);x.stroke();
  x.fillStyle='rgba(255,250,235,.85)';x.beginPath();x.arc(b.x-b.r*.35,b.y-b.r*.35,b.r*.28,0,7);x.fill()}}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
