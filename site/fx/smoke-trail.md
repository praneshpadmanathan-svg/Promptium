# Smoke Trail (Cursor & Trails)

> Soft wisps of smoke curl up from the pointer, drifting, widening and fading as they rise.

Source: https://promptium-jet.vercel.app/fx/smoke-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#smoke-trail · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, smoke, trail

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rgba(205,215,235)`: smoke tint in the sprite
- `.012`: fade rate (lower = longer wisps)
- `.55`: how fast puffs widen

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
const S=document.createElement('canvas');S.width=S.height=128;{const g=S.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(205,215,235,.55)');r.addColorStop(1,'rgba(205,215,235,0)');g.fillStyle=r;g.fillRect(0,0,128,128)}
let P=[],lx=null,ly=null;
function frame(t){if(lx===null){lx=mx;ly=my}const sp=Math.hypot(mx-lx,my-ly),n=Math.min(6,1+sp/6);
 for(let i=0;i<n;i++){const k=i/n;P.push({x:lx+(mx-lx)*k,y:ly+(my-ly)*k,vx:(Math.random()-.5)*.6+(mx-lx)*.03,vy:-.4-Math.random()*.6,r:8+Math.random()*10,a:1,s:Math.random()*6})}lx=mx;ly=my;
 x.clearRect(0,0,W,H);for(let i=P.length-1;i>=0;i--){const p=P[i];p.x+=p.vx+Math.sin(t*.002+p.s)*.3;p.y+=p.vy;p.r+=.55;p.a-=.012;if(p.a<=0){P.splice(i,1);continue}
  x.globalAlpha=p.a*.5;x.drawImage(S,p.x-p.r,p.y-p.r,p.r*2,p.r*2)}x.globalAlpha=1;if(P.length>700)P.splice(0,P.length-700)}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
