# Crinkled Foil Engraved Button (Buttons & Hover)

> A square-cornered call to action pressed in crinkled gold foil with engraved lettering; on hover the foil shifts and a bright sheen glides across it.

Source: https://promptium-jet.vercel.app/fx/crinkled-foil-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#crinkled-foil-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, gold

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `gradient stops`: the foil tones
- `220% / background-position`: how far the foil shifts on hover
- `::after`: the sheen band and its timing

## Code

```html
<button class="fx">Discover the collection</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:500 13px/1 system-ui,sans-serif;letter-spacing:.28em;text-transform:uppercase;padding:21px 46px;border-radius:2px;color:#2a1e0c;background:linear-gradient(115deg,#8a6a32,#e8cf93 22%,#b38b45 38%,#f6e4b4 52%,#a17b3a 70%,#e2c586 88%,#8a6a32) 0 0/220% 100%;box-shadow:inset 0 1px 0 #fff7,inset 0 -1px 0 #0004,0 10px 30px #c9a96e2a;text-shadow:0 1px 0 #fff6;overflow:hidden;transition:background-position 1.4s cubic-bezier(.2,.8,.2,1),transform .4s,box-shadow .4s}.fx::before{content:'';position:absolute;inset:0;background:repeating-conic-gradient(from 10deg at 30% 40%,#ffffff14 0 3deg,#0000 3deg 9deg);mix-blend-mode:overlay;pointer-events:none}.fx::after{content:'';position:absolute;top:-20%;bottom:-20%;left:-40%;width:28%;background:linear-gradient(100deg,#0000,#fffbea 50%,#0000);transform:skewX(-18deg);opacity:.75;transition:left 1s cubic-bezier(.6,0,.2,1)}.fx:hover,.fx.demo{background-position:100% 0;transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff7,inset 0 -1px 0 #0004,0 18px 40px #c9a96e44}.fx:hover::after,.fx.demo::after{left:120%}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
