# Vine Underline Links (Buttons & Hover)

> Navigation links for a garden studio where hovering grows a wavy green vine beneath the word, its leaves popping open one by one along the stem.

Source: https://promptium-jet.vercel.app/fx/vine-underline-links.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#vine-underline-links · Library: https://promptium-jet.vercel.app

Tags: links, svg, underline, botanical, nav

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
- `vine path`: shape of the underline
- `--x / --r / --dl`: position, angle and timing of each leaf

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@1,500&display=swap" rel="stylesheet">

<nav><a class="fx" href="#">Gardens<svg class="vn" viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 20 4, 30 18, 48 10 S 80 4, 96 12 S 112 14, 118 8"/></svg><b class="lf" style="--x:18%;--r:-50deg;--dl:0.15s"></b><b class="lf" style="--x:42%;--r:40deg;--dl:0.25s"></b><b class="lf" style="--x:66%;--r:-45deg;--dl:0.35s"></b><b class="lf" style="--x:88%;--r:35deg;--dl:0.45s"></b></a><a class="fx" href="#">Journal<svg class="vn" viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 20 4, 30 18, 48 10 S 80 4, 96 12 S 112 14, 118 8"/></svg><b class="lf" style="--x:18%;--r:-50deg;--dl:0.15s"></b><b class="lf" style="--x:42%;--r:40deg;--dl:0.25s"></b><b class="lf" style="--x:66%;--r:-45deg;--dl:0.35s"></b><b class="lf" style="--x:88%;--r:35deg;--dl:0.45s"></b></a><a class="fx" href="#">Visit<svg class="vn" viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 20 4, 30 18, 48 10 S 80 4, 96 12 S 112 14, 118 8"/></svg><b class="lf" style="--x:18%;--r:-50deg;--dl:0.15s"></b><b class="lf" style="--x:42%;--r:40deg;--dl:0.25s"></b><b class="lf" style="--x:66%;--r:-45deg;--dl:0.35s"></b><b class="lf" style="--x:88%;--r:35deg;--dl:0.45s"></b></a></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3efe2;color:#2f4a2a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}nav{display:flex;gap:44px}.fx{font:500 italic 28px/1 'Alegreya',serif;color:#2f4a2a;padding:6px 2px;border-radius:0;text-decoration:none}.vn{position:absolute;left:0;right:0;bottom:-10px;width:100%;height:14px;overflow:visible}.vn path{fill:none;stroke:#4f7a3a;stroke-width:2;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1;vector-effect:non-scaling-stroke;transition:stroke-dashoffset .6s cubic-bezier(.4,0,.2,1)}.lf{position:absolute;left:var(--x);bottom:-6px;width:10px;height:7px;border-radius:0 100% 0 100%;background:#6b9a4a;transform-origin:0 100%;transform:rotate(var(--r)) scale(0);transition:transform .35s cubic-bezier(.3,1.6,.5,1) 0s}.fx:hover .vn path,.fx.demo .vn path{stroke-dashoffset:0}.fx:hover .lf,.fx.demo .lf{transform:rotate(var(--r)) scale(1);transition-delay:var(--dl)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
