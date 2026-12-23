# Corner Brackets (Buttons & Hover)

> Four corner brackets float outside the label and close in on hover until they join into a frame.

Source: https://promptium-jet.vercel.app/fx/corner-brackets.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#corner-brackets · Library: https://promptium-jet.vercel.app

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

- `12px`: resting bracket size
- `translate(10px)`: resting distance from the label
- `1.5px`: line weight

## Code

```html
<button class="fx">View project<i></i><i></i><i></i><i></i></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#f5f5f7;background:none;border-radius:0;padding:18px 32px;letter-spacing:.02em;transition:letter-spacing .5s cubic-bezier(.2,.8,.2,1)}
.fx i{position:absolute;box-sizing:border-box;width:12px;height:12px;border:0 solid #f5f5f7;transition:transform .5s cubic-bezier(.2,.8,.2,1),width .5s cubic-bezier(.2,.8,.2,1),height .5s cubic-bezier(.2,.8,.2,1)}
.fx i:nth-child(1){top:0;left:0;border-width:1.5px 0 0 1.5px;transform:translate(-10px,-10px)}.fx i:nth-child(2){top:0;right:0;border-width:1.5px 1.5px 0 0;transform:translate(10px,-10px)}
.fx i:nth-child(3){bottom:0;left:0;border-width:0 0 1.5px 1.5px;transform:translate(-10px,10px)}.fx i:nth-child(4){bottom:0;right:0;border-width:0 1.5px 1.5px 0;transform:translate(10px,10px)}
.fx:hover i,.fx.demo i{transform:none;width:51%;height:51%}.fx:hover,.fx.demo{letter-spacing:.1em}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
