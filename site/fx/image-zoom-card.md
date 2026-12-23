# Image Zoom Card (Buttons & Hover)

> A card whose image slowly zooms in while the caption slides up on hover.

Source: https://promptium-jet.vercel.app/fx/image-zoom-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#image-zoom-card · Library: https://promptium-jet.vercel.app

Tags: css, hover, ui, button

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
- `:hover,.demo`: the hover state; remove the demo script in production
- `transition`: timing and easing

## Code

```html
<div class="fx zc"><div class="img"></div><div class="cap"><b>Coastline</b><small>Explore the coast</small></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.zc{width:min(70vw,280px);height:min(60vh,200px);padding:0;border-radius:22px;overflow:hidden;cursor:pointer}.img{position:absolute;inset:0;background:linear-gradient(180deg,#ff9a76 0%,#ff6a88 40%,#5b3c8a 75%,#1d1b3a 100%);transition:transform .8s cubic-bezier(.2,.8,.2,1)}.img::after{content:'';position:absolute;left:0;right:0;bottom:0;height:45%;background:#1d1b3a;clip-path:polygon(0 60%,20% 30%,40% 55%,65% 20%,85% 50%,100% 35%,100% 100%,0 100%)}.cap{position:absolute;left:0;right:0;bottom:0;padding:18px;background:linear-gradient(transparent,#000a);display:grid;transform:translateY(30px);transition:transform .5s}.cap small{opacity:0;transition:opacity .5s;font-weight:400}.zc:hover .img,.zc.demo .img{transform:scale(1.12)}.zc:hover .cap,.zc.demo .cap{transform:none}.zc:hover small,.zc.demo small{opacity:.8}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
