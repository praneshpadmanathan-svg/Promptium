# Center Underline Field (Buttons & Hover)

> A minimal field whose underline draws outward from the middle when focused, and its caption darkens.

Source: https://promptium-jet.vercel.app/fx/center-underline-field.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#center-underline-field · Library: https://promptium-jet.vercel.app

Tags: css, form, input, minimal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `::after height`: underline thickness
- `transform-origin`: where the line grows from (default center)
- `transition`: draw timing

## Code

```html
<label class="ul"><span>Full name</span><input placeholder="Type here"></label>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ul{position:relative;display:block;width:min(80vw,320px)}
.ul span{display:block;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#86868b;transition:color .3s}
.ul input{all:unset;box-sizing:border-box;width:100%;padding:10px 0 12px;font-size:22px;color:#1d1d1f;border-bottom:1px solid #d2d2d7}.ul input::placeholder{color:#c7c7cc}
.ul::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2px;background:#1d1d1f;transform:scaleX(0);transition:transform .55s cubic-bezier(.7,0,.2,1)}
.ul:focus-within::after,.ul.demo::after{transform:scaleX(1)}.ul:focus-within span,.ul.demo span{color:#1d1d1f}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
(()=>{const els=document.querySelectorAll('.ul');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1500);addEventListener('pointerdown',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
