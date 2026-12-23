# Sketchy Pencil Button (Buttons & Hover)

> A button drawn in pencil on paper: a double, wobbly outline that redraws itself on hover while diagonal graphite hatching scribbles in to fill it.

Source: https://promptium-jet.vercel.app/fx/sketchy-pencil-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sketchy-pencil-button · Library: https://promptium-jet.vercel.app

Tags: button, svg, hand-drawn, sketch, paper

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colours`: hex values in the CSS
- `:hover,.demo`: hover state; the .demo class only drives the preview
- `transition / animation`: timing and easing
- `hatch angle`: repeating-linear-gradient(-55deg,…)
- `steps(7)`: jerky hand-drawn fill timing

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet">

<svg width="0" height="0" style="position:absolute"><filter id="rgh"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.5"/></filter></svg><button class="fx"><svg class="ol" viewBox="0 0 220 64" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M5 7 C 70 2, 150 9, 215 4 C 218 22, 214 44, 216 59 C 150 62, 80 57, 4 60 C 6 42, 2 24, 5 7"/><path pathLength="1" d="M8 4 C 80 8, 140 2, 212 8 C 214 26, 217 40, 213 62 C 140 58, 70 63, 7 57 C 3 40, 9 20, 8 4"/></svg><i class="ht"></i><span>Start sketching</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4f0e4;color:#2b2a24;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:400 24px/1 'Patrick Hand',cursive;color:#2b2a24;background:none;padding:18px 40px;border-radius:0}.fx span{position:relative}.ol{position:absolute;inset:-4px;width:calc(100% + 8px);height:calc(100% + 8px);overflow:visible;filter:url(#rgh)}.ol path{fill:none;stroke:#2b2a24;stroke-width:2;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:0;vector-effect:non-scaling-stroke}.ol path+path{opacity:.55}.ht{position:absolute;inset:5px;background:repeating-linear-gradient(-55deg,#2b2a2455 0 1.5px,#0000 1.5px 6px);clip-path:inset(0 100% 0 0);transition:clip-path .55s steps(7);filter:url(#rgh)}.fx:hover .ht,.fx.demo .ht{clip-path:inset(0 0 0 0)}.fx:hover .ol path,.fx.demo .ol path{animation:rd .6s ease-out both}.fx:hover .ol path+path,.fx.demo .ol path+path{animation-delay:.15s}@keyframes rd{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
