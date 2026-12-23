# Roman to Italic Swap (Buttons & Hover)

> A tracked uppercase label rolls up and out while the same word rises in as a large gold italic serif, a typographic flourish on hover.

Source: https://promptium-jet.vercel.app/fx/roman-italic-swap-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#roman-italic-swap-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, serif, italic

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
- `:hover,.demo`: the hover state; delete the demo script in production
- `transition`: timing and easing curves

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400&family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">
<button class="fx"><span class="a">Discover</span><span class="b" aria-hidden="true">discover</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:400 14px/1 'Jost',sans-serif;letter-spacing:.3em;text-transform:uppercase;padding:0 44px 0 48px;height:58px;color:#f2ede4;background:transparent;box-shadow:inset 0 0 0 1px #f2ede455;overflow:hidden;border-radius:0;transition:box-shadow .5s}
.fx span{display:block;transition:transform .6s cubic-bezier(.76,0,.24,1),opacity .6s}
.fx .b{position:absolute;left:0;right:0;top:50%;margin-top:-14px;font:italic 500 28px/1 'Cormorant Garamond',serif;letter-spacing:.02em;text-transform:none;color:#d6b98c;transform:translateY(70%);opacity:0}
.fx:hover .a,.fx.demo .a{transform:translateY(-160%);opacity:0}
.fx:hover .b,.fx.demo .b{transform:none;opacity:1}
.fx:hover,.fx.demo{box-shadow:inset 0 0 0 1px #d6b98c}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
