# Hold to Confirm (Buttons & Hover)

> A destructive button that fills with red while held and only confirms once the fill completes.

Source: https://promptium-jet.vercel.app/fx/hold-to-confirm.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hold-to-confirm · Library: https://promptium-jet.vercel.app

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

- `1.2s`: hold duration; keep the JS timeout equal
- `#ff453a`: fill color
- `.ok`: the confirmed state

## Code

```html
<button class="fx"><span>Hold to delete</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#fff;background:#2c2c2e;overflow:hidden;isolation:isolate;transition:transform .2s cubic-bezier(.2,.8,.2,1),background .3s;user-select:none;-webkit-user-select:none}
.fx::before{content:'';position:absolute;inset:0;background:#ff453a;transform:scaleX(0);transform-origin:left;transition:transform .4s cubic-bezier(.2,.8,.2,1);z-index:-1}
.fx:active,.fx.demo{transform:scale(.97)}.fx:active::before,.fx.demo::before{transform:scaleX(1);transition:transform 1.2s linear}
.fx.ok{background:#30d158}.fx.ok::before{opacity:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.querySelector('.fx'),s=b.querySelector('span');let tm;b.addEventListener('pointerdown',()=>{tm=setTimeout(()=>{b.classList.add('ok');s.textContent='Deleted';setTimeout(()=>{b.classList.remove('ok');s.textContent='Hold to delete'},1500)},1200)});
['pointerup','pointerleave'].forEach(ev=>b.addEventListener(ev,()=>clearTimeout(tm)));</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
