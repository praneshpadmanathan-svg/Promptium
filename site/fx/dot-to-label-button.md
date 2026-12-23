# Dot to Label (Buttons & Hover)

> A small pulsing gold dot that unfurls into a full pill on hover, its label typing in letter by letter from left to right.

Source: https://promptium-jet.vercel.app/fx/dot-to-label-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dot-to-label-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, expand, letters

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
<button class="fx" aria-label="Discover the collection"><i></i><span aria-hidden="true"><b style="--i:0">D</b><b style="--i:1">i</b><b style="--i:2">s</b><b style="--i:3">c</b><b style="--i:4">o</b><b style="--i:5">v</b><b style="--i:6">e</b><b style="--i:7">r</b><b style="--i:8">&nbsp;</b><b style="--i:9">t</b><b style="--i:10">h</b><b style="--i:11">e</b><b style="--i:12">&nbsp;</b><b style="--i:13">c</b><b style="--i:14">o</b><b style="--i:15">l</b><b style="--i:16">l</b><b style="--i:17">e</b><b style="--i:18">c</b><b style="--i:19">t</b><b style="--i:20">i</b><b style="--i:21">o</b><b style="--i:22">n</b></span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{display:inline-flex;align-items:center;height:18px;max-width:18px;padding:0;border-radius:999px;background:#c9a96e;color:#141210;font:400 13px/1 'Jost',sans-serif;letter-spacing:.18em;text-transform:uppercase;overflow:hidden;animation:pu 2.6s infinite;transition:max-width .85s cubic-bezier(.76,0,.24,1),height .6s cubic-bezier(.76,0,.24,1),padding .6s cubic-bezier(.76,0,.24,1)}
.fx i{flex:none;width:6px;height:6px;margin:0 6px;border-radius:50%;background:#141210;transition:margin .6s}
.fx span{display:flex;white-space:nowrap}
.fx span b{font-weight:400;opacity:0;transform:translateY(8px);transition:opacity .3s,transform .5s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--i)*12ms)}
.fx:hover,.fx.demo{max-width:360px;height:52px;padding:0 28px 0 14px;animation:none}
.fx:hover i,.fx.demo i{margin-right:16px}
.fx:hover b,.fx.demo b{opacity:1;transform:none;transition-delay:calc(.28s + var(--i)*18ms)}
@keyframes pu{0%{box-shadow:0 0 0 0 #c9a96e80}70%,100%{box-shadow:0 0 0 14px #c9a96e00}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
