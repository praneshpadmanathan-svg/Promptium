# Circle Arrow Glide (Buttons & Hover)

> A gold circle with an arrow sits beside the label; on hover the circle stretches into a full pill behind the text and the arrow passes straight through.

Source: https://promptium-jet.vercel.app/fx/circle-arrow-glide.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#circle-arrow-glide · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, arrow, pill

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400&display=swap" rel="stylesheet">
<a class="fx" href="#"><i class="c"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></i><span>Enter the boutique</span></a>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{display:inline-flex;align-items:center;gap:18px;padding:0 32px 0 0;height:56px;border-radius:999px;color:#efe6d6;text-decoration:none;font:400 14px/1 'Jost',sans-serif;letter-spacing:.18em;text-transform:uppercase;isolation:isolate}
.fx::before{content:'';position:absolute;left:0;top:0;height:56px;width:56px;border-radius:999px;background:#c9a96e;z-index:-1;transition:width .75s cubic-bezier(.76,0,.24,1)}
.fx .c{width:56px;height:56px;display:grid;place-items:center;overflow:hidden;flex:none}
.fx svg{width:22px;height:22px;fill:none;stroke:#141210;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.fx span{transition:color .5s .1s}
.fx:hover::before,.fx.demo::before{width:100%}
.fx:hover span,.fx.demo span{color:#141210}
.fx:hover svg,.fx.demo svg{animation:ar .75s cubic-bezier(.76,0,.24,1)}
@keyframes ar{45%{transform:translateX(32px)}46%{transform:translateX(-32px)}100%{transform:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
