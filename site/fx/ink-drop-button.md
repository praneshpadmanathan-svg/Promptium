# Ink Drop Button (Buttons & Hover)

> On hover a bead of black ink drips down from the top edge into a pale button and spreads into a gooey pool that floods it, turning the label white.

Source: https://promptium-jet.vercel.app/fx/ink-drop-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-drop-button · Library: https://promptium-jet.vercel.app

Tags: button, svg-filter, gooey, ink, css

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
- `feColorMatrix 18 -8`: how strongly the drop and pool merge
- `dr / sp`: drip then spread timing

## Code

```html
<svg width="0" height="0" style="position:absolute"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 18 -8"/></filter></svg><button class="fx"><i class="ink"><b class="dp"></b><b class="pl"></b></i><span>Read the essay</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#e7e2d6;color:#141414;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{color:#141414;background:#f2efe8;border-radius:14px;padding:20px 40px;box-shadow:inset 0 0 0 1.5px #141414;overflow:hidden;font-family:Georgia,serif;font-weight:400}.fx span{position:relative;transition:color .3s .5s}.ink{position:absolute;inset:-12px;filter:url(#goo)}.ink b{position:absolute;background:#141414;border-radius:50%}.dp{left:50%;top:-10px;width:16px;height:22px;margin-left:-8px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;transform:translateY(-30px)}.pl{left:50%;top:50%;width:30px;height:30px;margin:-15px;transform:scale(0)}.fx:hover .dp,.fx.demo .dp{animation:dr .55s cubic-bezier(.5,0,.8,.4) forwards}.fx:hover .pl,.fx.demo .pl{animation:sp .8s cubic-bezier(.2,.8,.2,1) .42s forwards}.fx:hover span,.fx.demo span{color:#f2efe8}@keyframes dr{0%{transform:translateY(-30px)}60%{transform:translateY(10px) scaleY(1.3)}100%{transform:translateY(44px) scale(.6)}}@keyframes sp{to{transform:scale(9)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
