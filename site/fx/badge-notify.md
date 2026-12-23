# Notification Bell (Buttons & Hover)

> A bell icon that rings and pops a badge count.

Source: https://promptium-jet.vercel.app/fx/badge-notify.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#badge-notify · Library: https://promptium-jet.vercel.app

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
<button class="fx bl" id="b">&#128276;<i>3</i></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.bl{width:64px;height:64px;padding:0;border-radius:50%;background:#1c1c1e;font-size:26px}.bl.r{animation:ring .8s}.bl i{position:absolute;top:8px;right:8px;min-width:20px;height:20px;border-radius:10px;background:#ff3b30;font:700 12px/20px -apple-system,system-ui;font-style:normal;color:#fff;transform:scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1)}.bl.r i,.bl.s i{transform:scale(1)}@keyframes ring{10%,30%,50%{transform:rotate(14deg)}20%,40%,60%{transform:rotate(-14deg)}70%{transform:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.getElementById('b');function go(){b.className='fx bl';void b.offsetWidth;b.className='fx bl r';setTimeout(()=>b.className='fx bl s',800)}b.onclick=go;go();const it=setInterval(go,2200);addEventListener('pointerdown',()=>clearInterval(it),{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
