# Clay Press Button (Buttons & Hover)

> A soft, puffy claymorphism button in apricot clay that squishes like modelling dough on hover and presses into a deep, rounded dent when clicked.

Source: https://promptium-jet.vercel.app/fx/clay-press-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#clay-press-button · Library: https://promptium-jet.vercel.app

Tags: button, css, clay, soft, playful

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colours`: hex values in the CSS
- `:hover,.demo`: hover state; the .demo class only drives the preview
- `transition / animation`: timing and easing
- `inset shadows`: the moulded highlight and shade
- `scale(1.06,.92)`: the squish on hover
- `:active`: pressed dent

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600&display=swap" rel="stylesheet">

<button class="fx">Make something</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fbe4d2;color:#7a3a1e;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:600 19px/1 'Fredoka',sans-serif;color:#7a3a1e;background:#f6b48a;padding:22px 42px;border-radius:32px;box-shadow:inset 6px 6px 12px #ffd9c0,inset -8px -10px 16px #d9805a,0 14px 24px #c46a4450,0 4px 8px #c46a4430;transition:transform .35s cubic-bezier(.3,1.6,.5,1),box-shadow .3s}.fx:hover,.fx.demo{animation:sq .6s cubic-bezier(.3,1.4,.5,1)}.fx:active{transform:scale(.96);box-shadow:inset 10px 12px 18px #c9704a,inset -6px -6px 12px #ffd2b6,0 4px 8px #c46a4430}@keyframes sq{30%{transform:scale(1.06,.92)}55%{transform:scale(.97,1.04)}75%{transform:scale(1.02,.98)}100%{transform:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
