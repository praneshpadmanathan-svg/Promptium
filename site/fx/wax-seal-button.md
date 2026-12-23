# Wax Seal Ring (Buttons & Hover)

> A round burgundy wax-seal button with a pressed italic initial, circled by slowly turning inscription text that grows and turns gold on hover.

Source: https://promptium-jet.vercel.app/fx/wax-seal-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#wax-seal-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, circular-text, seal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `textPath`: inscription; textLength keeps the ring closed
- `seal gradient`: wax colors in .w
- `24s`: ring rotation speed

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500&family=Cormorant+Garamond:ital,wght@1,600&display=swap" rel="stylesheet">
<button class="fx seal" aria-label="Reserve"><svg class="ring" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="cr" d="M100 100m-80 0a80 80 0 1 1 160 0a80 80 0 1 1-160 0"/></defs><g class="rg"><text><textPath href="#cr" textLength="500" lengthAdjust="spacing">RESERVE &middot; BY APPOINTMENT &middot; RESERVE &middot; BY APPOINTMENT &middot; </textPath></text></g></svg><span class="w">R</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f1ebe0;color:#5a1622;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.seal{width:190px;height:190px;padding:0;border-radius:50%;background:none}
.ring{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transition:transform .8s cubic-bezier(.2,.8,.2,1)}
.rg{transform-box:view-box;transform-origin:100px 100px;animation:sp 24s linear infinite}
.ring text{font:500 12.5px 'Cinzel',serif;fill:#5a1622;transition:fill .5s}
.w{position:absolute;left:50%;top:50%;width:100px;height:100px;margin:-50px;border-radius:47% 53% 50% 50%/52% 48% 52% 48%;display:grid;place-items:center;font:italic 600 48px/1 'Cormorant Garamond',serif;color:#f0c9b4;background:radial-gradient(circle at 35% 30%,#b0354a,#7a1f33 55%,#4a0f1c);box-shadow:inset 0 0 0 6px #6a1a2a,inset 0 0 0 8px #9a2a40,inset 3px 4px 8px #ffffff22,0 8px 18px #4a0f1c55;text-shadow:0 -1px 0 #00000080,0 1px 0 #ffffff26;transition:transform .7s cubic-bezier(.34,1.56,.64,1)}
.seal:hover .ring,.seal.demo .ring{transform:scale(1.08)}
.seal:hover text,.seal.demo text{fill:#a8843f}
.seal:hover .w,.seal.demo .w{transform:rotate(-12deg) scale(1.06)}
@keyframes sp{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
