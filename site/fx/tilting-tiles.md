# Tilting Tiles (3D)

> A grid of dark tiles that tilt toward the pointer, lift and light up blue where it passes, settling back flat behind it.

Source: https://promptium-jet.vercel.app/fx/tilting-tiles.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tilting-tiles · Library: https://promptium-jet.vercel.app

Tags: css, 3d, grid, cursor

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `240`: pointer reach in px
- `32deg / 36px`: maximum tilt and lift
- `.12`: settle smoothing

## Code

```html
<div class="g"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.g{display:grid;grid-template-columns:repeat(7,1fr);gap:clamp(6px,1.2vw,10px);width:min(90vw,640px,150vh);perspective:800px}
.g i{aspect-ratio:1;border-radius:22%;--k:0;background:linear-gradient(135deg,hsl(215 calc(var(--k)*90%) calc(18% + var(--k)*40%)),#18181b);box-shadow:inset 0 0 0 1px #ffffff12,0 calc(var(--k)*18px) calc(var(--k)*30px) #0008;will-change:transform}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const ts=[...document.querySelectorAll('.g i')],K=ts.map(()=>0);let R=[];const meas=()=>R=ts.map(t=>{const r=t.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]});addEventListener('resize',meas);meas();
(function l(t){pt(t);ts.forEach((e,i)=>{const dx=mx-R[i][0],dy=my-R[i][1],dd=Math.hypot(dx,dy)||1,k=Math.max(0,1-dd/240);K[i]+=(k-K[i])*.12;const q=K[i];
 e.style.transform=`rotateY(${dx/dd*q*32}deg) rotateX(${-dy/dd*q*32}deg) translateZ(${q*36}px)`;e.style.setProperty('--k',q.toFixed(3))});requestAnimationFrame(l)})(0);
</script>
```
