# Difference Blend Cursor (Cursor & Trails)

> An ivory disc follows the pointer with mix-blend-mode difference, inverting a serif headline beneath it and swelling over links.

Source: https://promptium-jet.vercel.app/fx/difference-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#difference-cursor · Library: https://promptium-jet.vercel.app

Tags: cursor, blend-mode, css, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `22 (px)`: resting disc size
- `6 / 2.6`: growth over headline links and nav links
- `.18`: follow smoothing

## Code

```html
<main><p class="k">Collection Nº 7</p><h1><a class="hv" href="#">Time,</a> <span>held</span> <a class="hv" href="#">still.</a></h1><nav><a class="hv" href="#">Watches</a><a class="hv" href="#">Jewellery</a><a class="hv" href="#">Maison</a></nav></main><div class="cu" aria-hidden="true"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{cursor:none}main{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:4vmin;text-align:center}h1{margin:0;font:400 15vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.03em}a{color:inherit;text-decoration:none}nav{display:flex;gap:5vmin;font-size:12px;letter-spacing:.3em;text-transform:uppercase}.k{margin:0;font-size:11px;letter-spacing:.4em;text-transform:uppercase;color:#a49c8e}.cu{position:fixed;left:0;top:0;border-radius:50%;background:#f3eee4;mix-blend-mode:difference;pointer-events:none;will-change:transform,width,height}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const cu=document.querySelector('.cu');let px=mx,py=my,s=1;
(function l(t){pt(t);px+=(mx-px)*.18;py+=(my-py)*.18;const el=document.elementFromPoint(mx,my),h=el&&el.closest('.hv');s+=((h?(h.closest('nav')?2.6:6):1)-s)*.14;
 const z=22*s;cu.style.width=cu.style.height=z+'px';cu.style.transform=`translate(${px-z/2}px,${py-z/2}px)`;requestAnimationFrame(l)})(0);
</script>
```
