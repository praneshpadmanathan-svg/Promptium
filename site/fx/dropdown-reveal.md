# Dropdown Menu (Buttons & Hover)

> A menu that unfolds with staggered items under a button.

Source: https://promptium-jet.vercel.app/fx/dropdown-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dropdown-reveal · Library: https://promptium-jet.vercel.app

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
<div class="fx dd"><button>Options &#9662;</button><ul><li>Edit</li><li>Duplicate</li><li>Share</li><li>Delete</li></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.dd{padding:0;background:none}.dd button{border:0;font:inherit;padding:14px 22px;border-radius:12px;background:#2c2c2e;color:#fff;cursor:pointer}.dd ul{position:absolute;top:calc(100% + 8px);left:0;margin:0;padding:6px;list-style:none;min-width:170px;border-radius:14px;background:#2c2c2e;box-shadow:0 20px 40px #0008;transform-origin:top;transform:scaleY(.8);opacity:0;pointer-events:none;transition:.25s}.dd li{padding:10px 12px;border-radius:9px;opacity:0;transform:translateY(-6px);transition:.25s}.dd li:hover{background:#3a3a3c}.dd li:last-child{color:#ff453a}.dd:hover ul,.dd.demo ul{transform:none;opacity:1;pointer-events:auto}.dd:hover li,.dd.demo li{opacity:1;transform:none}.dd li:nth-child(2){transition-delay:.04s}.dd li:nth-child(3){transition-delay:.08s}.dd li:nth-child(4){transition-delay:.12s}body{align-content:start;padding-top:12vh}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
