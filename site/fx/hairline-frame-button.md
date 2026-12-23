# Hairline Frame Draw (Buttons & Hover)

> A quiet text button whose gold hairline frame draws itself around it on hover, top and right from one corner, bottom and left from the other.

Source: https://promptium-jet.vercel.app/fx/hairline-frame-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hairline-frame-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, outline

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.25s steps`: duration of each side of the frame
- `#c9a96e`: hairline color
- `inset box-shadow`: the faint resting frame

## Code

```html
<button class="fx">Book an appointment</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{background:none;color:#e9e2d3;border-radius:0;padding:21px 46px;font:500 12px/1 system-ui,sans-serif;letter-spacing:.32em;text-transform:uppercase;box-shadow:inset 0 0 0 1px #ffffff1c;transition:color .5s}.fx::before,.fx::after{content:'';position:absolute;width:0;height:0;box-sizing:border-box;border:1px solid #0000}.fx::before{top:0;left:0}.fx::after{bottom:0;right:0}.fx::before,.fx::after{transition:border-color 0s .5s,width .25s .25s,height .25s}.fx:hover,.fx.demo{color:#e2c58f}.fx:hover::before,.fx.demo::before{width:100%;height:100%;border-top-color:#c9a96e;border-right-color:#c9a96e;transition:width .25s,height .25s .25s}.fx:hover::after,.fx.demo::after{width:100%;height:100%;border-bottom-color:#c9a96e;border-left-color:#c9a96e;transition:border-color 0s .5s,width .25s .5s,height .25s .75s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
