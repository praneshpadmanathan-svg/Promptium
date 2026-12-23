# Bookmark Fill (Buttons & Hover)

> A bookmark icon that fills from the top with a bounce and a small burst of sparks when saved.

Source: https://promptium-jet.vercel.app/fx/bookmark-fill.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bookmark-fill · Library: https://promptium-jet.vercel.app

Tags: css, icon, save, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#ff9f0a`: fill and spark color
- `--r angles`: spark directions
- `.on`: the saved state toggled on click

## Code

```html
<button class="fx bm" aria-label="Save" aria-pressed="false"><svg viewBox="0 0 24 24"><defs><clipPath id="bmc"><path d="M6 3h12v18l-6-4.5L6 21z"/></clipPath></defs><g clip-path="url(#bmc)"><rect class="fl" x="0" y="0" width="24" height="24"/></g><path class="ol" d="M6 3h12v18l-6-4.5L6 21z"/></svg><i></i><i></i><i></i></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.bm{width:64px;height:64px;padding:0;border-radius:20px;background:#1c1c1e;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14}
.bm svg{width:30px;height:30px;overflow:visible}.bm .ol{fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linejoin:round;transition:stroke .3s}
.bm .fl{fill:#ff9f0a;transform-box:fill-box;transform:translateY(-100%);transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.bm:hover .fl,.bm.demo .fl,.bm.on .fl{transform:none}.bm:hover .ol,.bm.demo .ol,.bm.on .ol{stroke:#ff9f0a}
.bm:hover svg,.bm.demo svg,.bm.on svg{animation:bo .5s cubic-bezier(.2,1.6,.4,1)}@keyframes bo{40%{transform:scale(.85)}}
.bm i{position:absolute;left:50%;top:50%;width:2px;height:8px;margin:-4px -1px;border-radius:1px;background:#ff9f0a;opacity:0}
.bm i:nth-of-type(1){--r:-50deg}.bm i:nth-of-type(2){--r:0deg}.bm i:nth-of-type(3){--r:50deg}
.bm:hover i,.bm.demo i,.bm.on i{animation:sk .55s .15s ease-out}@keyframes sk{0%{opacity:1;transform:rotate(var(--r)) translateY(-18px) scaleY(.4)}100%{opacity:0;transform:rotate(var(--r)) translateY(-30px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const b=document.querySelector('.bm');b.addEventListener('click',()=>{b.classList.toggle('on');b.setAttribute('aria-pressed',b.classList.contains('on'))});</script>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
