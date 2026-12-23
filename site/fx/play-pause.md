# Play Pause (Buttons & Hover)

> A circular play button that morphs smoothly into pause.

Source: https://promptium-jet.vercel.app/fx/play-pause.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#play-pause · Library: https://promptium-jet.vercel.app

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
<button class="fx pp" id="b"><i></i><i></i></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.pp{width:72px;height:72px;padding:0;border-radius:50%;background:#fff}.pp i{position:absolute;top:24px;width:10px;height:24px;background:#000;transition:clip-path .35s,transform .35s}.pp i:nth-child(1){left:27px;clip-path:polygon(0 0,100% 25%,100% 75%,0 100%)}.pp i:nth-child(2){left:36px;clip-path:polygon(0 25%,100% 50%,100% 50%,0 75%)}.pp.on i:nth-child(1){clip-path:polygon(0 0,70% 0,70% 100%,0 100%)}.pp.on i:nth-child(2){clip-path:polygon(30% 0,100% 0,100% 100%,30% 100%)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.getElementById('b');b.onclick=()=>b.classList.toggle('on');const it=setInterval(()=>b.classList.toggle('on'),1300);addEventListener('pointerdown',()=>clearInterval(it),{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
