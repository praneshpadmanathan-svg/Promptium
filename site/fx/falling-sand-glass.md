# Falling Sand Glass (Loaders)

> A brass-capped sand glass drains grain by grain into a growing cone, then turns over smoothly and starts again.

Source: https://promptium-jet.vercel.app/fx/falling-sand-glass.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#falling-sand-glass · Library: https://promptium-jet.vercel.app

Tags: loader, canvas, hourglass, timer

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `DUR`: time to drain in ms
- `bulb()`: the glass silhouette
- `#d9b77a`: sand color

## Code

```html
<div><div class="hg" id="hg"><canvas id="c" width="140" height="230"></canvas></div><p class="cp">Please wait</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0d10;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.hg{width:140px;height:230px;transition:transform .9s cubic-bezier(.65,0,.35,1)}.hg.f{transform:rotate(180deg)}.hg.n{transition:none}canvas{width:140px;height:230px;display:block}.cp{margin-top:22px;font:500 10px/1 system-ui;letter-spacing:.45em;text-transform:uppercase;color:#c9a96e;text-align:center}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const c=document.getElementById('c'),hg=document.getElementById('hg'),d=Math.min(devicePixelRatio,2),x=c.getContext('2d');c.width=140*d;c.height=230*d;x.setTransform(d,0,0,d,0,0);
const DUR=RM?9000:6000;let A=1,t0=0,flip=false;const G=[];
function bulb(){x.beginPath();x.moveTo(26,22);x.bezierCurveTo(26,82,64,96,66,115);x.bezierCurveTo(64,134,26,148,26,208);x.lineTo(114,208);x.bezierCurveTo(114,148,76,134,74,115);x.bezierCurveTo(76,96,114,82,114,22);x.closePath()}
function draw(){x.clearRect(0,0,140,230);x.save();bulb();x.clip();x.fillStyle='#d9b77a';const ly=24+(1-A)*86;x.fillRect(0,ly,140,113-ly);
 const h=(1-A)*78;if(h>0){x.beginPath();x.moveTo(20,208);x.quadraticCurveTo(70,208-h*2.1,120,208);x.closePath();x.fill()}
 if(A>0&&A<1){x.fillRect(69.2,113,1.6,95-h*.9);G.forEach(g=>{g.y+=2.4;if(g.y>205-h)g.y=115;x.fillRect(68.6+g.o,g.y,1.1,1.1)})}x.restore();
 bulb();x.strokeStyle='#ffffff55';x.lineWidth=1.4;x.stroke();x.fillStyle='rgba(255,255,255,.07)';x.fillRect(32,30,6,60);
 const cg=x.createLinearGradient(0,0,140,0);cg.addColorStop(0,'#8a6a32');cg.addColorStop(.5,'#f1dca6');cg.addColorStop(1,'#8a6a32');x.fillStyle=cg;x.fillRect(14,8,112,12);x.fillRect(14,210,112,12);x.fillRect(16,20,4,190);x.fillRect(120,20,4,190)}
for(let i=0;i<14;i++)G.push({y:115+i*7,o:(Math.random()-.5)*1.4});
(function l(t){if(!t0)t0=t;if(!flip){A=Math.max(0,1-(t-t0)/DUR);if(A===0){flip=true;hg.classList.add('f');setTimeout(()=>{hg.classList.add('n');hg.classList.remove('f');A=1;t0=0;flip=false;draw();requestAnimationFrame(()=>hg.classList.remove('n'))},950)}}draw();requestAnimationFrame(l)})(0);
</script>
```
