# Animated Checkbox (Buttons & Hover)

> A checkbox whose tick draws itself when checked.

Source: https://promptium-jet.vercel.app/fx/checkbox-draw.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#checkbox-draw · Library: https://promptium-jet.vercel.app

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
<label class="fx cb"><input type="checkbox" id="c" checked><svg viewBox="0 0 24 24"><rect x="1" y="1" width="22" height="22" rx="6"/><path d="M6 12.5l4 4 8-9" pathLength="1"/></svg><span>Remember me</span></label>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.cb{padding:0;background:none;display:flex;gap:12px;align-items:center;font-weight:500}.cb input{display:none}.cb svg{width:28px;height:28px}.cb rect{fill:none;stroke:#8e8e93;stroke-width:1.6;transition:.3s}.cb path{fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .35s .1s}.cb input:checked+svg rect{fill:#0a84ff;stroke:#0a84ff}.cb input:checked+svg path{stroke-dashoffset:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const c=document.getElementById('c');const it=setInterval(()=>c.checked=!c.checked,1300);addEventListener('pointerdown',()=>clearInterval(it),{once:true});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
