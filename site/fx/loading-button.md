# Loading State (Buttons & Hover)

> Click to watch the button morph into a spinner, then into a success check.

Source: https://promptium-jet.vercel.app/fx/loading-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#loading-button · Library: https://promptium-jet.vercel.app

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

- `colors`: edit the hex values in the CSS
- `:hover,.demo`: the hover state; remove the demo script in production
- `transition`: timing and easing

## Code

```html
<button class="fx" id="b"><span>Submit</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#fff;background:#0a84ff;width:160px;height:52px;padding:0;transition:width .35s,background .3s}.fx.load{width:52px}.fx.load span{opacity:0}.fx.load::after{content:'';position:absolute;inset:14px;border-radius:50%;border:3px solid #fff5;border-top-color:#fff;animation:sp .7s linear infinite}.fx.ok{background:#30d158;width:52px}.fx.ok span{opacity:0}.fx.ok::after{content:'\2713';position:absolute;inset:0;display:grid;place-items:center;font-size:22px;animation:none;border:0}.fx span{transition:opacity .2s}@keyframes sp{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.getElementById('b');function go(){b.className='fx load';setTimeout(()=>b.className='fx ok',1300);setTimeout(()=>b.className='fx',2600)}b.onclick=go;const it=setInterval(go,3400);go();addEventListener('pointerdown',()=>clearInterval(it),{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
