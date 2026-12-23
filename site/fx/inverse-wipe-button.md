# Inverse Wipe (Buttons & Hover)

> An ivory panel wipes across an outlined button using a difference blend, so the label inverts exactly at the moving edge.

Source: https://promptium-jet.vercel.app/fx/inverse-wipe-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#inverse-wipe-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, blend-mode, wipe

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#f4efe6`: panel and text color; the blend inverts it
- `transform-origin`: enters from the left, exits to the right
- `transition`: .85s wipe

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400&display=swap" rel="stylesheet">
<button class="fx">The atelier</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0b;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:400 15px/1 'Jost',sans-serif;letter-spacing:.26em;text-transform:uppercase;padding:22px 46px;border-radius:0;color:#f4efe6;background:none;box-shadow:inset 0 0 0 1px #f4efe6;overflow:hidden}
.fx::after{content:'';position:absolute;inset:0;background:#f4efe6;mix-blend-mode:difference;transform:scaleX(0);transform-origin:right;transition:transform .85s cubic-bezier(.76,0,.24,1)}
.fx:hover::after,.fx.demo::after{transform:scaleX(1);transform-origin:left}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
