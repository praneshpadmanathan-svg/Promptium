# Letterpress Button (Buttons & Hover)

> An ivory paper button with debossed lettering that lifts gently on hover, the ink warming to gold, and sinks into the sheet when pressed.

Source: https://promptium-jet.vercel.app/fx/letterpress-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#letterpress-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, paper

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text-shadow pair`: the deboss illusion
- `::after`: the fine gold border
- `:active`: the pressed state

## Code

```html
<button class="fx">Request an appointment</button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:repeating-linear-gradient(0deg,#0000 0 2px,#00000006 2px 3px),#ece5d8;color:#1b1814;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:500 13px/1 system-ui,sans-serif;letter-spacing:.3em;text-transform:uppercase;padding:22px 48px;border-radius:3px;color:#b5a991;background:linear-gradient(#f7f2e8,#ece4d4);text-shadow:0 1px 0 #fff,0 -1px 0 #0000002e;box-shadow:inset 0 1px 0 #fff,0 1px 2px #0002,0 10px 24px -12px #5a4a2a55;transition:color .5s,box-shadow .4s,transform .4s cubic-bezier(.2,.8,.2,1)}.fx::after{content:'';position:absolute;inset:6px;border:1px solid #c9a96e40;border-radius:2px;pointer-events:none}.fx:hover,.fx.demo{color:#a07d3e;transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff,0 2px 4px #0002,0 22px 34px -14px #5a4a2a66}.fx:active{transform:translateY(1px);box-shadow:inset 0 2px 5px #0002,inset 0 -1px 0 #fff}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
