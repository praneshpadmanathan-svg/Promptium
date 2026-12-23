# Gold Foil Sheen (Buttons & Hover)

> A burnished gold-leaf button in tracked Cinzel capitals; on hover the metal shifts, it lifts slightly and a bright glint slides across.

Source: https://promptium-jet.vercel.app/fx/gold-foil-sheen-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gold-foil-sheen-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, gold, shine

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&display=swap" rel="stylesheet">
<button class="fx">Reserve a fitting</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:600 15px/1 'Cinzel',serif;letter-spacing:.22em;text-transform:uppercase;padding:21px 44px 21px 47px;border-radius:2px;color:#2a1d0a;background:linear-gradient(100deg,#8a6a30,#d9bb7b 25%,#f6e7c1 40%,#c9a35e 55%,#8a6a30 75%,#d9bb7b) 0 0/200% 100%;box-shadow:inset 0 1px 0 #fff7,inset 0 -1px 0 #0004,0 10px 30px #c9a96e2e;overflow:hidden;transition:background-position 1.2s cubic-bezier(.2,.8,.2,1),box-shadow .5s,transform .5s cubic-bezier(.2,.8,.2,1)}
.fx::after{content:'';position:absolute;top:-50%;bottom:-50%;width:30%;left:-45%;background:linear-gradient(90deg,transparent,#fffbe9d9,transparent);transform:skewX(-20deg);transition:left .9s cubic-bezier(.6,0,.2,1)}
.fx:hover,.fx.demo{background-position:100% 0;box-shadow:inset 0 1px 0 #fff9,inset 0 -1px 0 #0004,0 16px 44px #c9a96e5c;transform:translateY(-2px)}
.fx:hover::after,.fx.demo::after{left:125%}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
