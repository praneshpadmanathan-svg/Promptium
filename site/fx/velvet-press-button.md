# Velvet Press (Buttons & Hover)

> A burgundy velvet button with a fine pile texture and gold Cinzel label that lifts and glows on hover and sinks softly when pressed.

Source: https://promptium-jet.vercel.app/fx/velvet-press-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#velvet-press-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, texture, press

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500&display=swap" rel="stylesheet">
<button class="fx">Private salon</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#140a0d;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:500 14px/1 'Cinzel',serif;letter-spacing:.3em;padding:22px 44px 22px 48px;border-radius:6px;color:#e9cf9a;background:radial-gradient(#ffffff0a 1px,transparent 1.2px) 0 0/3px 3px,radial-gradient(120% 140% at 50% 0%,#7a1f33,#4a0f1c 55%,#2a0710);box-shadow:inset 0 1px 0 #ffffff1f,inset 0 -6px 14px #0006,0 14px 30px #0009,0 0 0 1px #00000080;text-shadow:0 1px 0 #0009;overflow:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s,color .4s}
.fx::after{content:'';position:absolute;inset:0;background:linear-gradient(105deg,transparent 30%,#ffffff14 50%,transparent 70%) 150% 0/250% 100% no-repeat;transition:background-position 1s cubic-bezier(.2,.8,.2,1)}
.fx:hover,.fx.demo{transform:translateY(-2px);color:#f6e1b3;box-shadow:inset 0 1px 0 #ffffff26,inset 0 -6px 14px #0006,0 20px 44px #7a1f3366,0 0 0 1px #00000080}
.fx:hover::after,.fx.demo::after{background-position:-50% 0}
.fx:active{transform:translateY(1px);box-shadow:inset 0 3px 10px #000a,0 6px 14px #0008,0 0 0 1px #00000080}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
