# Floating Label Field (Buttons & Hover)

> A text field whose placeholder label glides up and shrinks into a caption when the field is focused or filled.

Source: https://promptium-jet.vercel.app/fx/float-label-input.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#float-label-input · Library: https://promptium-jet.vercel.app

Tags: css, form, input, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--accent (#0071e3)`: focus ring and label color
- `scale(.75)`: size of the floated label
- `transition`: glide timing

## Code

```html
<label class="fl"><input placeholder=" " autocomplete="off"><span>Email address</span></label>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fl{position:relative;display:block;width:min(80vw,340px);border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1px #d2d2d7;transition:box-shadow .3s cubic-bezier(.2,.8,.2,1)}
.fl input{all:unset;box-sizing:border-box;width:100%;padding:26px 16px 10px;font-size:17px;color:#1d1d1f;caret-color:#0071e3}
.fl span{position:absolute;left:16px;top:18px;font-size:17px;color:#86868b;transform-origin:0 0;transition:transform .35s cubic-bezier(.2,.8,.2,1),color .3s;pointer-events:none}
.fl:focus-within,.fl.demo{box-shadow:inset 0 0 0 2px #0071e3,0 0 0 4px #0071e324}
.fl:focus-within span,.fl.demo span,.fl input:not(:placeholder-shown)+span{transform:translateY(-10px) scale(.75)}
.fl:focus-within span,.fl.demo span{color:#0071e3}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
(()=>{const els=document.querySelectorAll('.fl');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1600);addEventListener('pointerdown',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
