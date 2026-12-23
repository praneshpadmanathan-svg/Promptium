# Pebble Ripple Button (Buttons & Hover)

> A smooth river-stone button resting on still water; hovering makes it dip slightly and sends three soft rings rippling outward across the surface.

Source: https://promptium-jet.vercel.app/fx/pebble-ripple-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pebble-ripple-button · Library: https://promptium-jet.vercel.app

Tags: button, css, water, ripple, nature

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
- `border-radius`: the organic pebble outline
- `rp 2.4s`: ripple speed
- `scale(2.6)`: how far each ring travels

## Code

```html
<div class="pond"><button class="fx"><i class="rg"></i><i class="rg"></i><i class="rg"></i><span>Dive in</span></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#2f5654;color:#eef2ec;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.pond{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 45%,#5f8f8c,#2f5654 70%)}.fx{color:#eef2ec;background:radial-gradient(circle at 35% 30%,#8e9a8e,#5e6b62 70%);border-radius:58% 42% 52% 48%/56% 52% 48% 44%;padding:22px 46px;box-shadow:inset -6px -8px 14px #0005,inset 5px 5px 10px #fff3,0 10px 14px #0003;transition:transform .5s cubic-bezier(.3,1.4,.5,1);font-weight:500;letter-spacing:.06em}.fx span{position:relative}.rg{position:absolute;inset:-4px;border-radius:inherit;border:2px solid #e6f2ee;opacity:0;pointer-events:none}.fx:hover,.fx.demo{transform:translateY(3px) scale(.98)}.fx:hover .rg,.fx.demo .rg{animation:rp 2.4s cubic-bezier(.2,.6,.3,1) infinite}.fx .rg:nth-child(2){animation-delay:.8s}.fx .rg:nth-child(3){animation-delay:1.6s}@keyframes rp{0%{transform:scale(1);opacity:.7}100%{transform:scale(2.6,2.3);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
