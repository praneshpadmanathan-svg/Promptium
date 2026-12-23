# Hairline Trace Outline (Buttons & Hover)

> A ghost pill button whose single gold hairline draws itself all the way around the rounded outline on hover while the label opens up.

Source: https://promptium-jet.vercel.app/fx/hairline-trace-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hairline-trace-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, svg, outline

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rx`: corner radius of the traced outline, half the button height
- `stroke-dashoffset transition`: 1.1s draw time
- `#c9a96e`: hairline color

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400&display=swap" rel="stylesheet">
<button class="fx"><svg aria-hidden="true"><rect pathLength="100"/></svg><span>View the collection</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:400 14px/1 'Jost',sans-serif;letter-spacing:.28em;text-transform:uppercase;padding:22px 44px 22px 48px;color:#efe6d6;background:transparent;border-radius:999px}
.fx::before{content:'';position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px #ffffff1f}
.fx svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.fx rect{x:.5px;y:.5px;width:calc(100% - 1px);height:calc(100% - 1px);rx:29px;fill:none;stroke:#c9a96e;stroke-width:1;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset 1.1s cubic-bezier(.65,0,.35,1)}
.fx span{position:relative;display:inline-block;transition:letter-spacing .8s cubic-bezier(.2,.8,.2,1),color .6s}
.fx:hover rect,.fx.demo rect{stroke-dashoffset:0}
.fx:hover span,.fx.demo span{letter-spacing:.34em;color:#e6cf9e}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
