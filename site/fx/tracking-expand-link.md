# Tracking Expand (Buttons & Hover)

> A tracked uppercase link whose letters drift apart into a wide, airy spacing on hover while a gold hairline grows out from its center.

Source: https://promptium-jet.vercel.app/fx/tracking-expand-link.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tracking-expand-link · Library: https://promptium-jet.vercel.app

Tags: css, hover, link, tracking, minimal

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300&display=swap" rel="stylesheet">
<a class="fx" href="#">Haute Joaillerie</a>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{padding:14px 0 14px .12em;border-radius:0;color:#efe6d6;text-decoration:none;font:300 18px/1 'Jost',sans-serif;letter-spacing:.12em;text-transform:uppercase;transition:letter-spacing 1s cubic-bezier(.16,1,.3,1),padding 1s cubic-bezier(.16,1,.3,1),color .6s}
.fx::after{content:'';position:absolute;left:50%;bottom:0;width:24px;height:1px;background:#c9a96e;transform:translateX(-50%);transition:width 1s cubic-bezier(.16,1,.3,1)}
.fx:hover,.fx.demo{letter-spacing:.42em;padding-left:.42em;color:#e6cf9e}
.fx:hover::after,.fx.demo::after{width:100%}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
