# Jeweller's Loupe (Cursor & Trails)

> A brass-rimmed loupe glides over a guilloché engine-turned dial, magnifying fine rosette lines and micro-engraving too small to read without it.

Source: https://promptium-jet.vercel.app/fx/jewellers-loupe.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#jewellers-loupe · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, magnifier, watchmaking

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `Z`: magnification (default 2.6)
- `R`: loupe radius in px
- `rosette formula`: the engine-turned pattern drawn once on resize

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0d1424}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
let G,g;const Z=2.6,R=95;let px=mx,py=my;
function onSize(){G=document.createElement('canvas');G.width=W*d;G.height=H*d;g=G.getContext('2d');g.setTransform(d,0,0,d,0,0);
 g.fillStyle='#0d1424';g.fillRect(0,0,W,H);const cx=W/2,cy=H/2,M=Math.hypot(W,H)*.55;g.lineWidth=.35;
 for(let k=0;k<70;k++){const r0=24+k*(M/70);g.strokeStyle=`rgba(${190+k%3*18},205,222,${.22+.2*(k%2)})`;g.beginPath();for(let a=0;a<=6.29;a+=.01){const r=r0+5*Math.sin(a*24+k*.35)+3*Math.sin(a*7-k*.2);g.lineTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r)}g.stroke()}
 g.fillStyle='#d8c59a';g.font='3.4px Georgia,serif';g.textAlign='center';const TX='HAND FINISHED \u00b7 N\u00ba 0427 \u00b7 TWO HUNDRED HOURS \u00b7 ';
 [150,265].forEach((rr,j)=>{const n=Math.floor(6.283*rr/2.6);for(let i=0;i<n;i++){const a=i/n*6.283;g.save();g.translate(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr);g.rotate(a+Math.PI/2);g.fillText(TX[(i+j*7)%TX.length],0,0);g.restore()}})}
function frame(){px+=(mx-px)*.2;py+=(my-py)*.2;x.clearRect(0,0,W,H);x.globalAlpha=.7;x.drawImage(G,0,0,W,H);x.globalAlpha=1;
 x.save();x.beginPath();x.arc(px,py,R,0,7);x.clip();x.translate(px,py);x.scale(Z,Z);x.translate(-px,-py);x.drawImage(G,0,0,W,H);x.restore();
 const vg=x.createRadialGradient(px,py,R*.6,px,py,R);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');x.fillStyle=vg;x.beginPath();x.arc(px,py,R,0,7);x.fill();
 const rg=x.createLinearGradient(px-R,py-R,px+R,py+R);rg.addColorStop(0,'#f3e2b8');rg.addColorStop(.5,'#6d5630');rg.addColorStop(1,'#d9c08a');x.strokeStyle=rg;x.lineWidth=10;x.beginPath();x.arc(px,py,R+5,0,7);x.stroke();
 x.strokeStyle='rgba(255,255,255,.45)';x.lineWidth=.6;for(let i=-4;i<=4;i++){x.beginPath();x.moveTo(px+i*10,py+R-(i%2?14:18));x.lineTo(px+i*10,py+R-9);x.stroke()}
 x.fillStyle='rgba(255,255,255,.07)';x.beginPath();x.ellipse(px-R*.35,py-R*.45,R*.42,R*.18,-.6,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
