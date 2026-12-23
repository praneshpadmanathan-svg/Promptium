# Shockwave Press (Buttons & Hover)

> Each click squashes the button and sends two soft rings rippling outward from its edges.

Source: https://promptium-jet.vercel.app/fx/shockwave-press.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#shockwave-press · Library: https://promptium-jet.vercel.app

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

- `scale(.9,.86)`: squash depth
- `26px`: ring travel distance
- `#ff375f`: button and ring color

## Code

```html
<button class="fx">Tap</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#fff;background:#ff375f;padding:18px 44px}.fx.hit{animation:sq .55s cubic-bezier(.3,1.6,.5,1)}
.fx::before,.fx::after{content:'';position:absolute;inset:0;border-radius:inherit;pointer-events:none}
.fx.hit::before{animation:wv .8s cubic-bezier(.2,.8,.2,1)}.fx.hit::after{animation:wv .8s .12s cubic-bezier(.2,.8,.2,1) both}
@keyframes sq{0%{transform:none}20%{transform:scale(.9,.86)}}@keyframes wv{0%{box-shadow:0 0 0 0 #ff375fcc}100%{box-shadow:0 0 0 26px #ff375f00}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.querySelector('.fx');function hit(){b.classList.remove('hit');void b.offsetWidth;b.classList.add('hit')}b.addEventListener('pointerdown',hit);
const it=setInterval(hit,1500);addEventListener('pointermove',()=>clearInterval(it),{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
