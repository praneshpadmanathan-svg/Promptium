# Stitch Trail (Cursor & Trails)

> The pointer sews a running stitch of champagne thread across woven linen, each stitch with its own shadow and needle holes, slowly unpicking over time.

Source: https://promptium-jet.vercel.app/fx/stitch-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stitch-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, trail, fashion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `10 / 6`: stitch and gap length in px
- `.0016`: how quickly stitches unpick
- `thread colors`: rgba values in the three stroke passes

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:repeating-linear-gradient(0deg,#0000 0 2px,#00000009 2px 3px),repeating-linear-gradient(90deg,#0000 0 2px,#0000000b 2px 3px),#ebe3d4}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const ST=[];let sx=mx,sy=my,on=true,na=0;
function frame(){let dx=mx-sx,dy=my-sy,dd=Math.hypot(dx,dy);
 while(dd>=(on?10:6)){const l=on?10:6,nx=sx+dx/dd*l,ny=sy+dy/dd*l;if(on)ST.push({a:sx,b:sy,c:nx,e:ny,t:1});on=!on;sx=nx;sy=ny;dx=mx-sx;dy=my-sy;dd=Math.hypot(dx,dy)}
 if(ST.length>700)ST.splice(0,ST.length-700);x.clearRect(0,0,W,H);x.lineCap='round';
 for(let i=ST.length-1;i>=0;i--){const s=ST[i];s.t-=RM?.004:.0016;if(s.t<=0){ST.splice(i,1);continue}const al=Math.min(1,s.t*2);
  x.strokeStyle=`rgba(60,40,20,${.22*al})`;x.lineWidth=3;x.beginPath();x.moveTo(s.a+1,s.b+1.5);x.lineTo(s.c+1,s.e+1.5);x.stroke();
  x.strokeStyle=`rgba(184,146,82,${al})`;x.lineWidth=2.2;x.beginPath();x.moveTo(s.a,s.b);x.lineTo(s.c,s.e);x.stroke();
  x.strokeStyle=`rgba(255,240,205,${.6*al})`;x.lineWidth=.7;x.beginPath();x.moveTo(s.a,s.b-.6);x.lineTo(s.c,s.e-.6);x.stroke();
  x.fillStyle=`rgba(70,55,40,${.45*al})`;x.fillRect(s.a-1,s.b-1,1.6,1.6);x.fillRect(s.c-1,s.e-1,1.6,1.6)}
 const L2=ST[ST.length-1];if(L2){const ta=Math.atan2(L2.e-L2.b,L2.c-L2.a);let df=ta-na;df=Math.atan2(Math.sin(df),Math.cos(df));na+=df*.2}
 x.save();x.translate(mx,my);x.rotate(na);const ng=x.createLinearGradient(-26,0,4,0);ng.addColorStop(0,'#8e9399');ng.addColorStop(.6,'#eef1f4');ng.addColorStop(1,'#9aa0a6');x.strokeStyle=ng;x.lineWidth=1.6;x.beginPath();x.moveTo(-26,0);x.lineTo(4,0);x.stroke();x.strokeStyle='#5c6066';x.lineWidth=.6;x.beginPath();x.ellipse(-22,0,2.4,.8,0,0,7);x.stroke();x.restore()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
