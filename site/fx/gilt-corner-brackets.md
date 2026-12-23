# Gilt Corner Brackets (Buttons & Hover)

> Four grey corner brackets float outside a serif label and spring inward on hover, turning gold to frame the button like a jewel setting.

Source: https://promptium-jet.vercel.app/fx/gilt-corner-brackets.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gilt-corner-brackets · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, frame, corners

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500&display=swap" rel="stylesheet">
<button class="fx"><i></i><i></i><i></i><i></i><span>Request a viewing</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.fx{font:500 21px/1 'Cormorant Garamond',serif;letter-spacing:.06em;padding:20px 40px;color:#efe6d6;background:none;border-radius:0}
.fx i{position:absolute;width:14px;height:14px;border:0 solid #8d8576;transition:transform .6s cubic-bezier(.34,1.56,.64,1),border-color .4s}
.fx i:nth-child(1){left:0;top:0;border-width:1px 0 0 1px;transform:translate(-12px,-12px)}
.fx i:nth-child(2){right:0;top:0;border-width:1px 1px 0 0;transform:translate(12px,-12px)}
.fx i:nth-child(3){left:0;bottom:0;border-width:0 0 1px 1px;transform:translate(-12px,12px)}
.fx i:nth-child(4){right:0;bottom:0;border-width:0 1px 1px 0;transform:translate(12px,12px)}
.fx span{transition:color .5s}
.fx:hover i,.fx.demo i{transform:none;border-color:#c9a96e}
.fx:hover span,.fx.demo span{color:#e6cf9e}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
