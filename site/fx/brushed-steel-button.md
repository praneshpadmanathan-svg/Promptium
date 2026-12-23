# Brushed Steel Plate (Buttons & Hover)

> A brushed steel plate button with an engraved Cinzel label; on hover a cool band of light glides across the grain and the plate rises.

Source: https://promptium-jet.vercel.app/fx/brushed-steel-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#brushed-steel-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, metal, shine

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: edit the hex values in the CSS
- `:hover,.demo`: the hover state; delete the demo script in production
- `transition`: timing and easing curves

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&display=swap" rel="stylesheet">
<button class="fx">Configure</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#15171a;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:600 14px/1 'Cinzel',serif;letter-spacing:.34em;padding:22px 44px 22px 49px;border-radius:4px;color:#7d838a;background:repeating-linear-gradient(90deg,#ffffff08 0 1px,#0000000a 1px 3px),linear-gradient(180deg,#dde1e5,#a4aab1 50%,#c7ccd1);box-shadow:inset 0 1px 0 #fff,inset 0 -1px 0 #0004,0 1px 0 #000,0 14px 30px #000a;text-shadow:0 1px 0 #ffffffb8,0 -1px 0 #0006;overflow:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s}
.fx::after{content:'';position:absolute;top:0;bottom:0;width:60%;left:-70%;background:linear-gradient(90deg,transparent,#ffffff8c,transparent);transition:left 1s cubic-bezier(.6,0,.2,1)}
.fx:hover,.fx.demo{transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff,inset 0 -1px 0 #0004,0 1px 0 #000,0 20px 40px #000c}
.fx:hover::after,.fx.demo::after{left:110%}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
