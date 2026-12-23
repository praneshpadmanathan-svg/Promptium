# Double Rule Frame (Buttons & Hover)

> Two short gold rules above and below a spaced Marcellus label stretch to full width on hover, then the sides draw down to close a fine frame.

Source: https://promptium-jet.vercel.app/fx/double-rule-frame-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#double-rule-frame-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, frame, lines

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Marcellus&display=swap" rel="stylesheet">
<button class="fx"><i class="t"></i><i class="b"></i><i class="l"></i><i class="r"></i><span>Private Salon</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:400 16px/1 'Marcellus',serif;letter-spacing:.32em;text-transform:uppercase;padding:24px 46px 24px 51px;color:#efe6d6;background:none;border-radius:0}
.fx::before{content:'';position:absolute;inset:6px;background:#c9a96e12;opacity:0;transition:opacity .6s}
.fx i{position:absolute;background:#c9a96e;transition:transform .55s cubic-bezier(.76,0,.24,1)}
.fx .t,.fx .b{left:0;right:0;height:1px;transform:scaleX(.36);transition-delay:.3s}
.fx .t{top:0}.fx .b{bottom:0}
.fx .l,.fx .r{top:0;bottom:0;width:1px;transform:scaleY(0)}
.fx .l{left:0}.fx .r{right:0}
.fx span{position:relative;transition:color .5s}
.fx:hover .t,.fx.demo .t,.fx:hover .b,.fx.demo .b{transform:none;transition-delay:0s}
.fx:hover .l,.fx.demo .l,.fx:hover .r,.fx.demo .r{transform:none;transition-delay:.35s}
.fx:hover::before,.fx.demo::before{opacity:1}
.fx:hover span,.fx.demo span{color:#e6cf9e}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
