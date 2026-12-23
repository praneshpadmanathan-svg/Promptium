# Origami Fold Button (Buttons & Hover)

> A crisp paper button whose right half folds over along a centre crease on hover like an origami flap, revealing a second colour with soft shading in the fold.

Source: https://promptium-jet.vercel.app/fx/origami-fold-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#origami-fold-button · Library: https://promptium-jet.vercel.app

Tags: button, 3d, paper, origami, css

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
- `perspective(600px)`: depth of the fold
- `rotateY(-180deg)`: how far the flap folds
- `crease gradients`: shading of each paper face

## Code

```html
<button class="fx"><span class="a">Fold here</span><i class="fl"><b>Unfold</b></i></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#e9e1d2;color:#2a2420;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#2a2420;background:linear-gradient(90deg,#f6f0e4 50%,#ece4d4 50%);border-radius:4px;padding:20px 44px;box-shadow:0 10px 24px #3a2a1a22,0 2px 4px #3a2a1a22;perspective:600px;font-family:Georgia,serif;font-weight:400;letter-spacing:.06em}.fx .a{position:relative}.fl{position:absolute;top:0;bottom:0;left:50%;right:0;transform-origin:0 50%;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.6,0,.2,1)}.fl::before,.fl::after{content:'';position:absolute;inset:0;border-radius:0 4px 4px 0;backface-visibility:hidden}.fl::before{background:linear-gradient(90deg,#e2d8c4,#f4ede0)}.fl::after{background:linear-gradient(270deg,#d9603f,#c24f33);transform:rotateY(180deg);border-radius:4px 0 0 4px}.fl b{position:absolute;inset:0;display:grid;place-items:center;transform:rotateY(180deg);backface-visibility:hidden;color:#fff4ea;font-weight:400;z-index:1}.fx:hover .fl,.fx.demo .fl{transform:rotateY(-180deg)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
