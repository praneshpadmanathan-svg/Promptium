# Watercolor Chapters (Scroll)

> Each chapter of a long page arrives with its own watercolor wash: as a heading scrolls into view a ragged bloom of pigment spreads behind it, dries to a soft stain and stays.

Source: https://promptium-jet.vercel.app/fx/scroll-watercolor-chapters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-watercolor-chapters · Library: https://promptium-jet.vercel.app

Tags: scroll, svg-filter, watercolor, editorial, reveal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `section heights`: scroll distance for each stage
- `progress()`: 0..1 progress through the pinned section
- `auto-scroll`: demo only; it stops on wheel, touch or key and can be deleted
- `CHS`: chapter numerals, titles, text and pigment colour
- `feDisplacementMap scale`: raggedness of each wash
- `threshold .35`: how much of a chapter must show before it blooms

## Code

```html
<svg width="0" height="0" style="position:absolute"><filter id="wsf" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="70"/></filter></svg><section class="ch" style="--c:#5f8fc4"><i class="ws"></i><small>Chapter I</small><h2>Wet on wet</h2><p>Paper soaked first, colour dropped in, and the water decides where it goes.</p></section><section class="ch" style="--c:#d47a8a"><i class="ws"></i><small>Chapter II</small><h2>Glazing</h2><p>Thin transparent layers, each one dry before the next, building depth slowly.</p></section><section class="ch" style="--c:#c9a24e"><i class="ws"></i><small>Chapter III</small><h2>Dry brush</h2><p>Very little water, scraped across the tooth of the paper for texture and grass.</p></section><section class="ch" style="--c:#6f9a7a"><i class="ws"></i><small>Chapter IV</small><h2>Lifting</h2><p>A damp brush or a tissue pulls colour back out to make light and cloud.</p></section><i class="grain" aria-hidden="true"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}body{background:#f5f0e6;color:#2a2722;font-family:Georgia,serif}.ch{position:relative;min-height:95vh;display:grid;align-content:center;justify-items:start;padding:0 12vw}.ws{position:absolute;left:6vw;top:50%;width:min(70vw,620px);height:min(46vw,380px);margin-top:min(-23vw,-190px);border-radius:46% 54% 50% 50%/55% 45% 55% 45%;background:radial-gradient(closest-side,color-mix(in srgb,var(--c) 55%,transparent),color-mix(in srgb,var(--c) 30%,transparent) 70%,color-mix(in srgb,var(--c) 70%,transparent) 96%,transparent);filter:url(#wsf);mix-blend-mode:multiply;transform:scale(.2);opacity:0;transition:transform 2.4s cubic-bezier(.2,.7,.2,1),opacity 1.4s}.ch.in .ws{transform:scale(1);opacity:1}.ch>*:not(.ws){position:relative}.ch small{font:500 1.5vmin system-ui;letter-spacing:.4em;text-transform:uppercase;color:#7a7364}.ch h2{margin:1vmin 0 2vmin;font:400 9vmin/1 Georgia,serif;letter-spacing:-.02em}.ch p{max-width:34ch;font-size:2.4vmin;line-height:1.6;opacity:.85}.ch h2,.ch p,.ch small{opacity:0;transform:translateY(14px);transition:opacity 1s .5s,transform 1s .5s}.ch.in h2,.ch.in p,.ch.in small{opacity:1;transform:none}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in')}),{threshold:.35});document.querySelectorAll('.ch').forEach(s=>io.observe(s));
if(RM)document.querySelectorAll('.ch').forEach(s=>s.classList.add('in'));
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
