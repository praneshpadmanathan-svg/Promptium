# Card Fan (Buttons & Hover)

> A neat stack of cards that fans out on hover, the top card lifting while the others swing aside.

Source: https://promptium-jet.vercel.app/fx/card-fan.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-fan · Library: https://promptium-jet.vercel.app

Tags: css, card, hover, stack

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rotate(±16deg)`: spread angle
- `transform-origin 50% 120%`: pivot point below the stack
- `gradients`: card colors

## Code

```html
<div class="fan" tabindex="0"><i></i><i></i><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fan{position:relative;width:min(36vw,150px);aspect-ratio:3/4;cursor:pointer;outline:none}
.fan i{position:absolute;inset:0;border-radius:18px;box-shadow:0 20px 40px #0007,inset 0 0 0 1px #ffffff1f;transform-origin:50% 120%;transition:transform .65s cubic-bezier(.2,.9,.2,1.1)}
.fan i::before{content:'';position:absolute;left:12%;right:30%;bottom:12%;height:6%;border-radius:4px;background:#ffffff59;box-shadow:0 -170% 0 #ffffff33}
.fan i:nth-child(1){background:linear-gradient(160deg,#5e5ce6,#2b2a7a);transform:rotate(-4deg)}.fan i:nth-child(2){background:linear-gradient(160deg,#ff9f0a,#c4500a);transform:rotate(3deg)}.fan i:nth-child(3){background:linear-gradient(160deg,#ff375f,#8a1633)}
.fan:hover i:nth-child(1),.fan:focus i:nth-child(1),.fan.demo i:nth-child(1){transform:rotate(-16deg) translateX(-28%)}
.fan:hover i:nth-child(2),.fan:focus i:nth-child(2),.fan.demo i:nth-child(2){transform:rotate(16deg) translateX(28%)}
.fan:hover i:nth-child(3),.fan:focus i:nth-child(3),.fan.demo i:nth-child(3){transform:translateY(-10%)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
(()=>{const els=document.querySelectorAll('.fan');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
