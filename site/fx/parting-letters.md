# Parting Letters (Cursor & Trails)

> Letters of an editorial paragraph part gently around the pointer like water around a finger, warming to gold as they move and springing back behind it.

Source: https://promptium-jet.vercel.app/fx/parting-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#parting-letters · Library: https://promptium-jet.vercel.app

Tags: cursor, text, physics, editorial

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `R`: radius of influence in px
- `.42`: how far letters part
- `.12 / .78`: spring stiffness and damping

## Code

```html
<p class="tx" id="tx">Every piece begins as a sketch on cream paper, passes through forty pairs of hands, and leaves the atelier only when nothing more can be taken away. Slowness is the material we work in.</p>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.tx{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(82vw,760px);margin:0;font:400 clamp(20px,4.2vmin,40px)/1.5 Georgia,Times New Roman,serif;color:#e9e2d3;text-align:center}.tx .w{display:inline-block;white-space:nowrap}.tx .c{display:inline-block;will-change:transform}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const tx=document.getElementById('tx');tx.innerHTML=tx.textContent.split(' ').map(w=>'<span class="w">'+[...w].map(c=>'<span class="c">'+c+'</span>').join('')+'</span>').join(' ');
const Cs=[...tx.querySelectorAll('.c')].map(el=>({el,x:0,y:0,vx:0,vy:0,cx:0,cy:0,on:false}));const R=140;
function meas(){Cs.forEach(c=>{const r=c.el.getBoundingClientRect();c.cx=r.left+r.width/2-c.x;c.cy=r.top+r.height/2-c.y})}addEventListener('resize',meas);meas();
(function l(t){pt(t);for(const c of Cs){const dx=c.cx-mx,dy=c.cy-my,dd=Math.hypot(dx,dy)||1,f=Math.max(0,1-dd/R),tx2=dx/dd*f*f*R*.42,ty=dy/dd*f*f*R*.42;
 c.vx=(c.vx+(tx2-c.x)*.12)*.78;c.vy=(c.vy+(ty-c.y)*.12)*.78;c.x+=c.vx;c.y+=c.vy;const mv=Math.abs(c.x)+Math.abs(c.y)>.05;
 if(mv||c.on){c.on=mv;c.el.style.transform=mv?`translate(${c.x.toFixed(2)}px,${c.y.toFixed(2)}px) rotate(${(c.x*.35).toFixed(2)}deg)`:'';c.el.style.color=f>.04?`color-mix(in srgb,#d9b97a ${Math.round(f*100)}%,#e9e2d3)`:''}}
 requestAnimationFrame(l)})(0);
</script>
```
