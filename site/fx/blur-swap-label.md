# Blur Swap (Buttons & Hover)

> Each letter of the label blurs and floats away in turn while the new label focuses into place from below.

Source: https://promptium-jet.vercel.app/fx/blur-swap-label.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#blur-swap-label · Library: https://promptium-jet.vercel.app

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

- `letters()`: wrap each character in <i style='--i:n'>
- `25ms`: per-letter stagger
- `blur(6px)`: softness of the swap

## Code

```html
<button class="fx"><span class="a"><i style="--i:0">C</i><i style="--i:1">o</i><i style="--i:2">n</i><i style="--i:3">t</i><i style="--i:4">i</i><i style="--i:5">n</i><i style="--i:6">u</i><i style="--i:7">e</i></span><span class="b" aria-hidden="true"><i style="--i:0">L</i><i style="--i:1">e</i><i style="--i:2">t</i><i style="--i:3">'</i><i style="--i:4">s</i><i style="--i:5">&nbsp;</i><i style="--i:6">g</i><i style="--i:7">o</i></span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#fff;background:#5e5ce6;overflow:hidden;min-width:170px}.fx span{display:flex;justify-content:center}.fx .b{position:absolute;inset:0;align-items:center}
.fx i{font-style:normal;display:inline-block;transition:transform .5s cubic-bezier(.2,.8,.2,1),filter .5s,opacity .5s;transition-delay:calc(var(--i)*25ms)}
.fx .b i{opacity:0;filter:blur(6px);transform:translateY(70%)}
.fx:hover .a i,.fx.demo .a i{opacity:0;filter:blur(6px);transform:translateY(-70%)}.fx:hover .b i,.fx.demo .b i{opacity:1;filter:none;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
