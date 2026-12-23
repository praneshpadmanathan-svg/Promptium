# Letter Trail (Cursor & Trails)

> The pointer spells a word as it moves, laying letters along its path that tilt with the direction and drift away.

Source: https://promptium-jet.vercel.app/fx/letter-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#letter-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, text, trail

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WORD`: the text laid along the path
- `GAP`: distance between letters in px
- `.012`: fade speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0b0b0d}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const WORD='MOTION · ',GAP=30;let Ls=[],lx=null,ly=null,acc=0,n=0;
function frame(){if(lx===null){lx=mx;ly=my}const dx=mx-lx,dy=my-ly,dd=Math.hypot(dx,dy);acc+=dd;
 if(acc>GAP){acc=0;const ch=WORD[n++%WORD.length];if(ch!==' ')Ls.push({ch,x:mx,y:my,a:Math.atan2(dy,dx),l:1,h:(n*14)%360})}lx=mx;ly=my;
 x.clearRect(0,0,W,H);x.textAlign='center';x.textBaseline='middle';x.font='700 30px -apple-system,BlinkMacSystemFont,system-ui,sans-serif';
 for(let i=Ls.length-1;i>=0;i--){const p=Ls[i];p.l-=.012;p.y+=.25;if(p.l<=0){Ls.splice(i,1);continue}const e=1-(1-p.l)**3;
  x.save();x.translate(p.x,p.y);x.rotate(p.a);x.scale(.6+e*.4,.6+e*.4);x.globalAlpha=p.l;x.fillStyle=`hsl(${210+(p.h%60)},85%,72%)`;x.fillText(p.ch,0,0);x.restore()}x.globalAlpha=1}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
