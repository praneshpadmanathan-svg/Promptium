# Shutter Fill (Buttons & Hover)

> A navy outline button whose fill closes in from top and bottom like two shutters meeting in the middle, turning the label ivory.

Source: https://promptium-jet.vercel.app/fx/shutter-fill-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#shutter-fill-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, fill, minimal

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
<button class="fx"><span>Request a quote</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4efe6;color:#0f1a2e;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:400 14px/1 'Jost',sans-serif;letter-spacing:.24em;text-transform:uppercase;padding:22px 44px;border-radius:0;color:#0f1a2e;background:none;box-shadow:inset 0 0 0 1px #0f1a2e;overflow:hidden}
.fx::before,.fx::after{content:'';position:absolute;left:0;right:0;height:51%;background:#0f1a2e;transform:scaleY(0);transition:transform .55s cubic-bezier(.76,0,.24,1)}
.fx::before{top:0;transform-origin:top}
.fx::after{bottom:0;transform-origin:bottom}
.fx span{position:relative;z-index:1;transition:color .4s .1s}
.fx:hover::before,.fx.demo::before{transform:none}
.fx:hover::after,.fx.demo::after{transform:none;transition-delay:.06s}
.fx:hover span,.fx.demo span{color:#f4efe6}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
