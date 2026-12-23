# Molten Gold Fill (Buttons & Hover)

> On hover, viscous molten gold wells up inside an outlined pill as gooey blobs that merge into a full fill, turning the label dark.

Source: https://promptium-jet.vercel.app/fx/molten-gold-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#molten-gold-button · Library: https://promptium-jet.vercel.app

Tags: css, svg-filter, hover, gooey

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `stdDeviation / 22 -10`: goo blur and threshold
- `blob delays`: stagger of the rising blobs
- `scale(1.7)`: how full the fill gets

## Code

```html
<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="6"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 22 -10"/></filter></svg><button class="fx"><span class="lq"><i></i><i></i><i></i><i></i><i></i></span><b>Reserve</b></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{background:transparent;color:#e2c58f;box-shadow:inset 0 0 0 1px #c9a96e;overflow:hidden;padding:20px 58px;font:500 13px/1 system-ui,sans-serif;letter-spacing:.3em;text-transform:uppercase}.fx b{position:relative;z-index:1;font-weight:inherit;transition:color .5s .15s}.lq{position:absolute;inset:-14px;filter:url(#goo)}.lq i{position:absolute;bottom:-70%;width:40%;aspect-ratio:1;border-radius:50%;background:linear-gradient(#f1d79c,#c19a52);transition:transform 1s cubic-bezier(.3,.7,.2,1)}.lq i:nth-child(1){left:-6%;transition-delay:.05s}.lq i:nth-child(2){left:16%;transition-delay:.18s}.lq i:nth-child(3){left:38%}.lq i:nth-child(4){left:60%;transition-delay:.12s}.lq i:nth-child(5){left:80%;transition-delay:.24s}.fx:hover .lq i,.fx.demo .lq i{transform:translateY(-150%) scale(1.7)}.fx:hover b,.fx.demo b{color:#1a1307}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
