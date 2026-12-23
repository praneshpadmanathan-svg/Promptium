# Perfume Mist (Cursor & Trails)

> A soft atomised mist sprays from the pointer in the direction it moves, rose, amber and iris clouds that drift, widen and dissolve.

Source: https://promptium-jet.vercel.app/fx/perfume-mist.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#perfume-mist · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, particles, perfume

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `COL`: the three mist tints (r,g,b)
- `.7`: spray cone width in radians
- `.009`: how fast each cloud dissolves

## Code

```html
<canvas id="c"></canvas><h1 class="t">Eau de nuit</h1>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 60%,#24141c,#0c0709 75%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}.t{position:fixed;inset:0;margin:0;display:grid;place-content:center;font:italic 400 12vmin/1 Georgia,Times New Roman,serif;color:#f3eee41f;pointer-events:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const COL=['232,164,160','230,185,128','201,178,217'];let SPR=[];const P=[];let lx=mx,ly=my,ang=-1.2;
function onSize(){if(SPR.length)return;SPR=COL.map(c=>{const o=document.createElement('canvas');o.width=o.height=128;const g=o.getContext('2d'),rg=g.createRadialGradient(64,64,0,64,64,64);rg.addColorStop(0,`rgba(${c},.9)`);rg.addColorStop(.45,`rgba(${c},.25)`);rg.addColorStop(1,`rgba(${c},0)`);g.fillStyle=rg;g.fillRect(0,0,128,128);return o})}
function frame(){const dx=mx-lx,dy=my-ly,mv=Math.hypot(dx,dy);if(mv>.5){const ta=Math.atan2(dy,dx);let df=ta-ang;df=Math.atan2(Math.sin(df),Math.cos(df));ang+=df*.25}lx=mx;ly=my;
 const n=RM?1:Math.min(6,1+mv*.3);for(let i=0;i<n&&P.length<520;i++){const a=ang+(Math.random()-.5)*.7,sp=.6+Math.random()*1.6+mv*.05;P.push({x:mx,y:my,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,r:5+Math.random()*9,l:1,c:SPR[(Math.random()*3)|0]})}
 x.clearRect(0,0,W,H);x.globalCompositeOperation='lighter';
 for(let i=P.length-1;i>=0;i--){const p=P[i];p.x+=p.vx;p.y+=p.vy;p.vx*=.97;p.vy=p.vy*.97-.008;p.r+=.6;p.l-=.009;if(p.l<=0){P.splice(i,1);continue}x.globalAlpha=p.l*p.l*.32;x.drawImage(p.c,p.x-p.r,p.y-p.r,p.r*2,p.r*2)}
 x.globalAlpha=1;x.globalCompositeOperation='source-over';x.fillStyle='#f3eee4';x.beginPath();x.arc(mx,my,2.5,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
