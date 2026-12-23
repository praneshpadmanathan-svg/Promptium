# Icon Hover Row (Buttons & Hover)

> A row of round icons that fill with color and rise on hover.

Source: https://promptium-jet.vercel.app/fx/social-icons.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#social-icons · Library: https://promptium-jet.vercel.app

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
<div class="si"><a class="fx" style="--c:#0a84ff">&#9993;</a><a class="fx" style="--c:#ff375f">&#9829;</a><a class="fx" style="--c:#30d158">&#9742;</a><a class="fx" style="--c:#ff9f0a">&#9733;</a><a class="fx" style="--c:#bf5af2">&#9835;</a></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.si{display:flex;gap:14px}.si .fx{width:52px;height:52px;padding:0;display:grid;place-items:center;font-size:15px;color:#f5f5f7;background:#2c2c2e;transition:transform .3s cubic-bezier(.3,1.4,.5,1),background .3s;cursor:pointer}.si .fx:hover,.si .fx.demo{background:var(--c);transform:translateY(-6px)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const as=[...document.querySelectorAll('.si .fx')];let k=0;const it=setInterval(()=>{as.forEach(a=>a.classList.remove('demo'));as[k=(k+1)%5].classList.add('demo')},500);addEventListener('pointermove',()=>{clearInterval(it);as.forEach(a=>a.classList.remove('demo'))},{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
