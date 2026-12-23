# Gooey Button (Buttons & Hover)

> Liquid blobs stretch out of the top and bottom edges on hover and snap back with an elastic, gooey join.

Source: https://promptium-jet.vercel.app/fx/gooey-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gooey-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, ui, button

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `stdDeviation / 20 -9`: goo strength in the SVG filter
- `translateY(28px)`: how far the blobs stretch
- `#0a84ff`: button and blob color

## Code

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="6" result="b"/><feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9"/></filter></svg><button class="fx"><span class="g"><i></i><i></i><i></i><i></i></span><b>Download</b></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#fff;background:none;padding:0}.fx b{position:relative;display:block;padding:16px 34px}
.g{position:absolute;inset:-34px -10px;filter:url(#goo);pointer-events:none}
.g::before{content:'';position:absolute;inset:34px 10px;border-radius:999px;background:#0a84ff}
.g i{position:absolute;top:50%;width:22px;height:22px;margin-top:-11px;border-radius:50%;background:#0a84ff;transition:transform .7s cubic-bezier(.3,1.5,.5,1)}
.g i:nth-child(1){left:22%}.g i:nth-child(2){left:42%;transition-delay:.05s}.g i:nth-child(3){left:60%;transition-delay:.1s}.g i:nth-child(4){left:76%;transition-delay:.15s}
.fx:hover .g i:nth-child(odd),.fx.demo .g i:nth-child(odd){transform:translateY(28px) scale(.8)}.fx:hover .g i:nth-child(even),.fx.demo .g i:nth-child(even){transform:translateY(-28px) scale(.8)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
