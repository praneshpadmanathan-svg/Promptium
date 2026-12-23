# Stacked Layers (Buttons & Hover)

> On hover the button lifts and two outline layers fan out behind it, like a stack of cards.

Source: https://promptium-jet.vercel.app/fx/stacked-layers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stacked-layers · Library: https://promptium-jet.vercel.app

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

- `#ffd60a`: face and outline color
- `translate(7px,7px)`: spacing between layers
- `transition`: lift timing

## Code

```html
<button class="fx"><i></i><i></i>Get started</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#000;background:none;isolation:isolate;border-radius:14px;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.fx::before,.fx i{content:'';position:absolute;inset:0;border-radius:inherit;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.fx::before{background:#ffd60a;z-index:-1}.fx i{box-shadow:inset 0 0 0 1.5px #ffd60a;z-index:-2}.fx i+i{z-index:-3;opacity:.5}
.fx:hover,.fx.demo{transform:translate(-5px,-5px)}.fx:hover i,.fx.demo i{transform:translate(7px,7px)}.fx:hover i+i,.fx.demo i+i{transform:translate(14px,14px)}
.fx:active{transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
