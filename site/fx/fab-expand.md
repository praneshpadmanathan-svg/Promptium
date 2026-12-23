# Floating Action Menu (Buttons & Hover)

> A round plus button that fans out three action buttons.

Source: https://promptium-jet.vercel.app/fx/fab-expand.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#fab-expand · Library: https://promptium-jet.vercel.app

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
<div class="fx fab"><button class="m">+</button><button class="s" style="--i:1">&#9998;</button><button class="s" style="--i:2">&#9729;</button><button class="s" style="--i:3">&#9733;</button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fab{padding:0;background:none;width:60px;height:60px}.fab button{position:absolute;inset:0;border:0;border-radius:50%;color:#fff;font-size:22px;cursor:pointer}.fab .m{z-index:2;background:#ff375f;font-size:30px;transition:transform .35s}.fab .s{background:#3a3a3c;transform:scale(.4);opacity:0;transition:transform .4s cubic-bezier(.3,1.4,.5,1),opacity .3s;transition-delay:calc(var(--i)*40ms)}.fab:hover .m,.fab.demo .m{transform:rotate(135deg)}.fab:hover .s,.fab.demo .s{opacity:1;transform:translateY(calc(var(--i)*-70px))}body{align-content:end;padding-bottom:10vh}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
