# Glitch Button (Buttons & Hover)

> A button that briefly glitches with split color channels when hovered.

Source: https://promptium-jet.vercel.app/fx/glitch-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glitch-button · Library: https://promptium-jet.vercel.app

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
<button class="fx" data-t="ACCESS">ACCESS</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#fff;background:#111;border-radius:6px;letter-spacing:.2em;box-shadow:inset 0 0 0 1px #333}.fx::before,.fx::after{content:attr(data-t);position:absolute;inset:0;display:grid;place-items:center;opacity:0;letter-spacing:.2em}.fx::before{color:#0ff}.fx::after{color:#f0f}.fx:hover::before,.fx.demo::before{opacity:.8;animation:gb .3s steps(2) infinite}.fx:hover::after,.fx.demo::after{opacity:.8;animation:gb .3s steps(2) infinite reverse}@keyframes gb{0%{transform:translate(-3px,1px);clip-path:inset(0 0 60% 0)}50%{transform:translate(3px,-1px);clip-path:inset(50% 0 0 0)}100%{transform:translate(-2px,0);clip-path:inset(20% 0 30% 0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
