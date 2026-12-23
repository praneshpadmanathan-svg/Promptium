# Sprouting Button (Buttons & Hover)

> A moss-green pill that comes alive on hover: small leaves sprout from its top edge one after another and a fresh green fill grows up from the soil line.

Source: https://promptium-jet.vercel.app/fx/sprouting-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sprouting-button · Library: https://promptium-jet.vercel.app

Tags: button, css, botanical, growth, nature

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
- `--x / --r`: position and angle of each leaf
- `--dl`: sprout stagger

## Code

```html
<button class="fx"><b class="lv" style="--x:14%;--r:-40deg;--dl:0s"></b><b class="lv" style="--x:30%;--r:25deg;--dl:0.08s"></b><b class="lv" style="--x:52%;--r:-20deg;--dl:0.16s"></b><b class="lv" style="--x:70%;--r:35deg;--dl:0.24s"></b><b class="lv" style="--x:86%;--r:-30deg;--dl:0.32s"></b><span>Plant a seed</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f1e4;color:#2f4a2a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#2f4a2a;background:#eef3e2;box-shadow:inset 0 0 0 2px #4f7a3a;overflow:visible;isolation:isolate}.fx span{position:relative;z-index:1;transition:color .4s}.fx::before{content:'';position:absolute;inset:0;border-radius:inherit;background:linear-gradient(#6b9a4a,#4f7a3a);clip-path:inset(100% 0 0 0 round 980px);transition:clip-path .55s cubic-bezier(.3,.7,.3,1)}.lv{position:absolute;left:var(--x);top:2px;width:14px;height:9px;border-radius:0 100% 0 100%;background:#6b9a4a;transform-origin:0 100%;transform:rotate(var(--r)) scale(0);transition:transform .45s cubic-bezier(.3,1.6,.5,1);transition-delay:var(--dl)}.lv:nth-child(even){border-radius:100% 0 100% 0;background:#8bb562}.fx:hover::before,.fx.demo::before{clip-path:inset(0 0 0 0 round 980px)}.fx:hover span,.fx.demo span{color:#f4f7ec}.fx:hover .lv,.fx.demo .lv{transform:rotate(var(--r)) translateY(-10px) scale(1)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
