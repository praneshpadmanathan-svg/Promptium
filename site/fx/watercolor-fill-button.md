# Watercolor Fill Button (Buttons & Hover)

> Hovering drops a wet wash of ultramarine into a paper button: the pigment spreads out from the left with ragged, darker drying edges and soft granulation.

Source: https://promptium-jet.vercel.app/fx/watercolor-fill-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#watercolor-fill-button · Library: https://promptium-jet.vercel.app

Tags: button, svg-filter, watercolor, paint, art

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
- `#3c64a8`: pigment colour
- `scale="14"`: raggedness of the wash edge
- `inset box-shadow`: the darker drying rim

## Code

```html
<svg width="0" height="0" style="position:absolute"><filter id="wc" x="-20%" y="-40%" width="140%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="5"/><feDisplacementMap in="SourceGraphic" scale="14"/></filter></svg><button class="fx"><i class="wa"></i><span>View the series</span></button><i class="grain" aria-hidden="true"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#efe9dc;color:#1e2a44;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#1e2a44;background:#fbf8f1;border-radius:6px;padding:18px 36px;box-shadow:0 1px 0 #0001,0 8px 20px #1e2a4414;overflow:hidden;isolation:isolate;font-family:Georgia,serif;font-weight:400;letter-spacing:.02em}.fx span{position:relative;transition:color .6s .1s}.wa{position:absolute;left:-30%;top:-40%;width:70%;height:180%;border-radius:50%;background:radial-gradient(closest-side,#3c64a8cc,#3c64a8aa 70%,#2a4a88 100%);box-shadow:inset 0 0 10px 4px #1f3a74aa;filter:url(#wc);transform:scale(0);transform-origin:20% 50%;opacity:.9;mix-blend-mode:multiply;transition:transform .9s cubic-bezier(.2,.7,.2,1)}.fx:hover .wa,.fx.demo .wa{transform:scale(3.4)}.fx:hover span,.fx.demo span{color:#fbf8f1}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
